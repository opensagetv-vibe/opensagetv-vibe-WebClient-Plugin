package org.opensagetv.webplayer;

/** One connection's successful hardware selection, not an encoder/process lease.
 * Actual stream initialization/fallback still runs for every producer. */
final class EncoderProbeLease {
 private String key="";private long revision=-1;private boolean closed;
 private TranscoderManager.Probe probe;
 synchronized TranscoderManager.Probe get(String candidate,long generation){
  return !closed&&generation==revision&&key.equals(candidate)?probe:null;
 }
 synchronized void remember(String candidate,long generation,TranscoderManager.Probe value){
  if(!closed&&value.available&&value.hardware){key=candidate;revision=generation;probe=value;}
 }
 synchronized void invalidate(){key="";probe=null;revision=-1;}
 synchronized void close(){closed=true;invalidate();}
}
