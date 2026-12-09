package org.opensagetv.webplayer;

/** Passive diagnostic contract, not media timing or encoder certification. */
public final class StartupPhasesSmoke {
 public static void main(String[] args){
  HlsSessionManager.Session s=new HlsSessionManager.Session("phase-test",1,0,0,0,90000,false,new java.io.File("build/phase-test-no-files"));
  String cold=HlsSessionManager.json(s);
  if(!cold.contains("\"launchToFirstSegmentMs\":null"))throw new AssertionError("unknown phase invented");
  s.inputPlanMs=7;s.sourceProbeMs=19;s.encoderProbeMs=3100;s.processStartMs=13;s.preparationMs=3200;
  s.launchedAt=s.createdAt+3200;s.firstSegmentAt=s.launchedAt+1700;
  String json=HlsSessionManager.json(s);
  for(String field:new String[]{"\"inputPlanMs\":7","\"sourceProbeMs\":19","\"encoderProbeMs\":3100","\"processStartMs\":13","\"preparationMs\":3200","\"launchToFirstSegmentMs\":1700","\"firstSegmentMs\":4900"})
   if(!json.contains(field))throw new AssertionError("missing diagnostic "+field);
  System.out.println("PASS startup phase separation: unknown, source/input/hardware/spawn/preparation and launch-to-publication; legacy total retained");
 }
}
