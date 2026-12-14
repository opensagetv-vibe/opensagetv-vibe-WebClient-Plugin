"""Offline capture/action guards; API/capture completion never proves pictures."""
import ast,unittest
from pathlib import Path
S=(Path(__file__).resolve().parents[1]/'scripts/iphone-vpn-action-capture.py').read_text(encoding='utf-8')
class VpnActionCaptureTests(unittest.TestCase):
 def test_bounded_owned_fixture(self):
  ast.parse(S)
  for token in ('choices=range(8,31)',"'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121'","contexts')!=[identity]",'mediaFileId'):
   self.assertIn(token,S)
  self.assertIn('!=20905',S)
 def test_no_automatic_pass_or_replay(self):
  self.assertIn('passed=False',S)
  self.assertNotIn("report['passed']=True",S)
  self.assertIn('visualReviewRequired=True',S)
  self.assertEqual(S.count("mcp('media.watch'"),1)
  self.assertIn("report['intent']=True",S)
  self.assertNotIn('while ',S)
 def test_short_capture_is_not_success(self):
  for token in ('captureDurationSeconds','captureFrames','a.seconds-1.5',
                'Short HDMI capture after control','initialSourceMediaId=20905',
                "requestedChannel='7.1'"):
   self.assertIn(token,S)
  self.assertLess(S.index('Short HDMI capture after control'),S.index("report['captureCompleted']=True"))
if __name__=='__main__':unittest.main()
