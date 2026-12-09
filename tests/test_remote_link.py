"""Proxy-only unit gates; all upstream sockets remain loopback fixtures."""
import http.client,http.server,threading,time,unittest
from unittest.mock import patch
from remote_link import RemoteLink

RealConnection=http.client.HTTPConnection
class LinkTests(unittest.TestCase):
 def setUp(self):
  class Upstream(http.server.BaseHTTPRequestHandler):
   protocol_version='HTTP/1.1'
   def log_message(self,*args):pass
   def do_GET(self):
    try:
     self.send_response(200)
     if self.path.endswith('.ts'):
      self.send_header('Content-Length','32768');self.end_headers();self.wfile.write(b'x'*32768)
     else:
      self.send_header('Transfer-Encoding','chunked');self.end_headers();self.wfile.write(b'1\r\nx\r\n');self.wfile.flush();time.sleep(.8);self.wfile.write(b'0\r\n\r\n')
    except OSError:pass
  self.upstream=http.server.ThreadingHTTPServer(('127.0.0.1',0),Upstream);self.upstream.daemon_threads=True
  self.thread=threading.Thread(target=self.upstream.serve_forever,daemon=True);self.thread.start()
  port=self.upstream.server_port
  self.replace=patch('remote_link.http.client.HTTPConnection',lambda *a,**kw:RealConnection('127.0.0.1',port,timeout=3));self.replace.start()
  self.link=RemoteLink('http://192.168.10.232:8080',256,0)
 def tearDown(self):self.link.close();self.replace.stop();self.upstream.shutdown();self.upstream.server_close();self.thread.join(2)
 def client(self):return RealConnection('127.0.0.1',self.link.server.server_port,timeout=3)
 def completed_snapshot(self,predicate):
  # The client can receive the last flushed byte before the proxy thread
  # appends its completion telemetry. Observe that bounded handoff; never
  # replay a request or weaken the connection/byte assertions below.
  deadline=time.monotonic()+2
  while True:
   state=self.link.snapshot()
   if predicate(state):return state
   self.assertLess(time.monotonic(),deadline,'Proxy completion telemetry did not settle')
   time.sleep(.005)
 def test_event_bytes_are_forwarded_without_4096_byte_batching(self):
  c=self.client();began=time.monotonic();c.request('GET','http://192.168.10.232:8080/SageTVWebPlayer/events');r=c.getresponse()
  self.assertEqual(r.read(1),b'x');self.assertLess(time.monotonic()-began,.6);r.close();c.close()
 def test_cap_is_real_and_reported(self):
  c=self.client();began=time.monotonic();c.request('GET','http://192.168.10.232:8080/SageTVWebPlayer/hls/owned/seg.ts');r=c.getresponse()
  self.assertEqual(len(r.read()),32768);self.assertGreater(time.monotonic()-began,.8)
  state=self.completed_snapshot(lambda s:s['mediaBytes']==32768);self.assertEqual(state['mediaBytes'],32768);self.assertEqual(state['mediaRequests'],1);self.assertLess(state['mediaAverageKbps'],310);c.close()
 def test_finite_requests_reuse_origin_and_browser_connection(self):
  c=self.client()
  for _ in range(2):
   c.request('GET','http://192.168.10.232:8080/SageTVWebPlayer/hls/owned/seg.ts')
   r=c.getresponse();self.assertFalse(r.will_close);self.assertEqual(len(r.read()),32768)
  state=self.completed_snapshot(lambda s:len(s['requestPhases'])==2);self.assertEqual(state['originConnections'],1)
  self.assertTrue(state['requestPhases'][-1]['connectionReused']);c.close()
 def test_connect_is_http_parsing_not_an_arbitrary_tcp_tunnel(self):
  c=self.client();c.set_tunnel('192.168.10.232',8080)
  c.request('GET','/SageTVWebPlayer/hls/owned/seg.ts');r=c.getresponse();self.assertEqual(r.status,200);self.assertEqual(len(r.read()),32768);c.close()
  c=self.client();c.request('CONNECT','other.invalid:443');self.assertEqual(c.getresponse().status,403);c.close()
 def test_other_origins_and_paths_refused(self):
  for url in ('http://other.invalid/SageTVWebPlayer/hls/x.ts','http://192.168.10.232:8080/private'):
   c=self.client();c.request('GET',url);self.assertEqual(c.getresponse().status,403);c.close()
 def test_ubuntu_requires_explicit_matching_commissioned_target(self):
  for origin,host in (('http://192.168.10.225:8080','192.168.10.232'),('http://192.168.10.175:8080','192.168.10.225'),('http://192.168.10.175:8080','192.168.10.175')):
   with self.assertRaises(AssertionError):RemoteLink(origin,256,0,commissioned_host=host)
  link=RemoteLink('http://192.168.10.225:8080',256,0,commissioned_host='192.168.10.225')
  try:self.assertEqual(link.target.hostname,'192.168.10.225')
  finally:link.close()
 def test_windows_requires_explicit_matching_commissioned_target(self):
  with self.assertRaises(AssertionError):RemoteLink('http://192.168.10.226:8080',256,0)
  with self.assertRaises(AssertionError):RemoteLink('http://192.168.10.185:8080',256,0,commissioned_host='192.168.10.226')
  link=RemoteLink('http://192.168.10.226:8080',256,0,commissioned_host='192.168.10.226')
  try:self.assertEqual(link.target.hostname,'192.168.10.226')
  finally:link.close()
if __name__=='__main__':unittest.main()
