from array import array
import math,sys,unittest
from selected_audio_evidence import selected_tone

def pcm(frequencies):
    values=array('f',(sum(math.sin(2*math.pi*f*i/48000) for f in frequencies)*.1 for i in range(48000)))
    if sys.byteorder!='little':values.byteswap()
    return values.tobytes()

class ToneEvidence(unittest.TestCase):
    def test_actual_tone_not_label(self):
        for hz in (440,1000):
            raw=pcm([hz]);self.assertTrue(selected_tone(raw,hz)['passed'])
            self.assertFalse(selected_tone(raw,440 if hz==1000 else 1000)['passed'])
    def test_silent_mixed_truncated_and_unknown_rejected(self):
        self.assertFalse(selected_tone(bytes(48000*4),440)['passed'])
        self.assertFalse(selected_tone(pcm([440,1000]),440)['passed'])
        for raw,hz in ((b'123',440),(b'',440),(pcm([440]),123)):
            with self.assertRaises(ValueError):selected_tone(raw,hz)

if __name__=='__main__':unittest.main()
