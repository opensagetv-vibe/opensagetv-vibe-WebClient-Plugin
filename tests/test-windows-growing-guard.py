"""Pure guard checks; no live server calls, playback or recording writes."""
import ast
from pathlib import Path
from types import SimpleNamespace
import unittest

source=Path(__file__).with_name('installed-websocket.py').read_text()
function=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='test_consumer_idle')

class WindowsGrowingGuard(unittest.TestCase):
    def test_seek_target_stays_inside_observed_recording_not_future_file(self):
        node=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='growing_seek_target')
        namespace={};exec(compile(ast.Module(body=[node],type_ignores=[]),'<growing-seek-target>','exec'),namespace)
        target=namespace['growing_seek_target']
        self.assertEqual(52200,target(120000,67200))
        self.assertEqual(120000,target(120000,180000))
        self.assertEqual(30000,target(30000,90000))
        for available in (0,15000,30000):
            with self.assertRaises(AssertionError):target(120000,available)

    def make(self, *, growing=True, recordings=None, scheduled=True, pairs=None,job=None):
        args=SimpleNamespace(growing_media_id=41 if growing else 0,growing_airing_id=51,growing_job_id='a'*32 if job is not None else '')
        calls=[]
        def call(path):
            calls.append(path)
            if '/recordings?' in path:return {'recordings':[{'id':41,'recording':True}] if recordings is None else recordings}
            if 'recordStatus' in path:return {'scheduled':scheduled}
            return {'airings':[{'airingId':51,'mediaId':41,'manualRecord':True}] if pairs is None else pairs}
        def mcp(action,**values):
            calls.append((action,values));return job
        namespace={'a':args,'call':call,'mcp':mcp,'report':{}}
        exec(compile(ast.Module(body=[function],type_ignores=[]),'<bounded-growing-guard>','exec'),namespace)
        return namespace['test_consumer_idle'],calls,namespace['report']

    @staticmethod
    def activity(**changes):
        return dict(recordingCount=1,uiContextCount=0,connectedClientCount=0,safeToRestart=False,**changes)

    def test_exact_owned_pair_is_consumer_ready_not_restart_idle(self):
        f,_,report=self.make();state=self.activity()
        self.assertTrue(f(state));self.assertFalse(state['safeToRestart'])
        self.assertFalse(report['ownedGrowingRecording']['restartIdle'])

    def test_exact_mcp_job_custody_never_cancels_or_claims_restart_idle(self):
        job=dict(recording=True,mediaFileId=41,airingId=51,stopSubmitted=False)
        f,calls,report=self.make(job=job)
        self.assertTrue(f(self.activity()))
        self.assertEqual(calls,[('recording.test',dict(operation='status',job_id='a'*32))])
        self.assertFalse(report['ownedGrowingRecording']['restartIdle'])
        for changes in (dict(recording=False),dict(mediaFileId=42),dict(airingId=52),dict(stopSubmitted=True)):
            f,_,_=self.make(job=dict(job,**changes));self.assertFalse(f(self.activity()))

    def test_regular_run_still_requires_independent_idle(self):
        f,calls,_=self.make(growing=False)
        self.assertFalse(f(self.activity()));self.assertTrue(f({'safeToRestart':True}));self.assertEqual(calls,[])

    def test_natural_end_is_cleanup_idle_not_growing_preflight(self):
        f,_,report=self.make();state=self.activity();state.update(recordingCount=0,safeToRestart=True)
        self.assertFalse(f(state));self.assertTrue(f(state,allow_finished=True))
        self.assertTrue(report['growingRecordingEndedAtCleanup'])

    def test_foreign_activity_is_refused_without_requesting_library(self):
        for key,value in (('recordingCount',0),('recordingCount',2),('uiContextCount',1),('connectedClientCount',1)):
            f,calls,_=self.make();state=self.activity();state[key]=value
            self.assertFalse(f(state));self.assertEqual(calls,[])

    def test_wrong_or_additional_recording_is_refused(self):
        for rows in ([],[{'id':42,'recording':True}],[{'id':41,'recording':False}],[{'id':41,'recording':True},{'id':42,'recording':True}]):
            f,_,_=self.make(recordings=rows);self.assertFalse(f(self.activity()))

    def test_no_reservation_or_wrong_airing_pair_is_refused(self):
        f,_,_=self.make(scheduled=False);self.assertFalse(f(self.activity()))
        for pairs in ([],[{'airingId':51,'mediaId':42,'manualRecord':True}],[{'airingId':52,'mediaId':41,'manualRecord':True}],[{'airingId':51,'mediaId':41,'manualRecord':False}]):
            f,_,_=self.make(pairs=pairs);self.assertFalse(f(self.activity()))

if __name__=='__main__':unittest.main()
