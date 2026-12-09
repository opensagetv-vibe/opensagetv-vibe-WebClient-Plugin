"""Offline CLI guard tests: no browser, credentials, network or artifact writes."""
import argparse,ast,os,sys,unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

SOURCE=Path(__file__).with_name('installed-websocket.py')
tree=ast.parse(SOURCE.read_text())
start=next(i for i,n in enumerate(tree.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='p' for t in n.targets))
end=next(i for i,n in enumerate(tree.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='s' for t in n.targets))
guards=compile(ast.Module(body=tree.body[start:end],type_ignores=[]),str(SOURCE),'exec')

def validate(*arguments):
    namespace={'argparse':argparse,'os':os}
    with patch.object(sys,'argv',['native-scope-test',*arguments]):exec(guards,namespace)
    return namespace['a']

class NativeIntelScope(unittest.TestCase):
    def test_native_growing_requires_opaque_job_and_nonadaptive_quick_scope(self):
        base=['--run-windows185','--task','WEB-163','--hardware-encoder','qsv','--quick','--growing-media-id','41','--growing-airing-id','51']
        self.assertEqual(validate(*(base+['--growing-job-id','a'*32])).growing_media_id,41)
        for args in (base,base+['--growing-job-id','bad'],base+['--growing-job-id','a'*32,'--adaptive'],[v for v in base if v!='--quick']+['--growing-job-id','a'*32]):
            with self.subTest(args=args),self.assertRaises(AssertionError):validate(*args)

    def test_native_growing_preserves_exact_windows_process_observer(self):
        source=SOURCE.read_text()
        anchor=source.index("row['growingProducer']")
        self.assertIn("if not (a.run_windows185 or a.run_windows176):row['filterProcessCommands']",source[anchor:anchor+700])
        self.assertIn("WindowsEncoderEvidence(ROOT,state['id'],'windows_amd' if a.run_windows176 else 'windows_fixed')",source)

    def test_tuner_loan_observation_does_not_retarget_native_connection_pool(self):
        source=SOURCE.read_text()
        self.assertLess(source.index('commissionRequest=C.request'),source.index('C.request=controlPool.request'))
        self.assertIn("loan=commissionRequest(C.configuration('vibe'),'/v1/control',{'action':'server.activity'},mcp=True)",source)
        self.assertIn("all(loan.get(key)==0 for key in ('recordingCount','uiContextCount','connectedClientCount'))",source)

    def test_remote_link_only_adds_the_exact_commissioned185_origin(self):
        body=ast.parse(SOURCE.with_name('remote_link.py').read_text())
        constructor=next(n for n in ast.walk(body) if isinstance(n,ast.FunctionDef) and n.name=='__init__')
        guard=next(n for n in constructor.body if isinstance(n,ast.Assert))
        predicate=compile(ast.Expression(guard.test),'<remote-origin>','eval')
        for host in ('192.168.10.185','192.168.10.225','192.168.10.226','192.168.10.232'):
            self.assertTrue(eval(predicate,{'commissioned_host':host}))
        for host in ('192.168.10.175','other.invalid','127.0.0.1'):
            self.assertFalse(eval(predicate,{'commissioned_host':host}))

    def test_native_audio_reuses_control_without_replaying_and_closes_page_first(self):
        source=SOURCE.with_name('installed-selected-audio.py').read_text()
        self.assertIn('controlPool=CommissionControl(cfg)',source)
        self.assertIn('future=controlWorker.submit(controlPool.request',source)
        self.assertIn('commands never retried',source)
        start=source.index('def retire():')
        self.assertLess(source.index('browser_call(page.close)',start),source.index("dict(action='stop'",start))
        self.assertIn('observe_final_state(report,',source)

    def test_native_cpu_filter_requires_loaded_frame_domain_correction(self):
        source=SOURCE.read_text()
        self.assertIn("'hwdownload,format=nv12,'+a.deinterlace_filter+'=' in actualCommand",source)
        self.assertIn("if not a.expect_encode_only:",source)

    def test_native_audio_tool_cannot_mutate_an_unscoped_server(self):
        body=ast.parse(SOURCE.with_name('installed-selected-audio.py').read_text()).body
        start=next(i for i,n in enumerate(body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='p' for t in n.targets))
        end=next(i for i,n in enumerate(body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='spec' for t in n.targets))
        code=compile(ast.Module(body=body[start:end],type_ignores=[]),'<audio-scope>','exec')
        def audio(*arguments):
            ns={'argparse':argparse,'os':os}
            with patch.object(sys,'argv',['audio-test',*arguments]):exec(code,ns)
            return ns['args']
        self.assertTrue(audio('--run-stock232').run_stock232)
        self.assertTrue(audio('--run-windows185','--task','WEB-163').run_windows185)
        self.assertTrue(audio('--run-wsl176','--task','WEB-164').run_wsl176)
        for extra in (['--task','WEB-163'],['--run-windows176'],['--qsv-budget']):
            with self.assertRaises(AssertionError):audio('--run-wsl176','--task','WEB-164',*extra)
        amd=['--run-windows176','--task','WEB-164','--engines','chromium','--native-windows-browser']
        with patch.object(os,'name','nt'):
            self.assertTrue(audio(*amd).native_windows_browser)
            self.assertTrue(audio(*(amd+['--engines','webkit'])).native_windows_browser)
            with self.assertRaises(AssertionError):audio(*(amd+['--engines','chromium,webkit']))
            with self.assertRaises(AssertionError):audio('--run-stock232','--native-windows-browser','--engines','chromium')
        with patch.object(os,'name','posix'):
            with self.assertRaises(AssertionError):audio(*amd)
        for args in ([],['--run-windows185'],['--run-stock232','--task','WEB-163'],['--run-windows185','--task','WEB-163','--qsv-budget'],['--run-stock232','--run-windows185','--task','WEB-163']):
            with self.subTest(args=args),self.assertRaises(AssertionError):audio(*args)

    def test_native_decoder_eof_keeps_legacy_default_and_scopes_qsv(self):
        body=ast.parse(SOURCE.with_name('stock-windows-hls-eof.py').read_text()).body
        start=next(i for i,n in enumerate(body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='p' for t in n.targets))
        end=next(i for i,n in enumerate(body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='android' for t in n.targets))
        code=compile(ast.Module(body=body[start:end],type_ignores=[]),'<eof-scope>','exec')
        def eof(*arguments):
            ns={'argparse':argparse,'__doc__':''}
            with patch.object(sys,'argv',['eof-test',*arguments]):exec(code,ns)
            return ns['a']
        self.assertEqual(eof('--run-stock185','--engine','webkit').task,'MIM-WIN-001')
        args=['--run-stock185','--engine','webkit','--task','WEB-163','--encoder','qsv']
        self.assertEqual(eof(*args).encoder,'qsv')
        with self.assertRaises(AssertionError):eof('--run-stock185','--engine','webkit','--encoder','qsv')
        with self.assertRaises(AssertionError):eof(*(args+['--candidate-playback']))
    def test_disconnect_cannot_silently_skip_requested_protocol_checks(self):
        with self.assertRaises(AssertionError):validate('--run-stock232','--disconnect','--protocol')
    def test_native_browser_network_comparison_is_exact_host_and_task(self):
        args=['--run-windows185','--task','WEB-163','--hardware-encoder','qsv','--engines','chromium','--native-windows-browser']
        with patch.object(os,'name','nt'):
            self.assertTrue(validate(*args).native_windows_browser)
            with self.assertRaises(AssertionError):validate('--run-stock232','--native-windows-browser')
        with patch.object(os,'name','posix'):
            with self.assertRaises(AssertionError):validate(*args)
    def test_native_tail_checks_cover_both_continuous_and_hls_without_expanding_old_scope(self):
        candidates=[n.test for n in ast.walk(tree) if isinstance(n,ast.If)
            and 'a.quick' in ast.unparse(n.test) and 'a.producer_buffer' in ast.unparse(n.test)]
        self.assertEqual(len(candidates),1)
        predicate=compile(ast.Expression(candidates[0]),'<tail-scope>','eval')
        def tail(task,mode,quick=False):
            return eval(predicate,{'a':SimpleNamespace(task=task,quick=quick,producer_buffer=False),'mode':mode})
        for mode in ('mpegts','hls','websocket'):
            self.assertTrue(tail('WEB-163',mode));self.assertFalse(tail('WEB-163',mode,True))
        self.assertFalse(tail('WEB-159','mpegts'))
        self.assertTrue(tail('WEB-159','hls'))
    def test_native_adapter_observer_does_not_shadow_browser_engine(self):
        loops=[n for n in ast.walk(tree) if isinstance(n,ast.For) and isinstance(n.target,ast.Name) and n.target.id=='engine']
        self.assertEqual(len(loops),1,'Only the outer browser-engine selection owns engine')
        self.assertIn('a.engines',ast.unparse(loops[0].iter))
    def test_explicit185_qsv_encode_only_and_cpu_filters_are_scoped(self):
        base=['--run-windows185','--task','WEB-163','--hardware-encoder','qsv']
        for extra in ([],['--expect-encode-only'],['--expect-encode-only','--deinterlace-filter','bwdif']):
            self.assertTrue(validate(*(base+extra)).run_windows185)
    def test_no_implicit_retarg_boundary_or_unqualified_runtime(self):
        cases=[['--run-windows185'],
               ['--run-windows185','--task','WEB-163'],
               ['--run-windows185','--task','WEB-163','--hardware-encoder','vaapi'],
               ['--run-windows185','--task','WEB-163','--hardware-encoder','qsv','--run-wsl226'],
               ['--run-windows185','--task','WEB-163','--hardware-encoder','qsv','--adaptive','--modes','hls','--inplace-test'],
               ['--run-wsl226','--task','WEB-162','--hardware-encoder','qsv'],
               ['--run-stock232','--task','WEB-163','--hardware-encoder','qsv']]
        for args in cases:
            with self.subTest(args=args),self.assertRaises((AssertionError,SystemExit)):validate(*args)
    def test_existing_targets_keep_their_own_guards(self):
        self.assertTrue(validate('--run-stock232').run_stock232)
        self.assertTrue(validate('--run-windows226','--task','WEB-161').run_windows226)
        self.assertTrue(validate('--run-wsl226','--task','WEB-162','--hardware-encoder','vaapi','--expect-encode-only').run_wsl226)
        with self.assertRaises(AssertionError):validate('--run-windows226','--task','WEB-161','--expect-encode-only')

    def test_amd176_is_exact_host_task_backend_and_honest_frame_policy(self):
        base=['--run-windows176','--task','WEB-164','--hardware-encoder','amf','--expect-encode-only']
        self.assertTrue(validate(*base).run_windows176)
        self.assertTrue(validate(*(base+['--deinterlace-filter','bwdif'])).run_windows176)
        self.assertTrue(validate(*base[:-1]).run_windows176)
        for args in (['--run-windows176'],base+['--run-stock232'],
                     ['--run-windows185','--task','WEB-164','--hardware-encoder','amf','--expect-encode-only'],
                     base+['--adaptive','--modes','hls','--inplace-test']):
            with self.subTest(args=args),self.assertRaises((AssertionError,SystemExit)):validate(*args)

    def test_wpe_observer_experiment_cannot_change_other_acceptance(self):
        base=['--run-windows176','--task','WEB-164','--hardware-encoder','amf','--engines','webkit','--passive-quality-observer']
        self.assertTrue(validate(*base).passive_quality_observer)
        for args in (base+['--engines','chromium'],['--run-stock232','--passive-quality-observer']):
            with self.assertRaises(AssertionError):validate(*args)

    def test_amd_native_chrome_comparison_requires_windows_host(self):
        args=['--run-windows176','--task','WEB-164','--hardware-encoder','amf','--engines','chromium','--native-windows-browser']
        with patch.object(os,'name','nt'):
            self.assertTrue(validate(*args).native_windows_browser)
            with self.assertRaises((AssertionError,SystemExit)):validate(*(args+['--task','WEB-163']))
        with patch.object(os,'name','posix'):
            with self.assertRaises(AssertionError):validate(*args)

    def test_caption_off_requires_real_off_and_bounds_normal_request_recovery(self):
        source=SOURCE.read_text()
        self.assertIn('__vibeTestCaptionState().stvState===0&&!localCaptions.textContent.trim()',source)
        self.assertIn('timeout=35000',source)
        self.assertIn("row['captionOffLatencyMs']",source)

    def test_extended_pressure_observation_is_exact_amd_and_not_a_weaker_pass(self):
        base=['--run-windows176','--task','WEB-164','--hardware-encoder','amf','--adaptive','--remote-kbps','800','--modes','hls']
        self.assertEqual(validate(*(base+['--pressure-seconds','240'])).pressure_seconds,240)
        for extra in (['--pressure-seconds','301'],['--pressure-seconds','149'],['--pressure-seconds','240','--remote-kbps','2000']):
            with self.assertRaises(AssertionError):validate(*(base+extra))
        with self.assertRaises(AssertionError):validate('--run-stock232','--pressure-seconds','240')
        source=SOURCE.read_text()
        self.assertIn("row['rateSamples']+row.get('pressureStableSamples',[])",source)
        self.assertIn("seed=int(row['initialSettings']['effective']['videoTargetKbps'])",source)
        self.assertIn("tail[-1]['underruns']==tail[0]['underruns']",source)

    def test_amd_wsl_is_separate_from_native_and_old_nvidia_enrollment(self):
        base=['--run-wsl226','--amd-wsl176','--task','WEB-164','--hardware-encoder','vaapi','--expect-encode-only']
        self.assertTrue(validate(*base).amd_wsl176)
        for extra in (['--run-windows176'],['--task','WEB-162'],['--hardware-encoder','nvenc'],['--adaptive','--modes','hls','--inplace-test']):
            with self.subTest(extra=extra),self.assertRaises((AssertionError,SystemExit)):validate(*(base+extra))
        for args in (['--run-windows176','--amd-wsl176','--task','WEB-164','--hardware-encoder','amf'],['--run-wsl226','--task','WEB-164','--hardware-encoder','vaapi']):
            with self.assertRaises((AssertionError,SystemExit)):validate(*args)

    def test_native_diagnostic_stack_dump_is_opt_in_and_site_checkpoint_is_durable(self):
        self.assertEqual(validate('--run-stock232').controller_stack_seconds,0)
        self.assertEqual(validate('--run-stock232','--controller-stack-seconds','120').controller_stack_seconds,120)
        with self.assertRaises(AssertionError):validate('--run-stock232','--controller-stack-seconds','1')
        source=SOURCE.read_text()
        self.assertIn('if a.controller_stack_seconds:faulthandler.dump_traceback_later',source)
        checkpoint=source.index("report['runtimeOptInOriginal']=siteOriginal;progress(")
        self.assertLess(checkpoint,source.index("if siteOriginal=='false':"))

    def test_amd_wsl_native_rate_requires_new_exact_scope(self):
        base=['--run-wsl226','--amd-wsl176','--task','WEB-167','--hardware-encoder','vaapi','--expect-encode-only','--adaptive','--modes','hls','--inplace-test']
        self.assertTrue(validate(*base).inplace_test)
        for extra in (['--task','WEB-164'],['--hardware-encoder','nvenc'],['--modes','mpegts']):
            with self.assertRaises((AssertionError,SystemExit)):validate(*(base+extra))

if __name__=='__main__':unittest.main()
