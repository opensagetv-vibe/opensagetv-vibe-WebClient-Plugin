"""Loopback-only HTTP test proxy: real media, aggregate payload cap and RTT.

Not a VPN/TCP-loss simulator or a production proxy. Never logs credentials,
query tokens or content. Only the exact commissioned origin/application works.
"""
import http.client,http.server,socket,threading,time
from urllib.parse import urlparse

class RemoteLink:
 def __init__(self,origin,kbps,latency_ms,commissioned_host='192.168.10.232'):
  self.target=urlparse(origin)
  assert commissioned_host in ('192.168.10.232','192.168.10.225','192.168.10.226','192.168.10.185','192.168.10.176')
  assert self.target.scheme=='http' and self.target.hostname==commissioned_host
  assert 250<=kbps<=10000 and 0<=latency_ms<=1000
  self.kbps=kbps;self.delay=latency_ms/1000;self.lock=threading.Lock();self.next=0.;self.transfers=[];self.trace=[];self.requests=0;self.media_requests=0;self.origin_connections=0;self.connections=set();self.sockets=set();self.stopping=False
  outer=self
  class Handler(http.server.BaseHTTPRequestHandler):
   protocol_version='HTTP/1.1'
   def finish(self):
    connection=getattr(self,'origin_connection',None)
    if connection:
     with outer.lock:
      outer.connections.discard(connection);outer.sockets.discard(connection.sock)
     connection.close()
    super().finish()
   def log_message(self,*args):pass
   def send_error(self,*args,**kwargs):
    try:super().send_error(*args,**kwargs)
    except (BrokenPipeError,ConnectionResetError):self.close_connection=True
   def do_GET(self):self.forward()
   def do_POST(self):self.forward()
   def do_HEAD(self):self.forward()
   def do_CONNECT(self):
    # Playwright's APIRequestContext tunnels even plaintext HTTP fetches.
    # Parse subsequent HTTP ourselves; never create an arbitrary TCP tunnel.
    if self.path!=outer.target.netloc:self.send_error(403);return
    self.send_response(200,'Connection established');self.end_headers();self.close_connection=False;self.owned_tunnel=True
   def forward(self):
    u=urlparse(outer.target.geturl()+self.path if getattr(self,'owned_tunnel',False) and self.path.startswith('/') else self.path)
    if u.scheme!='http' or u.netloc!=outer.target.netloc or not u.path.startswith('/SageTVWebPlayer/'):
     self.send_error(403);return
    length=int(self.headers.get('Content-Length','0'))
    if not 0<=length<=1048576:self.send_error(413);return
    body=self.rfile.read(length) if length else None
    connection=getattr(self,'origin_connection',None)
    if connection is None:
     connection=http.client.HTTPConnection(outer.target.hostname,outer.target.port or 80,timeout=30)
     self.origin_connection=connection
    upstream=None;began=time.monotonic();trace={'kind':u.path.split('/')[2] if len(u.path.split('/'))>2 else 'root','atMs':round(time.time()*1000),'bytes':0}
    with outer.lock:outer.connections.add(connection);outer.sockets.add(self.connection);outer.requests+=1
    try:
     time.sleep(outer.delay)
     headers={k:v for k,v in self.headers.items() if k.lower() not in ('proxy-connection','connection','transfer-encoding','host')};headers.update(Host=outer.target.netloc)
     phase=time.monotonic();reused=connection.sock is not None
     if not reused:
      connection.connect()
      with outer.lock:outer.origin_connections+=1
     trace['connectMs']=round((time.monotonic()-phase)*1000);trace['connectionReused']=reused
     connection.request(self.command,u.path+('?' + u.query if u.query else ''),body=body,headers=headers)
     upstream=connection.sock
     with outer.lock:outer.sockets.add(upstream)
     phase=time.monotonic();response=connection.getresponse();trace['headersMs']=round((time.monotonic()-phase)*1000);trace['status']=response.status;self.send_response(response.status)
     for k,v in response.getheaders():
      if k.lower() not in ('connection','transfer-encoding','keep-alive'):self.send_header(k,v)
     # Match ordinary browser persistent HTTP for finite responses. Forcing a
     # fresh origin/browser TCP connection for every poll/playlist injected SYN
     # failures unrelated to the configured media cap/RTT. Unframed live event
     # streams still close at EOF; never forward undecoded chunk framing.
     self.close_connection=response.getheader('Content-Length') is None
     self.send_header('Connection','close' if self.close_connection else 'keep-alive');self.end_headers()
     media=response.status==200 and '/hls/' in u.path and u.path.endswith('.ts')
     if media:
      with outer.lock:outer.media_requests+=1
     if self.command=='HEAD':return
     while not outer.stopping:
      # read() can batch a live UI/event stream until4096bytes, creating an
      # artificial multi-second control delay. Forward available bytes now.
      chunk=response.read1(4096)
      if not chunk:break
      if 'firstBodyMs' not in trace:trace['firstBodyMs']=round((time.monotonic()-began)*1000)
      trace['bytes']+=len(chunk)
      if media:
       with outer.lock:
        now=time.monotonic();when=max(now,outer.next);outer.next=when+len(chunk)*8/(outer.kbps*1000)
       time.sleep(max(0,when-time.monotonic()))
      self.wfile.write(chunk);self.wfile.flush()
      if media:
       with outer.lock:
        if len(outer.transfers)>=100000:raise RuntimeError('Bounded link trace exceeded')
        outer.transfers.append((time.monotonic(),len(chunk)))
    except (OSError,http.client.HTTPException) as error:
     trace['end']=type(error).__name__;self.close_connection=True # abort/retirement may be normal
    except AttributeError:
     # HTTPResponse.read1 can race shutdown's close of its owned socket/file
     # on Python3.14. Only disposal makes that benign; never hide a live fault.
     if not outer.stopping:raise
     trace['end']='owned-shutdown';self.close_connection=True
    finally:
     if self.close_connection or outer.stopping:connection.close()
     trace['totalMs']=round((time.monotonic()-began)*1000)
     with outer.lock:
      outer.trace.append(trace);outer.trace=outer.trace[-4096:]
      if self.close_connection or outer.stopping:outer.connections.discard(connection);outer.sockets.discard(upstream);outer.sockets.discard(self.connection)
  self.server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);self.server.daemon_threads=True
  self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
  self.url='http://127.0.0.1:'+str(self.server.server_port)
 def snapshot(self):
  with self.lock:
   times=list(self.transfers);requests=self.requests;media_requests=self.media_requests;origin_connections=self.origin_connections;trace=list(self.trace)
  size=sum(n for _,n in times);span=times[-1][0]-times[0][0] if len(times)>1 else 0
  return {'model':'application HTTP proxy, media-only aggregate cap; added RTT; not physical VPN','capKbps':self.kbps,'addedRttMs':round(self.delay*1000),'requests':requests,'mediaRequests':media_requests,'originConnections':origin_connections,'mediaBytes':size,'mediaSpanSeconds':round(span,3),'mediaAverageKbps':round(size*8/span/1000,1) if span else None,'loopbackOnly':True,'requestPhases':trace}
 def close(self):
  self.stopping=True;self.server.shutdown();self.server.server_close()
  with self.lock:connections=list(self.connections);sockets=list(self.sockets)
  for owned in sockets:
   try:owned.shutdown(socket.SHUT_RDWR)
   except OSError:pass
  for connection in connections:
   try:
    if connection.sock:connection.sock.shutdown(socket.SHUT_RDWR)
   except OSError:pass
   connection.close()
  self.thread.join(2)
