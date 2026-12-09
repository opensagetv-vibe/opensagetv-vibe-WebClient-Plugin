import unittest
from installed_playback_cleanup import observe_final_state

class CleanupEvidence(unittest.TestCase):
    def test_owned_recording_consumer_is_not_relabelled_restart_idle(self):
        report={'passed':True}
        state=dict(ok=True,safeToRestart=False,recordingCount=1,uiContextCount=0,connectedClientCount=0)
        check=lambda value:value==state
        self.assertTrue(observe_final_state(report,lambda:state,lambda:dict(activeSockets=0,activeWriters=0),activity_check=check))
        self.assertFalse(report['finalActivity']['safeToRestart'])
        self.assertEqual(report['finalActivity']['recordingCount'],1)

    def test_idle_zero_sockets(self):
        report={'passed':True}
        self.assertTrue(observe_final_state(report,lambda:{'ok':True,'safeToRestart':True,'recordingCount':0,'uiContextCount':0,'connectedClientCount':0},lambda:{'activeSockets':0,'activeWriters':0}))
        self.assertTrue(report['passed'])

    def test_outage_preserves_prior_evidence_as_incomplete(self):
        report={'passed':True,'rows':[{'passed':True,'engine':'chromium'}]}
        def unavailable():raise TimeoutError('test host unavailable')
        self.assertFalse(observe_final_state(report,unavailable,unavailable))
        self.assertFalse(report['passed']);self.assertTrue(report['rows'][0]['passed'])
        self.assertEqual(report['finalActivity'],{'unknown':True})
        self.assertEqual(len(report['finalizationErrors']),2)

    def test_unknown_or_leaked_is_not_zero(self):
        idle={'ok':True,'safeToRestart':True,'recordingCount':0,'uiContextCount':0,'connectedClientCount':0}
        for activity,sockets in (({},{}),(dict(idle,recordingCount=False),{'activeSockets':0,'activeWriters':0}),(idle,{'activeSockets':False,'activeWriters':0}),(idle,{'activeSockets':1,'activeWriters':0})):
            report={'passed':True}
            self.assertFalse(observe_final_state(report,lambda:activity,lambda:sockets))
            self.assertFalse(report['passed'])

if __name__=='__main__':unittest.main()
