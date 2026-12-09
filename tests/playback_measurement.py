"""Passive benchmark interpretation; never a playback/clock controller."""
import math


def confirmed_encoder_target(settings,control=None):
    """Confirmed native target, never a pending request or static-only RC oracle."""
    if isinstance(control,dict) and control.get('available') is True and control.get('sameProcess') is True:
        value=control.get('appliedKbps')
        if type(value) is int and value>0:return value
    value=settings.get('effective',{}).get('videoTargetKbps') if isinstance(settings,dict) else None
    if type(value) is not int or value<=0:raise ValueError('Confirmed or startup encoder target required')
    return value


def current_socket_received(sockets,producer):
    """Only bytes/frames from the currently presented producer count.

    Native startup can retire an empty bootstrap source. Conversely, bytes
    belonging only to an old source must never qualify its replacement.
    """
    if not isinstance(sockets,list) or not isinstance(producer,str) or not producer:return False
    return any(isinstance(s,dict) and s.get('producer')==producer
               and type(s.get('bytes')) is int and s['bytes']>0
               and type(s.get('frames')) is int and s['frames']>0 for s in sockets)


def event_to_picture(measurement):
    """Same-browser passive phase only; never subtract server/host clocks.

    Missing, ambiguous or future phases remain unknown. The caller must supply
    phases captured for the actual new producer, not a previous held picture.
    This is not equivalent to Android OPENURL/FLUSH or physical HDMI timing.
    """
    picture=measurement.get('firstPictureWallMs')
    phases=measurement.get('picturePhases')
    if not isinstance(picture,(int,float)) or isinstance(picture,bool) or not math.isfinite(picture):return None
    if not isinstance(phases,list):return None
    starts=[phase for phase in phases if isinstance(phase,dict) and phase.get('phase')=='playbackStart']
    if len(starts)!=1:return None
    start=starts[0].get('ms')
    if not starts[0].get('producer') or not isinstance(start,(int,float)) or isinstance(start,bool) or not math.isfinite(start) or start<0 or start>picture:return None
    return round(picture-start,3)

def target_buffered(snapshot,target_ms):
    """True/False only for known, non-truncated ranges; otherwise unknown."""
    region=snapshot.get('element',{}).get('buffered',{})
    if not isinstance(region,dict) or region.get('available') is not True:return None
    anchor=snapshot.get('startSeconds')
    if not isinstance(anchor,(int,float)) or not math.isfinite(anchor):return None
    if not isinstance(target_ms,(int,float)) or not math.isfinite(target_ms):return None
    local=target_ms/1000-anchor
    for pair in region.get('ranges',[]):
        if not isinstance(pair,list) or len(pair)!=2:return None
        start,end=pair
        if any(not isinstance(v,(int,float)) or not math.isfinite(v) for v in pair) or start<0 or end<start:return None
        if start<=local<=end:return True
    return None if region.get('truncated') else False
def retained_rate_ceiling(row):
    """Use the witnessed test policy, without eagerly reading another mode."""
    if 'pressureStableRateKbps' in row:value=row['pressureStableRateKbps']
    elif row.get('inPlace',{}).get('changes'):value=row['inPlace']['changes'][-1]['targetKbps']
    else:value=row['switchingRates'][-1]
    if type(value) is not int or not 250<=value<=50000:raise ValueError('Missing confirmed rate ceiling')
    return value
