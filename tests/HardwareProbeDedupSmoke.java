package org.opensagetv.webplayer;

import java.lang.reflect.*;
import java.nio.file.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

/** Real process orchestration with a fake encoder; not physical GPU proof. */
public final class HardwareProbeDedupSmoke {
    static void check(boolean value,String message){if(!value)throw new AssertionError(message);}
    static boolean flag(Object path,String name)throws Exception{Field f=path.getClass().getDeclaredField(name);f.setAccessible(true);return f.getBoolean(path);}
    public static void main(String[] args)throws Exception{
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Windows 11","h264_nvenc")==30,"cold Windows CUDA must have a bounded30s budget");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Linux","h264_nvenc")==12,"Linux probe budget changed");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Darwin","h264_nvenc")==12,"Darwin is not Windows");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Windows 11","h264_qsv")==12,"unrelated backend budget changed");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Linux","h264_nvenc","6.18.58.1-microsoft-standard-WSL2")==30,"cold WSL2 CUDA must have a bounded30s budget");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Linux","h264_nvenc","7.0.0-unraid")==12,"native Unraid must retain12s");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Linux","h264_nvenc","6.18.58.1-microsoft-standard")==12,"unknown Microsoft Linux kernel is not WSL2 proof");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Linux","h264_qsv","6.18.58.1-microsoft-standard-WSL2")==12,"WSL QSV must retain12s");
        check(TranscoderManager.hardwarePipelineTimeoutSeconds("Linux","h264_vaapi","6.18.58.1-microsoft-standard-WSL2")==12,"WSL VAAPI must retain12s");
        Path dir=Files.createTempDirectory("web142-probe-"),exe=dir.resolve("probe.sh"),log=dir.resolve("calls"),fail=dir.resolve("fail"),encodeFail=dir.resolve("encode-fail");
        String old=System.getProperty("sagetv.webplayer.vaapiDevice");
        try{
            String script="#!/bin/sh\nprintf '%s\\n' \"$*\" >> '"+log+"'\n"+
                "case \" $* \" in *' -f lavfi '*' -f mpegts '*) for last; do :; done; printf x > \"$last\"; exit 0;; esac\n"+
                "case \" $* \" in *' -f lavfi '*) test ! -f '"+encodeFail+"'; exit $?;; esac\n"+
                "case \" $* \" in *' -vf hwdownload,format=nv12 '*) test ! -f '"+fail+"' || ! grep -Eq 'all|software-fallback' '"+fail+"'; exit $?;; esac\n"+
                "case \" $* \" in *' -vf '*) test ! -f '"+fail+"'; exit $?;; esac\n"+
                "test ! -f '"+fail+"' || ! grep -q all '"+fail+"'\n";
            Files.write(exe,script.getBytes(StandardCharsets.UTF_8));check(exe.toFile().setExecutable(true),"executable fixture");
            System.setProperty("sagetv.webplayer.vaapiDevice",exe.toString());
            Method probe=TranscoderManager.class.getDeclaredMethod("probeHardwarePath",java.io.File.class,String.class,String.class,String.class);probe.setAccessible(true);
            for(String encoder:Arrays.asList("h264_qsv","h264_nvenc","h264_vaapi")){
                Files.deleteIfExists(log);
                Object path=probe.invoke(null,exe.toFile(),encoder,"vpp_qsv scale_cuda yadif_cuda scale_vaapi deinterlace_vaapi","qsv cuda vaapi");
                List<String> calls=Files.readAllLines(log);
                check(flag(path,"decode")&&flag(path,"filters"),"successful full pipeline "+encoder);
                check(calls.size()==2&&calls.get(1).contains(" -vf "),"duplicate decode/source process "+calls);
                if("h264_nvenc".equals(encoder))check(calls.get(1).contains("yadif_cuda=mode=send_frame:parity=auto:deint=all,scale_cuda="),"GPU deinterlace capability must be exercised, not inferred from scale alone");
                Files.write(fail,new byte[]{1});Files.delete(log);
                path=probe.invoke(null,exe.toFile(),encoder,"vpp_qsv scale_cuda yadif_cuda scale_vaapi deinterlace_vaapi","qsv cuda vaapi");
                calls=Files.readAllLines(log);
                check(flag(path,"decode")&&!flag(path,"filters"),"VPP failure lost decode fallback "+encoder);
                check(calls.size()==4&&("h264_vaapi".equals(encoder)?calls.get(3).contains(" -hwaccel_output_format vaapi ")&&calls.get(3).contains(" -vf hwdownload,format=nv12 "):!calls.get(3).contains(" -vf ")),"independent real hardware-frame decoder not tested after VPP failure "+calls);
                Files.write(fail,"all".getBytes(StandardCharsets.UTF_8));Files.delete(log);
                path=probe.invoke(null,exe.toFile(),encoder,"vpp_qsv scale_cuda yadif_cuda scale_vaapi deinterlace_vaapi","qsv cuda vaapi");
                check(!flag(path,"decode")&&!flag(path,"filters"),"both hardware paths failed but hardware claimed "+encoder);
                if("h264_vaapi".equals(encoder)){
                    // Reproduce the observed driver behavior: an exit-only decode returns0
                    // after Software fallback, but a required hardware-frame download fails.
                    Files.write(fail,"software-fallback".getBytes(StandardCharsets.UTF_8));Files.delete(log);
                    path=probe.invoke(null,exe.toFile(),encoder,"scale_vaapi deinterlace_vaapi","vaapi");
                    calls=Files.readAllLines(log);
                    check(!flag(path,"decode")&&!flag(path,"filters"),"exit0 Software fallback falsely qualified VAAPI decoding");
                    check(calls.size()==4&&calls.get(3).contains(" -hwaccel_output_format vaapi ")&&calls.get(3).contains(" -vf hwdownload,format=nv12 "),"VAAPI fallback must require hardware frames "+calls);
                }
                Files.delete(fail);Files.delete(log);
                path=probe.invoke(null,exe.toFile(),encoder,"","qsv cuda vaapi");
                check(flag(path,"decode")&&!flag(path,"filters")&&Files.readAllLines(log).size()==2,"missing filters fallback "+encoder);
            }
            Files.delete(log);Object path=probe.invoke(null,exe.toFile(),"h264_qsv","vpp_qsv","");
            check(!flag(path,"decode")&&!flag(path,"filters")&&!Files.exists(log),"missing accelerator must not probe/claim hardware");
            Method qualify=TranscoderManager.class.getDeclaredMethod("qualifyEncoder",java.io.File.class,String.class,String.class,String.class,boolean.class);qualify.setAccessible(true);
            Files.write(encodeFail,new byte[]{1});
            TranscoderManager.Probe qualified=(TranscoderManager.Probe)qualify.invoke(null,exe.toFile(),"h264_qsv","vpp_qsv","qsv",true);
            check(qualified.hardware&&qualified.hardwareDecode&&qualified.hardwareFilters,"full pipeline lost encoder proof");
            check(Files.readAllLines(log).size()==2,"successful QSV pipeline redundantly initialized encoder");
            Files.write(fail,new byte[]{1});Files.delete(log);
            check(qualify.invoke(null,exe.toFile(),"h264_qsv","vpp_qsv","qsv",true)==null,"failed pipeline accepted failed independent encoder");
            Files.delete(encodeFail);Files.delete(log);
            qualified=(TranscoderManager.Probe)qualify.invoke(null,exe.toFile(),"h264_qsv","vpp_qsv","qsv",true);
            check(qualified.hardware&&qualified.hardwareDecode&&!qualified.hardwareFilters,"independent encode/software-filter fallback lost");
            check(Files.readAllLines(log).size()==5,"failed VPP must retain independent encoder/decode qualification");
            Method encodeOnly=TranscoderManager.class.getDeclaredMethod("qualifyEncoder",java.io.File.class,String.class,String.class,String.class,boolean.class,boolean.class);encodeOnly.setAccessible(true);
            for(String encoder:Arrays.asList("h264_qsv","h264_nvenc","h264_vaapi","h264_amf","h264_videotoolbox")){
                Files.deleteIfExists(log);Files.deleteIfExists(fail);
                TranscoderManager.Probe off=(TranscoderManager.Probe)encodeOnly.invoke(null,exe.toFile(),encoder,"vpp_qsv scale_cuda yadif_cuda scale_vaapi deinterlace_vaapi","qsv cuda vaapi",true,false);
                List<String> calls=Files.readAllLines(log);
                check(off.hardware&&!off.hardwareDecode&&!off.hardwareFilters,"decode Off lost hardware encoding "+encoder);
                check(off.detail.contains("Owned Stream GPU Decode is disabled")&&!off.detail.contains("could not initialize"),"explicit Off reported as a hardware failure");
                check(calls.size()==1&&calls.get(0).contains(" -f lavfi ")&&!calls.get(0).contains("-hwaccel"),"decode Off launched an unwanted decoder/VPP probe "+calls);
            }
            Method key=TranscoderManager.class.getDeclaredMethod("encoderKey",java.io.File.class,String.class,boolean.class);key.setAccessible(true);
            check(!key.invoke(null,exe.toFile(),"h264_vaapi",false).equals(key.invoke(null,exe.toFile(),"h264_vaapi",true)),"On inherited an encode-only cached probe");
            Files.write(encodeFail,new byte[]{1});Files.deleteIfExists(log);
            check(encodeOnly.invoke(null,exe.toFile(),"h264_qsv","vpp_qsv","qsv",true,false)==null,"decode Off accepted an unavailable encoder");
            System.out.println("PASS hardware probe dedup and decode-Off no-probe/cache/encoder-refusal contracts");
        }finally{
            if(old==null)System.clearProperty("sagetv.webplayer.vaapiDevice");else System.setProperty("sagetv.webplayer.vaapiDevice",old);
            for(Path p:Arrays.asList(log,fail,encodeFail,exe))Files.deleteIfExists(p);Files.deleteIfExists(dir);
        }
    }
}
