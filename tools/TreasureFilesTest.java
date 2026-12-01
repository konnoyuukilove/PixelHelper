package com.yuuki.egskip;
import java.nio.file.*;
import java.nio.file.attribute.PosixFilePermissions;
import java.nio.charset.StandardCharsets;
public class TreasureFilesTest {
 static int run(Path dir)throws Exception{
  Process p=new ProcessBuilder("sh","-c",TreasureFiles.prepareScript(dir.toString())).redirectErrorStream(true).start();
  while(p.getInputStream().read()!=-1){}return p.waitFor();
 }
 public static void main(String[] args)throws Exception{
  Path parent=Files.createTempDirectory("treasure-permissions-");
  Path dir=parent.resolve("game's data/.egskip");Files.createDirectories(dir);
  Files.setPosixFilePermissions(dir,PosixFilePermissions.fromString("rwxr-xr-x"));
  Path board=dir.resolve("treasure-board.txt");
  if(run(dir)!=0||!Files.exists(board))throw new AssertionError("snapshot not created");
  if(!Files.getPosixFilePermissions(board).equals(PosixFilePermissions.fromString("rw-rw-rw-")))throw new AssertionError("game cannot write");
  byte[] data="existing complete board".getBytes(StandardCharsets.UTF_8);Files.write(board,data);
  Files.setPosixFilePermissions(board,PosixFilePermissions.fromString("rw-------"));
  if(run(dir)!=0||run(dir)!=0||!java.util.Arrays.equals(data,Files.readAllBytes(board)))throw new AssertionError("repair truncated board");
  Process enable=new ProcessBuilder("sh","-c",TreasureFiles.enableScript(dir.toString(),1000)).start();if(enable.waitFor()!=0)throw new AssertionError("enable failed");
  Path flag=dir.resolve("treasure-detect.enabled");if(!new String(Files.readAllBytes(flag),StandardCharsets.UTF_8).equals("1005"))throw new AssertionError("lease deadline");
  Process disable=new ProcessBuilder("sh","-c",TreasureFiles.disableScript(dir.toString())).start();if(disable.waitFor()!=0||Files.exists(flag)||!java.util.Arrays.equals(data,Files.readAllBytes(board)))throw new AssertionError("disable failed or touched game snapshot");
  Files.delete(board);Path target=parent.resolve("target");Files.write(target,data);Files.createSymbolicLink(board,target);
  if(run(dir)==0||!java.util.Arrays.equals(data,Files.readAllBytes(target)))throw new AssertionError("followed symlink");
  Files.delete(board);Files.delete(dir);Files.delete(dir.getParent());Files.delete(target);Files.delete(parent);
  System.out.println("PASS: board created writable in 755 directory; existing contents preserved; permissions repaired; repeated repair; quoted path; symlink rejected; enable lease and disable removal");
 }
}
