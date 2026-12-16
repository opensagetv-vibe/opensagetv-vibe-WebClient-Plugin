package org.opensagetv.webplayer;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

/** Verifies production discovery uses the FFmpeg plugin bridge, not stock ffmpeg. */
public final class TranscoderPluginResolutionSmoke {
    public static void main(String[] args) throws Exception {
        String oldUserDir = System.getProperty("user.dir");
        String oldTranscoder = System.getProperty("sagetv.webplayer.transcoder");
        String oldFfmpeg = System.getProperty("sagetv.webplayer.ffmpeg");
        Path root = Files.createTempDirectory("vibe-web-transcoder-");
        try {
            Path launcher = root.resolve("SageTVTranscoder");
            Files.write(launcher, "#!/bin/sh\nprintf 'ffmpeg version plugin-test\\n'\n".getBytes(StandardCharsets.UTF_8));
            launcher.toFile().setExecutable(true, false);
            System.clearProperty("sagetv.webplayer.transcoder");
            System.clearProperty("sagetv.webplayer.ffmpeg");
            System.setProperty("user.dir", root.toString());
            same(launcher.toFile(), TranscoderManager.findExecutable(), "server-root plugin bridge");

            // Reproduce Community #368: an installed launcher can delegate to
            // SageTV's old FFmpeg after MIM goes missing. The Web Client must
            // not mistake its executable bit for a usable HLS runtime.
            Files.write(launcher, "#!/bin/sh\necho \"Unrecognized option 'hide_banner'\" >&2\nexit 1\n".getBytes(StandardCharsets.UTF_8));
            same(null, TranscoderManager.findExecutable(), "stock fallback rejected");
            if (TranscoderManager.probe().available) throw new AssertionError("stock fallback reported as a usable Web transcoder");
            Path runtime = root.resolve("plugins/SageTVFFmpegPlugin/runtime");
            Files.createDirectories(runtime);
            Path modern = runtime.resolve("ffmpeg.real");
            Files.write(modern, "#!/bin/sh\nprintf 'ffmpeg version plugin-real\\n'\n".getBytes(StandardCharsets.UTF_8));
            modern.toFile().setExecutable(true, false);
            same(modern.toFile(), TranscoderManager.findExecutable(), "modern plugin runtime fallback");

            Path explicit = root.resolve("explicit-transcoder");
            Files.write(explicit, "#!/bin/sh\nprintf 'ffmpeg version explicit-test\\n'\n".getBytes(StandardCharsets.UTF_8));
            explicit.toFile().setExecutable(true, false);
            System.setProperty("sagetv.webplayer.transcoder", explicit.toString());
            same(explicit.toFile(), TranscoderManager.findExecutable(), "explicit plugin transcoder override");

            System.clearProperty("sagetv.webplayer.transcoder");
            System.setProperty("sagetv.webplayer.ffmpeg", explicit.toString());
            same(explicit.toFile(), TranscoderManager.findExecutable(), "legacy isolated-test override");
            System.out.println("PASS: FFmpeg plugin transcoder resolution");
        } finally {
            restore("user.dir", oldUserDir);
            restore("sagetv.webplayer.transcoder", oldTranscoder);
            restore("sagetv.webplayer.ffmpeg", oldFfmpeg);
            delete(root.toFile());
        }
    }

    private static void same(File expected, File actual, String label) throws Exception {
        if (expected == null ? actual != null : actual == null || !expected.getCanonicalFile().equals(actual.getCanonicalFile())) {
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        }
    }

    private static void restore(String name, String value) {
        if (value == null) System.clearProperty(name); else System.setProperty(name, value);
    }

    private static void delete(File file) {
        if (file == null || !file.exists()) return;
        if (file.isDirectory()) {
            File[] children = file.listFiles();
            if (children != null) for (File child : children) delete(child);
        }
        file.delete();
    }
}
