"""Pinned optional libraries, Java8 and narrow initializer filtering contract."""
import hashlib,io,json,zipfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class PackageTest(unittest.TestCase):
 def test_exact_plugin_libraries_without_host_replacement(self):
  lock=json.loads((ROOT/'third_party/websocket-dependencies.json').read_text())
  with zipfile.ZipFile(ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/output/dist/SageTVWebPlayer.war') as war:
   expected={'WEB-INF/lib/'+r['name']+'-'+lock['version']+'.jar':r for r in lock['artifacts'] if r['bundle']}
   self.assertEqual({n for n in war.namelist() if n.startswith('WEB-INF/lib/') and n.endswith('.jar')},set(expected))
   for name,row in expected.items():
    original=(ROOT/'../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/deps/websocket'/lock['version']/Path(name).name).read_bytes()
    self.assertEqual(hashlib.sha256(original).hexdigest(),row['sha256'])
    data=war.read(name)
    if row['name']!='websocket-server':self.assertEqual(original,data)
    with zipfile.ZipFile(io.BytesIO(data)) as derived,zipfile.ZipFile(io.BytesIO(original)) as upstream:
     removed={'META-INF/services/javax.servlet.ServletContainerInitializer'} if row['name']=='websocket-server' else set()
     self.assertEqual(set(derived.namelist()),set(upstream.namelist())-removed)
     for path in derived.namelist():
      self.assertEqual(derived.read(path),upstream.read(path))
      if path.endswith('.class'):self.assertLessEqual(int.from_bytes(derived.read(path)[6:8],'big'),52)
     self.assertTrue(any('LICENSE' in n.upper() for n in derived.namelist()))
 def test_war_only_public_api_and_no_core_override(self):
  config=(ROOT/'src/main/webapp/WEB-INF/jetty-web.xml').read_text()
  self.assertNotIn('SystemClass',config)
  for module in ('util','io','http','server','servlet'):self.assertIn('-org.eclipse.jetty.'+module+'.',config)
  source=(ROOT/'src/main/java/org/opensagetv/webplayer/WebSocketMediaServlet.java').read_text()
  self.assertIn('new DeflaterPool(0,',source);self.assertIn('new InflaterPool(0,true)',source)
  self.assertIn('response.setExtensions(java.util.Collections.emptyList())',source)
  self.assertIn('response.sendError(status,',source)
if __name__=='__main__':unittest.main()
