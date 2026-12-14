"""Offline source guards only, not cellular/VPN playback evidence."""
import ast,unittest
from pathlib import Path
SOURCE=(Path(__file__).resolve().parents[1]/'scripts/phone-vpn-health-field.py').read_text(encoding='utf-8')
class PhoneVpnHealthTests(unittest.TestCase):
 def test_syntax_and_bounds(self):
  ast.parse(SOURCE)
  self.assertIn('15<=a.seconds<=180',SOURCE)
  self.assertIn("'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-121'",SOURCE)
 def test_exact_fresh_source_and_revision(self):
  for token in ("get('contexts')!=[identity]","get('mediaFileId')!=a.media_id",'len(fresh)!=1',
                "get('browserFeedbackAgeMs',10000)<5000","playback_revision(ROOT)","fresh[0]['session']!=owned"):
   self.assertIn(token,SOURCE)
 def test_read_only_and_no_picture_claim(self):
  for token in ("'media.watch'","'media.seek'","'media.control'","'ui.command'",'wireless_inspect'):
   self.assertNotIn(token,SOURCE)
  self.assertIn('physicalPictureProof=False',SOURCE)
  self.assertIn('reportedClockAdvanceMs',SOURCE)
if __name__=='__main__':unittest.main()
