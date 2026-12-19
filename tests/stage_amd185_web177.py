"""Stage one WEB-177 development component in the isolated stock .185 lab.

Only plugin-manager ZIP/catalog input is written. Never copies installed
runtime files, replaces stock Core/FFmpeg, or replays an install job.
"""
import argparse
import base64
import hashlib
import json
import re
import stat
import sys
import time
import tomllib
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from windows_encoder_evidence import WindowsEncoderEvidence

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT.parent.parent/'workspace'
CONFIG=DATA/'opensagetv-vibe-android-client/persistent/config/firetv.toml'
REMOTE='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-020/WEB-177'
WSL='/mnt/c/ProgramData/OpenSageTVVibe/commissioning/STOCK-020/WEB-177'
CONTAINER='stock-amd185-lab'
PLUGIN={'ffmpeg':'SageTVFFmpegPluginLinux','web':'sagetvwebplayer'}


def execute(host,*arguments):
    # Arguments below are constant or filename/snapshot allowlisted before use.
    command=('[Console]::OutputEncoding=[Text.UTF8Encoding]::new(); & wsl.exe -d SageTV-Intel185 -u root -- '+
        ' '.join(arguments)+' | Out-Null; if($LASTEXITCODE -ne 0){throw "Exact Docker lab command failed"}; '+
        '@{ok=$true}|ConvertTo-Json -Compress')
    assert host._powershell(command)=={'ok':True}


def read_container(host,path):
    command=('[Console]::OutputEncoding=[Text.UTF8Encoding]::new();'+
        '@{value=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec '+CONTAINER+
        ' base64 -w0 '+path+' | Out-String).Trim()}|ConvertTo-Json -Compress')
    return base64.b64decode(host._powershell(command)['value'])


def upload(sftp,local,path):
    payload=local.read_bytes() if isinstance(local,Path) else local
    try:
        with sftp.open(path,'rb') as source:
            if hashlib.sha256(source.read()).digest()!=hashlib.sha256(payload).digest():
                raise RuntimeError('Stage collision: '+path)
    except FileNotFoundError:
        with sftp.open(path,'wb') as target:target.write(payload)
    return hashlib.sha256(payload).hexdigest()


