import unittest
from playback_measurement import retained_rate_ceiling
class RetainedRateCeiling(unittest.TestCase):
 def test_pressure_does_not_read_nonexistent_switching_history(self):self.assertEqual(retained_rate_ceiling({'pressureStableRateKbps':750}),750)
 def test_inplace_uses_last_actual_requested_target(self):self.assertEqual(retained_rate_ceiling({'inPlace':{'changes':[{'targetKbps':750},{'targetKbps':900}]}}),900)
 def test_switching_retains_existing_oracle(self):self.assertEqual(retained_rate_ceiling({'switchingRates':[1000,1250]}),1250)
 def test_missing_invalid_or_bool_never_becomes_a_pass(self):
  for row in ({},{'switchingRates':[]},{'pressureStableRateKbps':True},{'pressureStableRateKbps':0}):
   with self.assertRaises((KeyError,IndexError,ValueError)):retained_rate_ceiling(row)
if __name__=='__main__':unittest.main()
