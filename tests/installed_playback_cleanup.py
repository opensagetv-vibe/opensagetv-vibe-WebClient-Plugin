"""Final read-only gate observations must survive an unavailable test server."""
def observe_final_state(report, activity, sockets, activity_check=None):
    errors=report.setdefault('finalizationErrors',[])
    for key,probe in (('finalActivity',activity),('finalSocketState',sockets)):
        try:
            value=probe()
            report[key]=value
            if key=='finalActivity':
                idle=(activity_check(value) if activity_check is not None else value.get('safeToRestart') is True and all(type(value.get(name)) is int and value[name]==0 for name in ('recordingCount','uiContextCount','connectedClientCount')))
                if value.get('ok') is not True or not idle:
                    raise RuntimeError('Final activity is not independently idle')
            if key=='finalSocketState' and any(type(value.get(name)) is not int or value[name]!=0 for name in ('activeSockets','activeWriters')):
                raise RuntimeError('WebSocket owner/writer leaked or unknown')
        except Exception as error:
            report['passed']=False
            report.setdefault(key,{'unknown':True})
            errors.append({'stage':key,'type':type(error).__name__,'message':str(error)[:400]})
    return not errors
