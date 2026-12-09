/* Web equivalents of Vibe Android streaming/track preferences. Android-only
 * codecs, subtitle decoders and server caption authority are not faked here. */
(function(root,factory){
  if(typeof module==='object'&&module.exports)module.exports=factory();
  else root.SageMiniStreaming=factory();
})(typeof globalThis!=='undefined'?globalThis:this,function(){
  'use strict';
  const DEFAULTS=Object.freeze({profileSchemaVersion:8,player:'mpegts',videoMode:'auto',encoder:'auto',videoKbps:8000,keyFrameSeconds:1,bFrames:0,resolution:'source',fps:'source',deinterlace:'auto',deinterlaceFilter:'auto',
    adaptiveQuality:false,adaptiveMinimumKbps:250,runtimeBitrateControl:false,audioCodec:'auto',audioKbps:192,audioChannels:'2',audioTrack:-1,audioLanguage:'',audioFallback:'default',audioOffsetMs:0,
    captionAuthority:'off',captions:'off',captionService:1,captionPage:888,captionPid:-1,captionCompositionPage:-1,captionLanguage:'',captionOffsetMs:0,subtitleMode:'off',subtitleTrack:-1,subtitleLanguage:'',subtitleOffsetMs:0,subtitleForcedOnly:false,allowFallback:true,hevcSupported:false,ac3Supported:false,nativeHlsSupported:false,browserCaptionRendering:true,companionDvd:false,companionDvdTransform:false});
  const choices={player:['auto','mpegts','hls','native','websocket'],videoMode:['auto','transcode','copy','mpeg2copy'],encoder:['auto','software','qsv','nvenc','vaapi','amf','videotoolbox'],
    resolution:['auto','source','480','720','1080','2160'],fps:['source','23.976','24','25','29.97','30','50','59.94','60'],deinterlace:['auto','on','off'],deinterlaceFilter:['auto','yadif','bwdif'],
    audioCodec:['auto','aac','ac3','copy'],audioChannels:['source','1','2','6'],audioFallback:['default','first','strict'],captionAuthority:['off','cc1','cc2','stv','dvb'],captions:['off','608','708','teletext','dvb'],subtitleMode:['off','auto','track']};
  const ranges={profileSchemaVersion:[1,8],videoKbps:[250,50000],keyFrameSeconds:[1,10],bFrames:[0,3],audioKbps:[64,640],audioTrack:[-1,127],audioOffsetMs:[-4000,4000],captionService:[1,63],captionPage:[100,899],captionPid:[-1,8191],captionCompositionPage:[-1,65535],captionOffsetMs:[-5000,5000],subtitleTrack:[-1,4095],subtitleOffsetMs:[-10000,10000]};
  function normalize(input){
    const o=Object.assign({},DEFAULTS,input||{});
    if(String(o.videoMode)==='mpeg2copy')o.videoMode='copy'; // migrate v3.2.18/early-3.2.19 profiles
    for(const k of Object.keys(choices)){o[k]=String(o[k]);if(!choices[k].includes(o[k]))throw new Error('Invalid streaming '+k);}
    for(const k of Object.keys(ranges)){const n=Number(o[k]),r=ranges[k];if(!Number.isInteger(n)||n<r[0]||n>r[1])throw new Error(k+' must be '+r[0]+'..'+r[1]);o[k]=n;}
    for(const k of ['subtitleForcedOnly','allowFallback','hevcSupported','ac3Supported','nativeHlsSupported','browserCaptionRendering','companionDvd','companionDvdTransform','runtimeBitrateControl']){
      if(o[k]!==true&&o[k]!==false&&o[k]!=='true'&&o[k]!=='false')throw new Error('Invalid streaming '+k);o[k]=o[k]===true||o[k]==='true';
    }
    o.audioLanguage=String(o.audioLanguage).trim();o.captionLanguage=String(o.captionLanguage).trim();o.subtitleLanguage=String(o.subtitleLanguage).trim();
    o.adaptiveQuality=o.adaptiveQuality===true||o.adaptiveQuality==='true';
    if(o.adaptiveQuality&&o.player!=='native'&&o.player!=='websocket')o.player='hls';
    o.adaptiveMinimumKbps=Number(o.adaptiveMinimumKbps);
    if(!Number.isInteger(o.adaptiveMinimumKbps)||o.adaptiveMinimumKbps<250||o.adaptiveMinimumKbps>o.videoKbps)throw new Error('Minimum bitrate must be 250 or more and not exceed Maximum bitrate.');
    if(o.audioLanguage.length>35||!/^$|^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$/.test(o.audioLanguage))throw new Error('Use an audio language such as en, eng, or en-US');if(o.captionLanguage.length>35||!/^$|^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$/.test(o.captionLanguage))throw new Error('Use a caption language such as en, eng, or en-US');if(o.subtitleLanguage.length>35||!/^$|^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$/.test(o.subtitleLanguage))throw new Error('Use a subtitle language such as en, eng, or en-US');o.profileSchemaVersion=8;
    if(o.captions==='608'&&o.captionService>4)throw new Error('CEA-608 channel must be 1..4');
    const clean={};for(const k of Object.keys(DEFAULTS))clean[k]=o[k];return clean;
  }
  function toParams(input,capabilities){
    const o=normalize(Object.assign({},input,capabilities||{})),p={};
    // Auto is a portable browser preference, not a new server capability.
    // Resolve on start/Apply to the existing numeric wire choices. Explicit
    // Copy must remain byte-for-byte video copy, without an implicit scaler.
    if(o.resolution==='auto')o.resolution=o.videoMode==='copy'?'source':
      ['480','720','1080','2160'].includes(String(capabilities&&capabilities.autoResolution))?String(capabilities.autoResolution):'720';
    for(const k of Object.keys(DEFAULTS))p['stream_'+k]=o[k];return p;
  }
  function automaticResolution(root){
    // Screen CSS pixels times DPR estimate the device's physical short edge.
    // This is orientation-neutral: opening Settings or rotating the phone
    // must not silently restart a stream. iOS HDMI mirror dimensions cannot
    // be independently discovered by an ordinary web page.
    const positive=n=>Number.isFinite(Number(n))&&Number(n)>0?Number(n):0;
    const screen=root&&root.screen||{},dpr=Math.max(1,Math.min(4,positive(root&&root.devicePixelRatio)||1));
    const w=positive(screen.width)||positive(root&&root.innerWidth)||1280;
    const h=positive(screen.height)||positive(root&&root.innerHeight)||720;
    const pixels=Math.min(w,h)*dpr;
    return String([2160,1080,720,480].find(height=>height<=pixels)||480);
  }
  function browserCapabilities(root){
    const M=root&&(root.MediaSource||root.ManagedMediaSource),check=s=>{try{return !!(M&&M.isTypeSupported(s));}catch(_){return false;}};
    let native=false;try{native=!!root.document.createElement('video').canPlayType('application/vnd.apple.mpegurl');}catch(_){}
    return {hevcSupported:check('video/mp4; codecs="hvc1.1.6.L93.B0"'),ac3Supported:check('audio/mp4; codecs="ac-3"'),nativeHlsSupported:native,autoResolution:automaticResolution(root)};
  }
  function mpegtsConfig(bufferSeconds){
    const target=Math.max(30,Math.min(600,Number(bufferSeconds)||180));
    return {
      // isLive disables upstream lazy loading; DVR needs a growing, byte-resumable
      // non-live source even while the SageTV recording itself is still active.
        // Keep expensive transmuxing off-thread. Pinned1.8's worker-owned
        // MSE destroy detaches the element before queued worker flush can
        // finish; its public API has no completion acknowledgement. Actual
        // replacement seeks throw SourceBuffer attachment-closing errors.
        // Main-thread MSE gives synchronous source custody without delays,
        // private vendor hooks, suppressed errors or a server workaround.
        isLive:false,enableWorker:true,enableWorkerForMSE:false,
      enableStashBuffer:false,stashInitialSize:32*1024,
      lazyLoad:true,lazyLoadMaxDuration:target,lazyLoadRecoverDuration:Math.max(6,target-15,Math.floor(target*0.8)),
      autoCleanupSourceBuffer:true,autoCleanupMaxBackwardDuration:60,autoCleanupMinBackwardDuration:30,
      liveBufferLatencyChasing:false,liveSync:false,seekType:'param',seekParamStart:'bstart',seekParamEnd:'bend',
      accurateSeek:false,fixAudioTimestampGap:true,statisticsInfoReportInterval:1000
    };
  }
  // Public mpegts.js custom-loader API. Unlike its live-only WS loader this
  // preserves absolute byte ranges across DVR lazy-load abort/resume.
  function webSocketLoader(library,Socket,options={}){
    if(!library.BaseLoader||!Socket)throw new Error('WebSocket byte-resume loader unavailable');
    // One factory belongs to one producer. After a cold connection fails,
    // later lazy refills stay HTTP; no repeated handshake or decoder reset.
    let preferHttp=false;
    return class extends library.BaseLoader {
      constructor(){super('vibe-websocket-loader');this._needStash=false;this.serial=0;this.ws=null;this.http=null;this.timer=null;}
      static isSupported(){return true;}
      open(source,range){
        this.abort();const serial=this.serial,from=range&&range.from!=null?Number(range.from):0;
        if(!Number.isSafeInteger(from)||from<0)throw new Error('Invalid WebSocket byte range');
        const url=new URL(source.url);
        if(!/^https?:$/.test(url.protocol)||url.username||url.password||!/\/socket\/[a-f0-9]{32}\/stream\.ts$/.test(url.pathname))throw new Error('Invalid owned WebSocket media URL');
        let received=0,ws=null,attempts=0;const alive=()=>this.serial===serial;
        const fail=phase=>{if(!alive())return;this.abort();this._status=3;if(this._onError)this._onError('Exception',{code:-1,msg:'Owned continuous delivery failed',vibeSocketPhase:phase,receivedBytes:received});};
        const Fetch=options.fetch,Abort=options.AbortController;
        const canHttp=options.allowHttpFallback===true&&typeof Fetch==='function'&&typeof Abort==='function';
        const http=async reason=>{
          clearTimeout(this.timer);this.timer=null;this.ws=null;if(ws)try{ws.close();}catch(_){}
          const controller=this.http=new Abort();this._status=2;
          const first=!preferHttp;preferHttp=true;
          if(first&&options.onHttpFallback)options.onHttpFallback(reason,from);
          const target=new URL(url.href);target.pathname=target.pathname.replace('/socket/','/continuous/');target.searchParams.set('bstart',String(from));
          this.timer=setTimeout(()=>fail('http-timeout'),8000);
          try{
            const response=await Fetch(target.href,{credentials:'same-origin',cache:'no-store',signal:controller.signal});
            if(!alive())return;
            clearTimeout(this.timer);this.timer=null;
            if(response.status!==200||response.headers.get('X-SageTV-Byte-Start')!==String(from)||
                !response.body||typeof response.body.getReader!=='function')throw Error('Invalid owned HTTP byte resume');
            const reader=response.body.getReader();
            try{while(alive()){
              const part=await reader.read();if(!alive())return;if(part.done)break;
              const view=part.value;if(!(view instanceof Uint8Array)||!view.byteLength||view.byteLength>1048576)throw Error('Invalid HTTP media chunk');
              const data=view.buffer.slice(view.byteOffset,view.byteOffset+view.byteLength),start=from+received;received+=data.byteLength;
              if(this._onDataArrival)this._onDataArrival(data,start,received);
            }}finally{reader.releaseLock();}
            if(alive()){this.http=null;this._status=4;if(this._onComplete)this._onComplete(from,from+received-1);}
          }catch(_){if(alive())fail('http-error');}
        };
        const connectFailed=(phase,candidate)=>{
          if(!alive()||this.ws!==candidate)return;
          // A fresh TCP connect can stall before the server receives a WS
          // handshake. One zero-byte retry has no media/control side effects.
          // Never retry an opened/delivering socket or an ordered media command.
          if(phase==='connect-timeout'&&options.retryColdConnect===true&&attempts===1&&received===0){
            clearTimeout(this.timer);this.timer=null;this.ws=null;
            try{candidate.close();}catch(_){}
            connect();return;
          }
          if(canHttp&&received===0){http(phase);return;}fail(phase);
        };
        if(preferHttp&&canHttp){http('http-resume');return;}
        const socketUrl=new URL(url.href);socketUrl.protocol=url.protocol==='https:'?'wss:':'ws:';
        const timeout=options.connectionTimeoutMs===2000?2000:8000;
        const connect=()=>{
        const candidate=ws=this.ws=new Socket(socketUrl.href,'vibe-ts-v1');attempts++;
        const active=()=>alive()&&this.ws===candidate;
        candidate.binaryType='arraybuffer';this._status=1;
        this.timer=setTimeout(()=>connectFailed('connect-timeout',candidate),attempts===2?Math.max(timeout,4000):timeout);
        candidate.onopen=()=>{if(!active())return;clearTimeout(this.timer);this.timer=null;if(candidate.protocol!=='vibe-ts-v1'){fail('protocol-error');return;}this._status=2;candidate.send('START '+from);};
        candidate.onmessage=event=>{
          if(!active())return;const data=event.data;
          if(!(data instanceof ArrayBuffer)||data.byteLength<1||data.byteLength>32768){fail('protocol-error');return;}
          const start=from+received;received+=data.byteLength;
          try{if(this._onDataArrival)this._onDataArrival(data,start,received);if(active()&&candidate.readyState===1)candidate.send('ACK '+(from+received));}catch(_){fail('consumer-error');}
        };
        candidate.onerror=()=>{if(!active())return;if(this._status===1)connectFailed('connect-error',candidate);else fail('delivery-error');};
        candidate.onclose=event=>{if(!active())return;clearTimeout(this.timer);this.timer=null;this.ws=null;this._status=4;
          if(event.code===1000){if(this._onComplete)this._onComplete(from,from+received-1);}
          else {this._status=3;if(this._onError)this._onError('Exception',{code:event.code,msg:'Owned WebSocket closed before EOF'});}};
        };
        connect();
      }
      abort(){this.serial++;clearTimeout(this.timer);this.timer=null;const ws=this.ws,http=this.http;this.ws=null;this.http=null;this._status=4;if(ws)try{ws.close();}catch(_){}if(http)http.abort();}
      destroy(){this.abort();super.destroy();}
    };
  }
  return {DEFAULTS,normalize,toParams,browserCapabilities,automaticResolution,mpegtsConfig,webSocketLoader};
});