def source(component):
    if component=='web':
        descriptor=DATA/'opensagetv-vibe-WebClient-Plugin/output/dist/local-install/SageTVPluginsDev.d/sagetv-webplayer.xml'
        files={'sagetv-webplayer-3.4.3.zip':DATA/'opensagetv-vibe-WebClient-Plugin/output/dist/local-install/SageTVPluginsDev.d/sagetv-webplayer-3.4.3.zip'}
    else:
        descriptor=DATA/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPluginLinux.xml'
        files={
            'SageTVFFmpegPlugin-jar-0.1.42.zip':DATA/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPlugin-jar-0.1.42.zip',
            'SageTVFFmpegPlugin-system-linux-0.1.42.zip':DATA/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPlugin-system-linux-0.1.42.zip',
            'OpenSageTVVibeMIMRuntimeLinux-0.4.51.zip':DATA/'opensagetv-vibe-ffmpeg-mim/output/plugin/OpenSageTVVibeMIMRuntimeLinux-0.4.51.zip'}
    entry=ET.fromstring(descriptor.read_bytes())
    assert entry.findtext('Identifier')==PLUGIN[component]
    packages=entry.findall('Package')
    assert len(packages)==len(files)
    for package in packages:
        name=package.findtext('Location').rsplit('/',1)[-1]
        assert name in files and hashlib.md5(files[name].read_bytes()).hexdigest()==package.findtext('MD5')
        with zipfile.ZipFile(files[name]) as archive:
            for item in archive.infolist():
                path=item.filename
                assert path and not path.startswith('/') and '\\' not in path and '..' not in path.split('/')
                assert not stat.S_ISLNK((item.external_attr>>16)&0xffff)
                assert not path.startswith('sage/')
    return entry,files


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('start','stage','status','restart','probe','diagnose','loan','release','record-start','record-stop'))
    p.add_argument('--component',choices=tuple(PLUGIN))
    p.add_argument('--snapshot',default='')
    p.add_argument('--airing',type=int)
    args=p.parse_args()
    if args.action=='stage' and (not args.component or not re.fullmatch(r'\d{8}\.\d{6}',args.snapshot)):
        p.error('Exact component and snapshot required')
    cfg=tomllib.loads(CONFIG.read_text(encoding='utf-8'))['servers']['windows_intel_wsl']
    assert cfg['address']=='192.168.10.185' and cfg['stock'] is True
    result={'action':args.action,'server':'windows_intel_wsl'}
    with WindowsEncoderEvidence(ROOT,'0'*32,server='windows_fixed') as host:
        if args.action=='start':
            execute(host,'docker','start',CONTAINER)
        state=host._powershell('[Console]::OutputEncoding=[Text.UTF8Encoding]::new();'+
            '@{running=(& wsl.exe -d SageTV-Intel185 -u root -- docker inspect '+CONTAINER+
            " --format '{{.State.Running}}'|Out-String).Trim()}|ConvertTo-Json -Compress")
        if args.action=='status':
            command='@{state=(& wsl.exe -d SageTV-Intel185 -u root -- docker inspect '+CONTAINER+" --format '{{json .State}}'|Out-String).Trim()}|ConvertTo-Json -Compress"
            result.update(state=host._powershell(command)['state'])
            print(json.dumps(result));return
        assert state['running']=='true',state
        result['running']=True
        if args.action=='diagnose':
            command=('@{logs=(& wsl.exe -d SageTV-Intel185 -u root -- docker logs --tail 140 '+CONTAINER+
                ' 2>&1|Out-String);media=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec '+CONTAINER+
                ' find /tmp/sagetv-webplayer-hls -maxdepth 2 -type f|Out-String);'+
                'sage=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec '+CONTAINER+
                ' tail -n 180 /opt/sagetv/server/sagetv_0.txt|Out-String);'+
                'mim=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec '+CONTAINER+
                ' tail -n 95 /opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffmpeg.real.log|Out-String)}|ConvertTo-Json -Compress')
            result.update(host._powershell(command))
            print(json.dumps(result));return
        if args.action in ('record-start','record-stop'):
            from amd185_growing_rate import request
            mcp=lambda action,**kw:request(cfg['core_mcp_base_url'].rstrip('/'),'Bearer '+cfg['core_mcp_token'],'/v1/control',{'action':action,**kw})
            this_state=mcp('server.activity')
            receipt=DATA/'opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-177/recording-job.json'
            if args.action=='record-start':
                assert args.airing and not receipt.exists(),'Exact airing required; inspect existing receipt'
                assert this_state['safeToRestart'] and this_state['recordingCount']==0,this_state
                guide=mcp('guide.current',offset='0',limit='50')
                matches=[(c,a) for c in guide['channels'] for a in c['currentAirings'] if a['airingId']==args.airing]
                assert len(matches)==1,matches
                channel,airing=matches[0]
                assert airing['endMs']-int(time.time()*1000)>600000,'Need ten minutes remaining'
                job=mcp('recording.test',operation='start',airing_id=str(args.airing),
                    expected_checkpoint=airing['checkpoint'],confirm='true')
                assert job['submitted'] and re.fullmatch(r'[0-9a-f]{32}',job['jobId']),job
                receipt.parent.mkdir(parents=True,exist_ok=True)
                with receipt.open('x',encoding='utf-8') as stream:
                    json.dump({'channel':channel['number'],'airing':airing,'job':job},stream,indent=2)
                result['job']=job
            else:
                assert receipt.exists(),'No owned recording receipt; inspect first'
                owned=json.loads(receipt.read_text(encoding='utf-8'))
                try:
                    job=mcp('recording.test',operation='status',job_id=owned['job']['jobId'])
                    if not job['stopSubmitted']:
                        job=mcp('recording.test',operation='stop',job_id=job['jobId'],confirm='true')
                except __import__('urllib.error',fromlist=['HTTPError']).HTTPError as unavailable:
                    body=unavailable.read().decode('utf-8','replace')
                    if unavailable.code!=400 or 'Unknown owned recording job' not in body:raise
                    # The MCP ownership table is intentionally not replayed after restart.
                    # Recover only this exact receipt after an independent DVR schedule
                    # readback proves the same airing is still manually recording.
                    from urllib.parse import urlencode
                    from urllib.request import Request,build_opener,ProxyHandler
                    other=tomllib.loads(CONFIG.read_text(encoding='utf-8'))['servers']['vibe']
                    web_user=cfg.get('web_username') or other['web_username']
                    web_password=cfg.get('web_password') or other['web_password']
                    auth='Basic '+base64.b64encode((web_user+':'+web_password).encode()).decode()
                    target=cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/api/dvr'
                    opener=build_opener(ProxyHandler({}))
                    with opener.open(Request(target,headers={'Authorization':auth}),timeout=15) as response:
                        schedule=json.load(response)
                    matches=[item for item in schedule['scheduled'] if item['airingId']==owned['airing']['airingId']]
                    assert len(matches)==1 and matches[0]['manualRecord'],matches
                    assert this_state['recordingCount']==1 and this_state['uiContextCount']==0 and this_state['connectedClientCount']==0,this_state
                    payload=urlencode({'action':'cancel','airingId':str(owned['airing']['airingId'])}).encode()
                    with opener.open(Request(target,data=payload,headers={'Authorization':auth}),timeout=15) as response:
                        cancelled=json.load(response)
                    assert cancelled['ok'] and cancelled['airingId']==owned['airing']['airingId'],cancelled
                    job={'jobId':owned['job']['jobId'],'airingId':owned['airing']['airingId'],
                        'stopSubmitted':True,'recoveredBy':'Web DVR public CancelRecord after MCP job loss',
                        'scheduleBefore':matches[0]}
                result['job']=job
                stopped=receipt.with_name('recording-stopped.json')
                with stopped.open('x',encoding='utf-8') as stream:json.dump({'owned':owned,'job':job},stream,indent=2)
            print(json.dumps(result));return
        if args.action in ('loan','release'):
            from amd185_growing_rate import request
            mcp=lambda action,**kw:request(cfg['core_mcp_base_url'].rstrip('/'),'Bearer '+cfg['core_mcp_token'],'/v1/control',{'action':action,**kw})
            other=tomllib.loads(CONFIG.read_text(encoding='utf-8'))['servers']['vibe']
            other_state=request(other['core_mcp_base_url'].rstrip('/'),'Bearer '+other['core_mcp_token'],
                '/v1/control',{'action':'server.activity'})
            this_state=mcp('server.activity')
            assert other_state['safeToRestart'] and other_state['recordingCount']==0,other_state
            assert this_state['safeToRestart'] and this_state['recordingCount']==0,this_state
            before=mcp('setup.capture_input',operation='inspect')
            rows=[r for r in before['inputs'] if '10703705-3 on ' in r]
            assert len(rows)==1 and '\n' in rows[0],rows
            exact=rows[0].split('\n',1)[0]
            assert before['lineups']==['FTA_60177'],before['lineups']
            receipt=DATA/'opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-177/tuner3-loan.json'
            if args.action=='loan':
                assert rows[0].split('\n',1)[1]=='','Tuner already configured; never overwrite'
                assert not receipt.exists(),'Existing loan receipt; inspect before retry'
                after=mcp('setup.capture_input',operation='configure',input=exact,lineup='FTA_60177',
                    expected_checkpoint=before['checkpoint'],confirm='true')
                assert exact+'\nFTA_60177' in after['inputs'],after
                receipt.parent.mkdir(parents=True,exist_ok=True)
                with receipt.open('x',encoding='utf-8') as stream:
                    json.dump({'input':exact,'lineup':'FTA_60177','before':before,'after':after,
                        'otherActivity':other_state},stream,indent=2)
            else:
                assert receipt.exists(),'No owned loan receipt; leave setup unchanged'
                owned=json.loads(receipt.read_text(encoding='utf-8'))
                assert owned['input']==exact and owned['lineup']=='FTA_60177'
                assert exact+'\nFTA_60177' in before['inputs'],'Exact loan is not configured'
                after=mcp('setup.capture_input',operation='release',input=exact,
                    expected_checkpoint=before['checkpoint'],confirm='true')
                assert exact+'\n' in after['inputs'],after
                released=receipt.with_name('tuner3-released.json')
                with released.open('x',encoding='utf-8') as stream:
                    json.dump({'owned':owned,'before':before,'after':after},stream,indent=2)
            result['captureAfter']=after
            print(json.dumps(result));return
        if args.action=='probe':
            from amd185_growing_rate import request
            mcp=lambda action,**kw:request(cfg['core_mcp_base_url'].rstrip('/'),'Bearer '+cfg['core_mcp_token'],'/v1/control',{'action':action,**kw})
            result['activity']=mcp('server.activity')
            recording_receipt=DATA/'opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-177/recording-job.json'
            if recording_receipt.exists():
                owned=json.loads(recording_receipt.read_text(encoding='utf-8'))
                try:result['ownedRecording']=mcp('recording.test',operation='status',job_id=owned['job']['jobId'])
                except __import__('urllib.error',fromlist=['HTTPError']).HTTPError as unavailable:
                    result['ownedRecording']={'jobId':owned['job']['jobId'],'readback':'MCP job lost after restart',
                        'status':unavailable.code}
            other=tomllib.loads(CONFIG.read_text(encoding='utf-8'))['servers']['vibe']
            result['otherActivity']=request(other['core_mcp_base_url'].rstrip('/'),'Bearer '+other['core_mcp_token'],
                '/v1/control',{'action':'server.activity'})
            result['capture']=mcp('setup.capture_input',operation='inspect')
            guide=mcp('guide.current',offset='0',limit='50')
            result['guide']={'viewableChannelCount':guide['viewableChannelCount'],
                'current':[(c['number'],c['name'],a) for c in guide['channels'] for a in c['currentAirings']]}
            result['plugins']={name:mcp('plugin.inspect',plugin_id=name) for name in PLUGIN.values()}
            from urllib.request import Request,build_opener,ProxyHandler
            web_user=cfg.get('web_username') or other['web_username']
            web_password=cfg.get('web_password') or other['web_password']
            auth=base64.b64encode((web_user+':'+web_password).encode()).decode()
            target=cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/miniclient.html'
            with build_opener(ProxyHandler({})).open(Request(target,headers={'Authorization':'Basic '+auth}),timeout=15) as response:
                result['web']={'status':response.status,'length':len(response.read())}
            war=DATA/'opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war'
            command='@{hash=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec '+CONTAINER+' sha256sum /opt/sagetv/server/jetty/webapps/SageTVWebPlayer.war|Out-String).Trim()}|ConvertTo-Json -Compress'
            result['war']={'local':hashlib.sha256(war.read_bytes()).hexdigest(),
                'installed':host._powershell(command)['hash'].split()[0]}
            command='@{value=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec '+CONTAINER+' /opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffmpeg_MIM --mim-capabilities|Out-String)}|ConvertTo-Json -Compress'
            caps=json.loads(host._powershell(command)['value'])
            result['rateCapability']={key:caps.get(key) for key in ('runtimeBitrateControlRevision','runtimeBitrateVaapiRevision','selectedBackend','platform')}
            result['rateCapability']['backends']={key:{'usable':value.get('usable'),'devicePresent':value.get('devicePresent')}
                for key,value in caps.get('backends',{}).items() if isinstance(value,dict)}
            manifest=read_container(host,'/opt/sagetv/server/.sagetv-gpu-stock/protected.sha256').decode('utf-8')
            result['stockExpected']=[line for line in manifest.splitlines() if line.endswith('  Sage.jar') or line.endswith('  ffmpeg')]
            print(json.dumps(result));return
        if args.action=='restart':
            from amd185_growing_rate import request
            mcp=lambda action,**kw:request(cfg['core_mcp_base_url'].rstrip('/'),'Bearer '+cfg['core_mcp_token'],'/v1/control',{'action':action,**kw})
            before=mcp('server.activity')
            assert before['safeToRestart'] and before['recordingCount']==0 and before['connectedClientCount']==0,before
            execute(host,'docker','stop','--time','25',CONTAINER)
            execute(host,'docker','start',CONTAINER)
            deadline=time.monotonic()+90
            while True:
                try:
                    after=mcp('server.activity')
                    if after['safeToRestart'] and after['recordingCount']==0:break
                except Exception:pass
                if time.monotonic()>=deadline:raise RuntimeError('Lab did not recover; inspect exact container, do not replay install')
                time.sleep(2)
            result['activityAfter']=after
            print(json.dumps(result));return
        if args.action!='stage':
            print(json.dumps(result));return
        from amd185_growing_rate import request
        mcp=lambda action,**kw:request(cfg['core_mcp_base_url'].rstrip('/'),'Bearer '+cfg['core_mcp_token'],'/v1/control',{'action':action,**kw})
        activity=mcp('server.activity')
        assert activity['safeToRestart'] and activity['recordingCount']==0 and activity['connectedClientCount']==0,activity
        stock=read_container(host,'/opt/sagetv/server/.sagetv-gpu-stock/protected.sha256')
        assert b'Sage.jar' in stock
        entry,files=source(args.component)
        version=entry.findtext('Version')+'.'+args.snapshot
        entry.find('Version').text=version
        stage='WEB-177-'+args.snapshot
        target='/opt/sagetv/server/SageTVPluginsDev.d/'+stage
        execute(host,'docker','exec',CONTAINER,'mkdir','-p',target)
        with __import__('paramiko').SFTPClient.from_transport(host.connection) as sftp:
            current='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-020'
            for part in ('WEB-177',args.snapshot):
                current+='/'+part
                try:mode=sftp.stat(current).st_mode
                except FileNotFoundError:sftp.mkdir(current);mode=sftp.stat(current).st_mode
                assert stat.S_ISDIR(mode)
            staged={}
            for name,path in files.items():
                staged[name]=upload(sftp,path,current+'/'+name)
                execute(host,'docker','cp',WSL+'/'+args.snapshot+'/'+name,CONTAINER+':'+target+'/'+name)
            for package in entry.findall('Package'):
                name=package.findtext('Location').rsplit('/',1)[-1]
                package.find('Location').text='file://'+target+'/'+name
            original=read_container(host,'/opt/sagetv/server/SageTVPluginsDev.xml')
            root=ET.fromstring(original)
            assert root.tag=='SageTVPlugins'
            for old in list(root):
                if old.tag=='SageTVPlugin' and old.findtext('Identifier')==PLUGIN[args.component]:root.remove(old)
            root.append(entry)
            updated=ET.tostring(root,encoding='utf-8',xml_declaration=True)
            upload(sftp,original,current+'/catalog-before-'+args.component+'.xml')
            upload(sftp,updated,current+'/catalog-'+args.component+'.xml')
            current_hash=hashlib.sha256(read_container(host,'/opt/sagetv/server/SageTVPluginsDev.xml')).hexdigest()
            assert current_hash==hashlib.sha256(original).hexdigest(),'Catalog changed during stage'
            execute(host,'docker','cp',WSL+'/'+args.snapshot+'/catalog-'+args.component+'.xml',
                    CONTAINER+':/opt/sagetv/server/SageTVPluginsDev.xml')
        info=mcp('plugin.inspect',plugin_id=PLUGIN[args.component],refresh='true')
        assert info['version']==version and info['compatible']
        result.update(component=args.component,version=version,packages=staged,catalogCheckpoint=info['catalogCheckpoint'],
                      phase='STAGED_MANAGER_INPUT_ONLY')
    output=DATA/'opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-177'
    output.mkdir(parents=True,exist_ok=True)
    receipt=output/('stage-'+args.component+'-'+args.snapshot+'.json')
    with receipt.open('x',encoding='utf-8') as stream:json.dump(result,stream,indent=2)
    print(json.dumps({'component':args.component,'version':version,'phase':result['phase'],'receipt':str(receipt)}))


if __name__=='__main__':main()
