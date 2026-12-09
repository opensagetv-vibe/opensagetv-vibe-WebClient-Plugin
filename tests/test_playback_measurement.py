import unittest
from playback_measurement import target_buffered,event_to_picture,current_socket_received,confirmed_encoder_target

class MeasurementTests(unittest.TestCase):
    def test_native_confirmed_target_overrides_static_startup_not_pending_request(self):
        settings={'effective':{'videoTargetKbps':1000}}
        control={'available':True,'sameProcess':True,'appliedKbps':300,'requestedKbps':375,'state':'requested'}
        self.assertEqual(confirmed_encoder_target(settings,control),300)
        for bad in ({**control,'appliedKbps':0},{**control,'appliedKbps':True},{**control,'available':False},{**control,'sameProcess':False},None):
            self.assertEqual(confirmed_encoder_target(settings,bad),1000)
        with self.assertRaises(ValueError):confirmed_encoder_target({})
    def test_socket_bytes_must_belong_to_current_source(self):
        old={'producer':'old','bytes':0,'frames':0,'closed':True}
        current={'producer':'current','bytes':1000,'frames':4,'closed':False}
        self.assertTrue(current_socket_received([old,current],'current'))
        self.assertTrue(current_socket_received([{**current,'closed':True}],'current'))
        self.assertFalse(current_socket_received([current],'next'))
        self.assertFalse(current_socket_received([{**old,'bytes':1000,'frames':4},{**current,'bytes':0}],'current'))
        for sockets,producer in ((None,'current'),([],None),([current],''),([None,{'producer':'current','bytes':True,'frames':1}],'current')):
            self.assertFalse(current_socket_received(sockets,producer))
    def test_same_browser_event_phase(self):
        value={'firstPictureWallMs':2000.5,'picturePhases':[{'phase':'playbackStart','ms':350,'producer':'owned'}]}
        self.assertEqual(event_to_picture(value),1650.5)
        for bad in ({},{'firstPictureWallMs':False},{'firstPictureWallMs':float('nan')},
                    {**value,'picturePhases':[]},{**value,'picturePhases':value['picturePhases']*2},
                    {**value,'picturePhases':[{'phase':'playbackStart','ms':2100,'producer':'owned'}]},
                    {**value,'picturePhases':[{'phase':'playbackStart','ms':-1,'producer':'owned'}]},
                    {**value,'picturePhases':[{'phase':'playbackStart','ms':350}]},
                    {**value,'picturePhases':[None]}):
            self.assertIsNone(event_to_picture(bad))
    def snapshot(self,**region):return {'startSeconds':120,'element':{'buffered':dict(available=True,ranges=[[2,16]],truncated=False,**region)}}
    def test_real_diagnostic_shape_and_relative_epoch(self):
        value=self.snapshot()
        self.assertTrue(target_buffered(value,125000))
        self.assertTrue(target_buffered(value,122000))
        self.assertTrue(target_buffered(value,136000))
        self.assertFalse(target_buffered(value,120000))
        self.assertFalse(target_buffered(value,140000))
    def test_unknown_is_not_unbuffered(self):
        self.assertIsNone(target_buffered({},125000))
        value=self.snapshot();value['element']['buffered']['available']=False
        self.assertIsNone(target_buffered(value,125000))
        value=self.snapshot();value['element']['buffered']['truncated']=True
        self.assertTrue(target_buffered(value,125000))
        self.assertIsNone(target_buffered(value,140000))
    def test_bad_range_or_anchor_does_not_invent_an_observation(self):
        for pair in ([16,2],['2',16],[2,float('nan')],[2]):
            value=self.snapshot();value['element']['buffered']['ranges']=[pair]
            self.assertIsNone(target_buffered(value,125000))
        value=self.snapshot();value['startSeconds']=None
        self.assertIsNone(target_buffered(value,125000))

if __name__=='__main__':unittest.main()
