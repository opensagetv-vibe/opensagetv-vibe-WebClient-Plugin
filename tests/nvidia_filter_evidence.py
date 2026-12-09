"""Strict qualification keys; a playable transport fallback is not that row."""
def passed_filter_row_key(row):
    selection=row.get('filterSelection') or {}
    engine,mode,policy,filter_name=(row.get('engine'),row.get('mode'),selection.get('deinterlace'),selection.get('filter'))
    if engine not in ('chromium','webkit') or mode not in ('mpegts','websocket','hls'):
        return None
    if policy not in ('auto','on','off') or filter_name not in ('auto','yadif','bwdif'):
        return None
    if row.get('passed') is not True or row.get('actual')!=mode:
        return None
    seeks=row.get('seeks') or []
    if not seeks or any(seek.get('actual')!=mode for seek in seeks):
        return None
    proof=row.get('producerTiming') or {}
    expected=policy=='off' or filter_name=='auto'
    if proof.get('encoder')!='h264_nvenc' or proof.get('hardwareDecode') is not True or proof.get('hardwareFilters') is not expected:
        return None
    commands=row.get('filterProcessCommands') or []
    if len(commands)!=1 or '-c:v h264_nvenc' not in commands[0]:
        return None
    return engine,mode,policy,filter_name
