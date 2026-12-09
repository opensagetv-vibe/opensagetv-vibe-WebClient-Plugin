"""New native AMD acceptance cannot silently reuse historical NVIDIA custody."""
from pathlib import Path
import ast
from types import SimpleNamespace
import subprocess
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]


class NativeAmdScope(unittest.TestCase):
    def test_exact_growing_regression_target_scope(self):
        tree=ast.parse((ROOT/'tests/installed-websocket.py').read_text())
        guard=next(n for n in ast.walk(tree) if isinstance(n,ast.Assert) and
                   isinstance(n.msg,ast.Constant) and n.msg.value=='Exact owned native growing regression scope required')
        expression=compile(ast.Expression(guard.test),'<growing-regression-scope>','eval')
        baseline=dict(amd_linux225=True,run_ubuntu225=True,task='WEB-168',growing_media_id=115460,growing_job_id='owned')
        self.assertTrue(eval(expression,{'a':SimpleNamespace(**baseline)}))
        for key,value in [('amd_linux225',False),('run_ubuntu225',False),('task','WEB-167'),('growing_media_id',0),('growing_job_id','')]:
            self.assertFalse(eval(expression,{'a':SimpleNamespace(**{**baseline,key:value})}),(key,value))

    def test_pacing_gate_keeps_native_lane_exact_and_legacy_gate(self):
        tree=ast.parse((ROOT/'tests/installed-websocket.py').read_text())
        guard=next(n for n in tree.body if isinstance(n,ast.Assert) and
                   isinstance(n.msg,ast.Constant) and isinstance(n.msg.value,str) and
                   n.msg.value.startswith('Producer pacing requires'))
        expression=compile(ast.Expression(guard.test),'<pacing-scope>','eval')
        baseline=dict(producer_buffer=True,task='WEB-168',amd_linux225=True,
                      run_ubuntu225=True,adaptive=True,inplace_test=True,modes='hls',remote_kbps=0)
        allowed=lambda changes:eval(expression,{'a':SimpleNamespace(**{**baseline,**changes})})
        self.assertTrue(allowed({}))
        self.assertTrue(allowed(dict(task='WEB-149',adaptive=False,amd_linux225=False)))
        for changes in (dict(task='WEB-167'),dict(amd_linux225=False),
                        dict(run_ubuntu225=False),dict(adaptive=False),
                        dict(inplace_test=False),dict(modes='websocket'),dict(remote_kbps=800)):
            self.assertFalse(allowed(changes),changes)

    def test_refuses_missing_wrong_host_task_backend_before_private_config(self):
        for argv in (
            ['--amd-linux225','--run-stock232','--task','WEB-168','--hardware-encoder','vaapi'],
            ['--amd-linux225','--run-ubuntu225','--task','WEB-155','--hardware-encoder','vaapi'],
            ['--amd-linux225','--run-ubuntu225','--task','WEB-168','--hardware-encoder','nvenc'],
        ):
            result=subprocess.run([sys.executable,str(ROOT/'tests/installed-websocket.py'),*argv],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn('Native AMD requires exact225/WEB-168/VAAPI scope',result.stderr)

    def test_actual_command_witness_remains_exact(self):
        source=(ROOT/'tests/installed-websocket.py').read_text()
        self.assertIn("cfg.get('qualification_profile')=='amd-linux225'",source)
        self.assertIn("'-c:v h264_vaapi' in actualCommand and '/dev/dri/renderD129' in actualCommand",source)
        self.assertIn("'deinterlace_vaapi=' in actualCommand",source)
        self.assertIn("'yadif_cuda=' in actualCommand",source)  # old NVIDIA scope retained

    def test_growing_auto_filter_checks_real_source_field_order(self):
        source=(ROOT/'tests/installed-websocket.py').read_text()
        self.assertIn("row['sourceFieldOrder']=sourceFields[0].get('field_order','unknown')",source)
        self.assertIn("a.deinterlace=='auto' and row.get('sourceFieldOrder')=='progressive'",source)
        self.assertIn("assert 'deinterlace_vaapi=' not in actualCommand,'Auto must preserve verified progressive source'",source)
        self.assertIn("else:assert 'deinterlace_vaapi=' in actualCommand,actualCommand",source)

    def test_rate_measurement_requires_new_post_ack_output_and_original_threshold(self):
        source=(ROOT/'tests/installed-websocket.py').read_text()
        self.assertIn('len(set(files)-acknowledgedSegments)<5',source)
        self.assertIn("sorted(set(files)-acknowledgedSegments)[-5:]",source)
        self.assertIn("'Measured output DTS discontinuity'",source)
        self.assertIn("changes[1]['measuredVideoKbps']>changes[0]['measuredVideoKbps']*1.1",source)

    def test_native_controls_use_existing_no_replay_keepalive(self):
        source=(ROOT/'tests/installed-websocket.py').read_text()
        self.assertIn('if nativeWindows or a.amd_linux225:\n from commission_control import CommissionControl',source)
        self.assertIn("report['controlTransport']='thread-owned keep-alive; commands never retried'",source)

    def test_native_lan_requires_actual_bound_without_forcing_throttle(self):
        source=(ROOT/'tests/installed-websocket.py').read_text()
        self.assertIn("if a.amd_linux225 and a.inplace_test:\n       # Native readrate1/burst6",source)
        self.assertIn("s['gate'].get('leadBudgetMs')==min(30000,max(6000,s['gate']['bufferedAheadMs']+6000))",source)
        self.assertIn("else:assert samples[-1]['gate']['blockedMs']>0,samples",source)

    def test_native_remote_requires_real_reduction_and_same_encoder(self):
        source=(ROOT/'tests/installed-websocket.py').read_text()
        self.assertIn("assert samples and all(x['producer']==state['id'] for x in samples)",source)
        self.assertIn("row['nativePressureEncoderAfter']==row['nativePressureEncoderBefore']",source)
        self.assertIn("row['nativeRecoveryEncoderAfter']==row['nativeRecoveryEncoderBefore']",source)
        self.assertIn("min(rates)<seed if a.expect_rate=='down' else max(rates)>seed",source)


if __name__=='__main__':unittest.main()
