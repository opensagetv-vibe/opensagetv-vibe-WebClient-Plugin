package org.opensagetv.webplayer;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

/** Stock OPENURL paths can contain raw spaces/backslashes or percent escapes. */
public final class MediaUrlPathSmoke {
    private static int passed;
    public static void main(String[] args) throws Exception {
        same("V:/tv/NBCNewsDaily-28048-0.ts",
            "stv://192.168.10.185/V:\\tv\\NBCNewsDaily-28048-0.ts");
        same("V:/tv/NBCNewsDaily-28048-0.ts",
            "stv://192.168.10.185/V:/tv/NBCNewsDaily-28048-0.ts");
        same("V:/tv/Show+Name.ts", "stv://server/V:%5Ctv%5CShow%2BName.ts");
        same("/media/Folder+One/VIDEO_TS", "stv://server/media/Folder%2BOne/VIDEO_TS");
        same("/media/a+b.ts", "stv://server/media/a+b.ts");
        same("/media/My Movie.ts", "stv://server/media/My%20Movie.ts");
        // Community368: exact OPENURL from the reporter's error screenshot.
        same("/var/media/tv/The Aftermath - 89961484-1.ts",
            "stv://127.0.0.1//var/media/tv/The Aftermath - 89961484-1.ts");
        same("/var/media/tv/The Aftermath - 89961484-1.ts",
            "stv://127.0.0.1//var/media/tv/The%20Aftermath%20-%2089961484-1.ts");
        same("V:/tv/The Aftermath - 89961484-1.ts",
            "stv://server/V:\\tv\\The Aftermath - 89961484-1.ts");
        same("V:/tv/The Aftermath - 89961484-1.ts",
            "stv://server/V:/tv/The%20Aftermath%20-%2089961484-1.ts");
        same("/media/TV Shows/A+B C.ts", "stv://server/media/TV Shows/A+B%20C.ts");
        same("/media/TV Shows/A+B C.ts", "stv://server/media/TV%20Shows/A%2BB C.ts");
        same("/media/100% ready.ts", "stv://server/media/100%25 ready.ts");
        same("/media/literal%20 name.ts", "stv://server/media/literal%2520 name.ts");
        same("/media/My \u00dcnicode.ts", "stv://server/media/My %C3%9Cnicode.ts");
        boolean rejected=false;
        try { MediaUrlPath.decode("stv://server/media/bad%QQ.ts"); }
        catch(Exception expected) { rejected=true; }
        if(!rejected)throw new AssertionError("Malformed percent escape must still fail");
        passed++;
        testPhysicalFile();
        System.out.println("MediaUrlPathSmoke PASS "+passed+" checks");
    }
    private static void same(String expected,String url) throws Exception {
        File file=MediaUrlPath.decode(url);
        String path=file.getPath().replace('\\','/');
        if(!expected.equals(path))throw new AssertionError("Expected "+expected+", got "+path);
        passed++;
    }
    private static void testPhysicalFile() throws Exception {
        Path dir=Files.createTempDirectory("web173-");
        Path file=dir.resolve("The Aftermath + 100%20 - 89961484-1.ts");
        byte[] expected="exact source bytes".getBytes(StandardCharsets.UTF_8);
        try {
            Files.write(file,expected);
            String raw=file.toString().replace('\\','/').replace("%","%25");
            if(!raw.startsWith("/"))raw="/"+raw;
            for(String path:new String[]{raw,raw.replace(" ","%20").replace("+","%2B")}) {
                File decoded=MediaUrlPath.decode("stv://127.0.0.1/"+path);
                if(!Files.isSameFile(file,decoded.toPath())||!Arrays.equals(expected,Files.readAllBytes(decoded.toPath())))
                    throw new AssertionError("Raw/encoded OPENURL must read the exact physical file");
                passed++;
            }
        } finally {
            Files.deleteIfExists(file);
            Files.deleteIfExists(dir);
        }
    }
}
