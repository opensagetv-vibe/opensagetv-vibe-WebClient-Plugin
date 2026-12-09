import copy,unittest
from nvidia_filter_evidence import passed_filter_row_key

class FilterEvidence(unittest.TestCase):
    def row(self):
        return dict(engine='chromium',mode='websocket',actual='websocket',passed=True,
                    filterSelection=dict(deinterlace='auto',filter='auto'),
                    seeks=[dict(actual='websocket')],
                    producerTiming=dict(encoder='h264_nvenc',hardwareDecode=True,hardwareFilters=True),
                    filterProcessCommands=['ffmpeg.real -vf yadif_cuda -c:v h264_nvenc'])
    def test_strict_positive(self):
        self.assertEqual(('chromium','websocket','auto','auto'),passed_filter_row_key(self.row()))
    def test_failed_or_fallback_row_is_not_qualification(self):
        for key,value in [('passed',False),('actual','mpegts'),('seeks',[]),('seeks',[dict(actual='mpegts')]),('filterProcessCommands',[])]:
            row=self.row();row[key]=value;self.assertIsNone(passed_filter_row_key(row))
    def test_manual_software_filter_is_not_full_gpu(self):
        row=self.row();row['filterSelection']['filter']='bwdif'
        self.assertIsNone(passed_filter_row_key(row))
        row['producerTiming']['hardwareFilters']=False
        self.assertEqual(('chromium','websocket','auto','bwdif'),passed_filter_row_key(row))
    def test_disabled_deinterlace_can_still_scale_on_gpu(self):
        row=self.row();row['filterSelection']=dict(deinterlace='off',filter='yadif')
        self.assertEqual(('chromium','websocket','off','yadif'),passed_filter_row_key(row))
    def test_wrong_encoder_unknown_choice_or_ambiguous_producer_refused(self):
        for mutate in [lambda r:r['producerTiming'].update(encoder='libx264'),
                       lambda r:r['filterSelection'].update(filter='invented'),
                       lambda r:r.update(filterProcessCommands=['one','two'])]:
            row=copy.deepcopy(self.row());mutate(row);self.assertIsNone(passed_filter_row_key(row))
if __name__=='__main__':unittest.main()
