"""Offline ownership/source guards, not physical phone playback proof."""
import ast,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=(ROOT/'scripts/phone-owned-live-control.py').read_text(encoding='utf-8')
T=(ROOT/'scripts/phone-live-tuner-guard.py').read_text(encoding='utf-8')
class OwnedLiveTests(unittest.TestCase):
 def test_exact_accepted_owner_before_one_control(self):
  ast.parse(S)
  for text in ("path.parent!=base", "get('action')!='live-7.1'",
               "get('receipt',{}).get('accepted')", "contexts')!=[identity]",
               "get('mediaFileId')!=mid", "get('channelNumber')!='7.1'"):
   self.assertIn(text,S)
  self.assertNotIn('while ',S)
  for forbidden in ("'channel.tune'", "'media.watch'", "'recording.cancel'", 'restart'):
   self.assertNotIn(forbidden,S)
 def test_read_only_assignment_guard_supports_signed_ids(self):
  ast.parse(T)
  self.assertIn(r'mmc/encoders/(-?\d+)',T)
  self.assertIn("'10703705-3' not in",T)
  self.assertIn("len(free)==1",T)
  for forbidden in ('files.put(', 'files.write(', "'channel.tune'", 'docker restart'):
   self.assertNotIn(forbidden,T)
if __name__=='__main__':unittest.main()
