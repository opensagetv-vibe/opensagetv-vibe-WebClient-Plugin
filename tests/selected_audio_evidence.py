"""Bounded two-tone fixture evidence; standard library, no audio-label inference."""
from array import array
import math,sys

def selected_tone(raw, expected, sample_rate=48000):
    if expected not in (440,1000) or len(raw)%4:
        raise ValueError('Known canonical tone and f32 PCM required')
    samples=array('f');samples.frombytes(raw)
    if sys.byteorder!='little':samples.byteswap()
    if not sample_rate<=len(samples)<=7*sample_rate:
        raise ValueError('One-to-seven second audio observation required')
    count=len(samples);mean=sum(samples)/count
    centered=[v-mean for v in samples]
    energy=sum(v*v for v in centered)/count
    power={}
    for frequency in (440,1000):
        step=2*math.pi*frequency/sample_rate
        real=sum(v*math.cos(step*i) for i,v in enumerate(centered))
        imag=sum(v*math.sin(step*i) for i,v in enumerate(centered))
        power[frequency]=2*(real*real+imag*imag)/(count*count)
    other=440 if expected==1000 else 1000
    ratio=power[expected]/max(power[other],1e-30)
    fraction=power[expected]/max(energy,1e-30)
    return dict(expectedHz=expected,expectedOverOther=ratio,expectedEnergyFraction=fraction,
                rms=math.sqrt(energy),samples=count,
                passed=energy>=1e-8 and ratio>=10 and fraction>=.5)
