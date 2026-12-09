"""Audio field gate cannot mistake an old decoder epoch for a completed seek."""
import ast,unittest
from pathlib import Path
from types import SimpleNamespace
tree=ast.parse(Path(__file__).with_name('installed-selected-audio.py').read_text())

def function(name,scope):
    node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
    exec(compile(ast.Module(body=[node],type_ignores=[]),'<audio-custody>','exec'),scope)
    return scope[name]

def once(predicate,label):
    value=predicate()
    if value is None or value is False:raise TimeoutError(label)
    return value

class Custody(unittest.TestCase):
    def test_replacement_requires_new_presented_source_and_file_target(self):
        for token,frame_id,file_ms,passed in (
            ('new','new',120001,True),('old','old',120001,False),
            ('new','old',120001,False),('new','new',1000,False),
            ('new','new',135000,False)):
            with self.subTest(token=token,frame=frame_id,time=file_ms):
                state={'session':token}
                call=function('replacement',dict(settings=lambda _:state,picture=lambda:dict(producer=frame_id,fileTimeMs=file_ms),wait=once))
                if passed:self.assertIs(call(2,'old',120000),state)
                else:
                    with self.assertRaises(TimeoutError):call(2,'old',120000)

    def test_advancing_never_spans_producer_or_clock_epoch(self):
        base=dict(producer='new',startSeconds=120,time=1,width=854,paused=False,error=None,frames=30)
        for changes,passed in (
            (dict(time=3,frames=90),True),
            (dict(time=3,frames=90,producer='other'),False),
            (dict(time=3,frames=90,startSeconds=0),False),
            (dict(time=1.1,frames=90),False),
            (dict(time=3,frames=35),False),
            (dict(time=3,frames=90,paused=True),False)):
            with self.subTest(changes=changes):
                samples=iter([base,base,dict(base,**changes)])
                call=function('advancing',dict(picture=lambda:next(samples),wait=once,page=SimpleNamespace(wait_for_timeout=lambda _:None)))
                if passed:self.assertEqual(call({'session':'new'})['after']['time'],3)
                else:
                    with self.assertRaises(AssertionError):call({'session':'new'})

if __name__=='__main__':unittest.main()
