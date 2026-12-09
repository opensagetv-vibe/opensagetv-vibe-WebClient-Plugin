import java.io.*;
import java.nio.file.*;
import java.util.zip.*;
/** JRE-only extractor for this task's validated temporary WAR classes. */
public final class UnpackStartupProbe {
 public static void main(String[] args)throws Exception{
  Path input=Paths.get(args[0]).toRealPath(),output=Paths.get(args[1]).toAbsolutePath().normalize();
  if(!input.getParent().toString().matches("/tmp/vibe-web145-probe\\.[a-zA-Z0-9]{6}")||!output.getParent().equals(input.getParent()))throw new IOException("Owned temporary tree required");
  try(ZipInputStream zip=new ZipInputStream(Files.newInputStream(input))){
   for(ZipEntry e;(e=zip.getNextEntry())!=null;){
    if(e.isDirectory()||!e.getName().startsWith("WEB-INF/classes/")||!e.getName().endsWith(".class"))continue;
    Path target=output.resolve(e.getName()).normalize();if(!target.startsWith(output))throw new IOException("Invalid archive path");
    Files.createDirectories(target.getParent());Files.copy(zip,target);
   }
  }
 }
}
