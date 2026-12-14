"""Read-only exact-source Windows encoder evidence for explicit WEB-160 tests."""
import base64,hashlib,json,re,tomllib
from pathlib import Path,PureWindowsPath

def progress_directory(command,token):
    if not re.fullmatch('[0-9a-f]{32}',token):raise ValueError('Invalid owned producer')
    match=re.search(r'(?:^|\s)-progress\s+(?:"([^"]+)"|(\S+))',command)
    if not match:raise ValueError('Owned progress argument unavailable')
    path=PureWindowsPath(match[1] or match[2])
    if not path.is_absolute() or path.name!='progress.log' or path.parent.name!=token or '..' in path.parts:
        raise ValueError('Encoder progress does not belong to exact producer')
    return str(path.parent)

class WindowsEncoderEvidence:
    def __init__(self,root,token,server='windows_rtx'):
        import paramiko
        if not re.fullmatch('[0-9a-f]{32}',token):raise ValueError('Invalid producer')
        if server not in ('windows_rtx','windows_fixed','windows_amd','windows_nv172'):raise ValueError('Uncommissioned native Windows server')
        if server=='windows_fixed':
            android=root.parent/'opensagetv-vibe-android-client'
            if not android.is_dir():android=root.parent/'android-client'
            path=android/'../../workspace/opensagetv-vibe-android-client/persistent/config/firetv.toml'
            if path.is_symlink():raise ValueError('Refuse credential symlink')
            cfg=tomllib.loads(path.read_text(encoding='utf-8'))['servers']['windows_fixed']
            if cfg['address']!='192.168.10.185' or cfg.get('stock') is not True or cfg.get('server_platform','native-windows')!='native-windows':
                raise ValueError('Exact stock native185 enrollment required')
            # This optional185 lane uses already enrolled known-host trust.
            # It never weakens226's independent pinned-fingerprint contract.
            client=paramiko.SSHClient();client.load_system_host_keys()
            trust=root/'../../workspace/opensagetv-vibe-WebClient-Plugin/persistent/config/ssh_known_hosts.local'
            if trust.is_symlink():raise ValueError('Refuse SSH trust symlink')
            if trust.is_file():client.load_host_keys(str(trust))
            client.set_missing_host_key_policy(paramiko.RejectPolicy())
            try:
                client.connect(cfg['address'],port=int(cfg.get('windows_ssh_port',22)),username=cfg['windows_ssh_username'],password=cfg['windows_ssh_password'],look_for_keys=False,allow_agent=False,timeout=12)
            except BaseException:
                client.close();raise
            self.token=token;self.client=client;self.connection=client.get_transport()
            return
        candidates=[root.parent/'sagetvopen-sagetv-server-java11-gpu',Path('/workspace/container')]
        owner=next((p for p in candidates if p.is_dir()),None)
        if owner is None:raise ValueError('Missing enrolled Windows configuration')
        path=owner/'config/windows226.local.json'
        if path.is_symlink():raise ValueError('Refuse credential symlink')
        cfg=json.loads(path.read_text());assert cfg['host']=='192.168.10.226' and cfg['stock'] is True
        if server=='windows_amd':
            # User identifies .176 as the same machine after USB-NIC/GPU swap.
            # The independently enrolled .226 fingerprint must still match.
            cfg['host']='192.168.10.176'
            self.amd_native=True
        if server=='windows_nv172':
            cfg['host']='192.168.10.172';self.nv172_native=True
        self.token=token;self.connection=paramiko.Transport((cfg['host'],22));self.connection.start_client(timeout=12)
        actual=base64.b64encode(hashlib.sha256(self.connection.get_remote_server_key().asbytes()).digest()).decode().rstrip('=')
        if actual!=cfg['host_key_sha256']:self.connection.close();raise ValueError('Enrolled Windows SSH host key changed')
        self.connection.auth_password(cfg['username'],cfg['password'])
        if server=='windows_nv172':
            witness=self._powershell("@{gpu=(& nvidia-smi.exe --query-gpu=name,uuid,driver_version --format=csv,noheader|Out-String)}|ConvertTo-Json -Compress")
            if 'RTX 2060' not in witness.get('gpu',''):
                self.connection.close();raise ValueError('Returned RTX2060 hardware witness required')
    def __enter__(self):return self
    def __exit__(self,*exc):
        if hasattr(self,'client'):self.client.close()
        else:self.connection.close()
    def _powershell(self,script):
        command='powershell.exe -NoProfile -NonInteractive -EncodedCommand '+base64.b64encode(("$ErrorActionPreference='Stop'\n$ProgressPreference='SilentlyContinue'\n"+script).encode('utf-16le')).decode()
        channel=self.connection.open_session(timeout=10);channel.settimeout(25);channel.exec_command(command)
        stdout=channel.makefile('rb').read().decode('utf-8-sig');error=channel.makefile_stderr('rb').read().decode('utf-8-sig');code=channel.recv_exit_status();channel.close()
        if code:raise RuntimeError('Read-only owned Windows evidence failed: '+error[:400])
        return json.loads(stdout)
    def _process(self):
        return self._powershell(r"""
$needle='[\\/]__TOKEN__[\\/]'
$rows=@(Get-CimInstance Win32_Process -Filter "Name='ffmpeg.real.exe'"|Where-Object {$_.CommandLine -match $needle -and $_.ExecutablePath -and [IO.Path]::GetFullPath($_.ExecutablePath) -eq 'C:\Program Files\SageTV\SageTV\plugins\SageTVFFmpegPlugin\runtime\ffmpeg.real.exe'})
if($rows.Count -ne 1){throw 'Exact producer-owned encoder unavailable or ambiguous'}
@{pid=$rows[0].ProcessId;startedUtc=$rows[0].CreationDate.ToUniversalTime().ToString('o');command=[string]$rows[0].CommandLine}|ConvertTo-Json -Compress
""".replace('__TOKEN__',self.token))
    def identity(self):
        process=self._process();progress_directory(process['command'],self.token)
        return {k:process[k] for k in ('pid','startedUtc')}
    def process(self):
        """Only the executable and progress directory of this exact producer."""
        process=self._process();progress_directory(process['command'],self.token)
        return process
    def runtime_status185(self):
        """Exact native185 MIM/child observation, not a token-owned Direct claim.

        The caller must independently enforce single-producer/source custody.
        This uses the existing enrolled OS connection and never changes INI.
        """
        if not hasattr(self,'client') and not getattr(self,'amd_native',False) and not getattr(self,'nv172_native',False):raise ValueError('Explicit native Windows enrollment required')
        return self._powershell(r"""
$runtime='C:\Program Files\SageTV\SageTV\plugins\SageTVFFmpegPlugin\runtime'
$status=(& (Join-Path $runtime 'ffmpeg_MIM.exe') --mim-status|Out-String)|ConvertFrom-Json
if($LASTEXITCODE -ne 0){throw 'Native MIM status failed'}
$children=@(Get-CimInstance Win32_Process -Filter "Name='ffmpeg.real.exe'"|Where-Object {$_.ExecutablePath -and [IO.Path]::GetFullPath($_.ExecutablePath) -eq (Join-Path $runtime 'ffmpeg.real.exe')}|ForEach-Object {@{parent=$_.ParentProcessId;pid=$_.ProcessId;startedUtc=$_.CreationDate.ToUniversalTime().ToString('o');command=[string]$_.CommandLine}})
@{status=$status;children=$children}|ConvertTo-Json -Depth 12 -Compress
""")
    def provider_listener185(self):
        """Fixed-port read-only absence proof; a TCP timeout is not absence."""
        if not hasattr(self,'client') and not getattr(self,'amd_native',False) and not getattr(self,'nv172_native',False):raise ValueError('Explicit native Windows enrollment required')
        return self._powershell("@{listeners=@(Get-NetTCPConnection -State Listen|Where-Object {$_.LocalPort -eq 31910}|Select-Object LocalAddress,LocalPort,OwningProcess)}|ConvertTo-Json -Depth 4 -Compress")

    def gpu_engines185(self):
        if not hasattr(self,'client') and not getattr(self,'amd_native',False) and not getattr(self,'nv172_native',False):raise ValueError('Explicit native Windows enrollment required')
        process=self._process();pid=process['pid']
        if type(pid) is not int or pid<=0:raise ValueError('Exact process required')
        rows=self._powershell("@{engines=@(Get-CimInstance Win32_PerfFormattedData_GPUPerformanceCounters_GPUEngine|Where-Object {$_.Name -like 'pid_"+str(pid)+"_*'}|Select-Object Name,UtilizationPercentage)}|ConvertTo-Json -Depth 4 -Compress")
        if self._process()['startedUtc']!=process['startedUtc']:raise ValueError('Encoder identity changed during observation')
        return dict(process=process,**rows)
    def packets(self,segment_count=1):
        if type(segment_count) is not int or not 1<=segment_count<=5:raise ValueError('Bounded packet window required')
        process=self._process();directory=progress_directory(process['command'],self.token)
        # The path is derived from one verified native process, never supplied
        # by an HTTP caller. Escape the Windows literal, not a shell fragment.
        literal=directory.replace("'","''")
        return self._powershell(r"""
$directory='__DIRECTORY__'
$files=@(Get-ChildItem -LiteralPath $directory -Filter 'seg_*.ts' -File|Where-Object {!($_.Attributes -band [IO.FileAttributes]::ReparsePoint)}|Sort-Object Name)
if($files.Count -lt __COUNT__+1){throw 'No closed owned media segment window'}
$packets=@()
foreach($selected in $files[(-__COUNT__-1)..-2]){
 if($selected.Directory.FullName -ne $directory){throw 'Segment escaped exact owner'}
 $json=& 'C:\Program Files\SageTV\SageTV\plugins\SageTVFFmpegPlugin\runtime\ffprobe.exe' -v error -select_streams v:0 -show_entries packet=pts_time,duration_time,size -of json $selected.FullName
 if($LASTEXITCODE -ne 0){throw 'Owned segment inspection failed'}
 $packets+=($json -join "`n"|ConvertFrom-Json).packets
}
@{packets=$packets}|ConvertTo-Json -Depth 5 -Compress
""".replace('__DIRECTORY__',literal).replace('__COUNT__',str(segment_count)))['packets']
