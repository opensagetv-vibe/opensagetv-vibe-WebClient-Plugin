"""Thread-owned HTTP controls for installed tests; never retries a command."""
import base64
import http.client
import json
import threading
import time
from urllib.error import URLError
from urllib.parse import urlencode,urlparse

class CommissionControl:
    def __init__(self,cfg):
        self.cfg=dict(cfg)
        self.local=threading.local()
        self.connections=[]
        self.lock=threading.Lock()
        for key in ('web_base_url','core_mcp_base_url'):
            target=urlparse(cfg[key])
            if target.hostname!=cfg['address'] or target.scheme not in ('http','https') or target.username or target.password:
                raise ValueError('Commissioned control origin mismatch')

    def request(self,cfg,path,values=None,mcp=False,timeout=20):
        if cfg!=self.cfg or not path.startswith('/') or path.startswith('//') or '\r' in path or '\n' in path:
            raise ValueError('Control configuration/path mismatch')
        base=urlparse(cfg['core_mcp_base_url' if mcp else 'web_base_url'])
        key=(base.scheme,base.hostname,base.port)
        if not hasattr(self.local,'pool'):self.local.pool={}
        connection=self.local.pool.get(key)
        if connection is not None and time.monotonic()-getattr(connection,'_commission_last_used',0)>10:
            connection.close();self.local.pool.pop(key,None);connection=None
        if connection is None:
            factory=http.client.HTTPSConnection if base.scheme=='https' else http.client.HTTPConnection
            connection=factory(base.hostname,base.port,timeout=timeout)
            self.local.pool[key]=connection
            with self.lock:self.connections.append(connection)
        connection.timeout=timeout
        if connection.sock is not None:connection.sock.settimeout(timeout)
        headers={'Accept':'application/json','Authorization':('Bearer '+cfg['core_mcp_token']) if mcp else 'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()}
        data=None if values is None else urlencode(values).encode()
        if data is not None:headers['Content-Type']='application/x-www-form-urlencoded; charset=utf-8'
        try:
            connection.request('GET' if data is None else 'POST',base.path.rstrip('/')+path,body=data,headers=headers)
            response=connection.getresponse()
            payload=response.read()
            if response.will_close:
                connection.close();self.local.pool.pop(key,None)
            if not 200<=response.status<300:
                try:detail=json.loads(payload[:4096]).get('error','Request rejected')
                except Exception:detail='Request rejected'
                raise RuntimeError('HTTP '+str(response.status)+': '+str(detail)[:500])
            result=json.loads(payload)
            connection._commission_last_used=time.monotonic()
            return result
        except (OSError,http.client.HTTPException) as error:
            connection.close();self.local.pool.pop(key,None)
            # No retry, even when failure preceded headers. The caller must
            # inspect ownership/state before deciding whether a NEW run is safe.
            raise URLError(error) from None
        except Exception:
            connection.close();self.local.pool.pop(key,None)
            raise

    def close(self):
        with self.lock:
            for connection in self.connections:connection.close()
            self.connections.clear()
