package com.yuuki.egskip;
/** Create the game's writable snapshot before its read-only exporter runs. */
final class TreasureFiles {
 private static String q(String value){return "'"+value.replace("'","'\\''")+"'";}
 static String enableScript(String directory,long now){
  String flag=q(directory+"/treasure-detect.enabled");
  return "[ ! -L "+flag+" ] || { echo '检测控制路径异常'; exit 35; }\n"
   +"printf '%s' "+q(String.valueOf(now+5))+" > "+flag+" && chmod 644 "+flag+" || { echo '开启检测失败'; exit 36; }\n";
 }
 static String disableScript(String directory){
  return "rm -f "+q(directory+"/treasure-detect.enabled")+" || exit 37\n";
 }
 static String prepareScript(String directory){
  String file=q(directory+"/treasure-board.txt");
  return "mkdir -p "+q(directory)+" || { echo '无法创建探宝数据目录'; exit 31; }\n"
   +"[ ! -L "+file+" ] || { echo '探宝数据路径异常'; exit 32; }\n"
   +"touch "+file+" || { echo '无法创建棋盘文件'; exit 33; }\n"
   +"chmod 666 "+file+" || { echo '无法开放棋盘写入权限'; exit 34; }\n";
 }
}
