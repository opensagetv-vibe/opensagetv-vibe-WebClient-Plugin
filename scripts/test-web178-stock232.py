#!/usr/bin/env python3
"""Bounded stock .232 Web/MIM HLS start, audio, seek and teardown check."""
import argparse
import base64
import importlib.util
import json
import time
from urllib.error import HTTPError
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--media-id', type=int, required=True)
    parser.add_argument('--audio', type=int, default=0)
    parser.add_argument('--audio-track', type=int, default=-1)
    parser.add_argument('--resolution', choices=['source', '480'], default='source')
    parser.add_argument('--near-eof', action='store_true',
                        help='use the 900-second imported fixture and verify ENDLIST')
    args = parser.parse_args()
    if args.near_eof and args.media_id != 20893:
        raise RuntimeError('Near-EOF gate requires the known 900-second imported fixture')
    cfg = C.configuration('vibe')
    if cfg['address'] != '192.168.10.232':
        raise RuntimeError('Only the commissioned stock .232 test server is supported')
    activity = C.activity(cfg)
    if activity['recordingCount'] or activity['connectedClientCount']:
        raise RuntimeError('Preserve active recordings and other clients')
    auth = 'Basic ' + base64.b64encode((cfg['web_username'] + ':' + cfg['web_password']).encode()).decode()
    result = {'mediaId': args.media_id, 'audio': args.audio, 'audioTrack': args.audio_track,
              'resolution': args.resolution, 'runs': [], 'passed': False}
    active = None

    def media(path):
        try:
            with urlopen(Request(cfg['web_base_url'].rstrip('/') + '/SageTVWebPlayer/' + path,
                                 headers={'Authorization': auth}), timeout=20) as response:
                return response.read(16 * 1024 * 1024)
        except HTTPError as failure:
            raise RuntimeError('Media HTTP ' + str(failure.code) + ': ' +
                               failure.read(512).decode('utf-8', 'replace')) from failure

    try:
        for position in ((890,) if args.near_eof else (0, 15)):
            options = {'action': 'start', 'id': str(args.media_id), 'audio': str(args.audio),
                       'start': str(position), 'stream_profileSchemaVersion': '8',
                       'stream_player': 'hls', 'stream_videoMode': 'transcode',
                       'stream_audioCodec': 'aac', 'stream_encoder': 'auto',
                       'stream_audioChannels': '2', 'stream_videoKbps': '4000',
                       'stream_audioTrack': str(args.audio_track),
                       'stream_resolution': args.resolution}
            started = C.request(cfg, '/SageTVWebPlayer/api/hls', options, timeout=30)
            active = started['session']
            shared = started.get('inputMode') == 'shared-mim-direct'
            if shared != (args.resolution == 'source'):
                raise RuntimeError('Web selected the wrong producer: ' + str(started.get('inputMode')))
            deadline = time.monotonic() + 25
            playlist = b''
            while time.monotonic() < deadline:
                try:
                    playlist = media('hls/' + active + '/stream.m3u8')
                    if b'seg_' in playlist:
                        break
                except Exception:
                    time.sleep(0.3)
            if b'seg_' not in playlist:
                raise RuntimeError('Shared HLS playlist produced no segment')
            segment = next((line.decode().strip() for line in playlist.splitlines()
                            if line.startswith(b'seg_') and line.endswith(b'.ts')), None)
            if segment is None:
                raise RuntimeError('Shared playlist omitted a safe segment filename')
            packet = media('hls/' + active + '/' + segment)
            if len(packet) < 188 or packet[0] != 0x47:
                raise RuntimeError('Shared segment is not MPEG-TS')
            status = C.request(cfg, '/SageTVWebPlayer/api/hls?session=' + active, timeout=10)
            if args.near_eof:
                eof_deadline = time.monotonic() + 35
                while time.monotonic() < eof_deadline:
                    playlist = media('hls/' + active + '/stream.m3u8')
                    status = C.request(cfg, '/SageTVWebPlayer/api/hls?session=' + active,
                                       timeout=10)
                    if b'#EXT-X-ENDLIST' in playlist and status.get('endList'):
                        break
                    time.sleep(0.3)
                if b'#EXT-X-ENDLIST' not in playlist or not status.get('endList'):
                    raise RuntimeError('Near-EOF route did not publish ENDLIST')
            result['runs'].append({'position': position, 'inputMode': status.get('inputMode'),
                                   'playlistBytes': len(playlist), 'segmentBytes': len(packet),
                                   'playlistReady': status.get('playlistReady'),
                                   'endList': status.get('endList'), 'running': status.get('running'),
                                   'audioStreamIndex': (status.get('streamSettings', {}).get('effective') or {}).get('audioStreamIndex')})
            if args.audio_track >= 0 and result['runs'][-1]['audioStreamIndex'] != args.audio_track:
                raise RuntimeError('Selected audio stream was not retained')
            stopped = C.request(cfg, '/SageTVWebPlayer/api/hls',
                                {'action': 'stop', 'session': active}, timeout=15)
            if not stopped.get('stopped'):
                raise RuntimeError('Shared session teardown was not confirmed')
            active = None
        result['passed'] = True
    finally:
        if active:
            try:
                C.request(cfg, '/SageTVWebPlayer/api/hls', {'action': 'stop', 'session': active}, timeout=15)
            except Exception:
                result['unconfirmedStop'] = active
        out = ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-178'
        out.mkdir(parents=True, exist_ok=True)
        (out / ('STOCK232_HLS_' + ('eof_' if args.near_eof else '') +
                args.resolution + '_a' + str(args.audio_track) + '.json')).write_text(
            json.dumps(result, indent=2), encoding='utf-8')
        print(json.dumps(result))


if __name__ == '__main__':
    main()
