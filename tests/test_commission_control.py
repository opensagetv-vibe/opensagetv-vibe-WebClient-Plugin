import http.server,json,socket,threading,unittest
from urllib.error import URLError
from commission_control import CommissionControl

class ControlTests(unittest.TestCase):
 def setUp(self):
  owner=self;self.requests=[]
  class Handler(http.server.BaseHTTPRequestHandler):
   protocol_version='HTTP/1.1'
   def log_message(self,*args):pass
   def do_POST(self):
    data=self.rfile.read(int(self.headers.get('Content-Length','0')))
    owner.requests.append((self.client_address,self.path,data,self.headers.get('Authorization')))
    if self.path=='/drop':
     self.close_connection=True;self.connection.shutdown(socket.SHUT_RDWR);self.connection.close();return
    status=409 if self.path=='/reject' else 200
    payload=json.dumps({'error':'checkpoint changed'} if status==409 else {'ok':True}).encode()
    self.send_response(status);self.send_header('Content-Length',str(len(payload)));self.end_headers();self.wfile.write(payload)
  self.server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);self.server.daemon_threads=True
  self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
  base='http://127.0.0.1:'+str(self.server.server_port)
  self.cfg=dict(address='127.0.0.1',web_base_url=base,core_mcp_base_url=base,core_mcp_token='test-token',web_username='test',web_password='not-a-real-secret')
  self.control=CommissionControl(self.cfg)
 def tearDown(self):self.control.close();self.server.shutdown();self.server.server_close();self.thread.join(2)
 def test_keepalive_reuses_connection_and_sends_each_command_once(self):
  for command in ('state','watch','seek'):self.assertTrue(self.control.request(self.cfg,'/control',dict(action=command),mcp=True)['ok'])
  self.assertEqual(len(self.requests),3);self.assertEqual(len(set(x[0] for x in self.requests)),1)
  self.assertEqual([x[2] for x in self.requests],[b'action=state',b'action=watch',b'action=seek'])
  self.assertTrue(all(x[3]=='Bearer test-token' for x in self.requests))
 def test_uncertain_dropped_command_is_never_replayed(self):
  with self.assertRaises(URLError):self.control.request(self.cfg,'/drop',dict(action='watch'),mcp=True)
  self.assertEqual(len(self.requests),1)
  self.assertTrue(self.control.request(self.cfg,'/control',dict(action='inspect'),mcp=True)['ok'])
  self.assertEqual(len(self.requests),2)
 def test_rejected_command_is_not_replayed(self):
  with self.assertRaisesRegex(RuntimeError,'HTTP 409: checkpoint changed'):self.control.request(self.cfg,'/reject',dict(action='seek'))
  self.assertEqual(len(self.requests),1)
 def test_config_and_origin_mismatch_refused_before_request(self):
  changed=dict(self.cfg,address='192.168.10.175')
  with self.assertRaises(ValueError):CommissionControl(changed)
  with self.assertRaises(ValueError):self.control.request(changed,'/control',{})
  for path in ('//other.invalid/control','http://other.invalid/control','/control\r\nX: nope'):
   with self.assertRaises(ValueError):self.control.request(self.cfg,path,{})
  self.assertFalse(self.requests)
 def test_concurrent_workers_have_separate_connections(self):
  threads=[threading.Thread(target=lambda:self.control.request(self.cfg,'/control',dict(action='state'),mcp=True)) for _ in range(2)]
  for t in threads:t.start()
  for t in threads:t.join(3);self.assertFalse(t.is_alive())
  self.assertEqual(len(self.requests),2);self.assertEqual(len(set(x[0] for x in self.requests)),2)

if __name__=='__main__':unittest.main()
