param([string]$Name='temp/HabitacionesMaster',[switch]$Preview)
$ErrorActionPreference="Stop"
$d=$PSScriptRoot
$node=(Get-Command node -CommandType Application).Source
Set-Location $d
New-Item -ItemType Directory -Force temp | Out-Null
$env:TEMP="$d\temp"
$env:TMP=$env:TEMP
$env:TMPDIR=$env:TEMP
$env:REMOTION_DISABLE_TELEMETRY=1
$env:LOCALAPPDATA="$d\temp\Local"
$env:APPDATA="$d\temp\Roaming"
$env:XDG_CACHE_HOME="$d\.cache"
$env:USERPROFILE="$d\temp\render-user"
$env:HOME=$env:USERPROFILE
New-Item -ItemType Directory -Force $env:LOCALAPPDATA,$env:APPDATA,$env:USERPROFILE | Out-Null
if((Get-Item .).PSDrive.Free -lt 2GB){throw "Sin espacio suficiente en D"}
$chrome=(Get-ChildItem "node_modules\.remotion" -Filter chrome-headless-shell.exe -Recurse | Select-Object -First 1).FullName
$cli="node_modules\@remotion\cli\remotion-cli.js"
$opts=@("--browser-executable=$chrome","--timeout=90000","--concurrency=1","--codec=h264","--crf=15","--muted","--audio-codec=aac","--audio-bitrate=256k","--jpeg-quality=96")
if($Preview){$opts+=@("--scale=0.3333333333333333","--every-nth-frame=15","--muted")}
& $node $cli render Habitaciones.jsx Habitaciones "$Name.mp4" @opts
if($LASTEXITCODE -ne 0 -or $Preview){exit $LASTEXITCODE}
$bin="node_modules\@remotion\compositor-win32-x64-msvc"
& "$bin\ffmpeg.exe" -v error -n -i "$Name.mp4" -i public/habitaciones.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -t 3.366667 -movflags +faststart Jany_03_Habitaciones.mp4
if($LASTEXITCODE -ne 0){exit $LASTEXITCODE}
& "$bin\ffprobe.exe" -v error -show_entries stream=codec_name,width,height,duration,nb_frames,r_frame_rate -of compact Jany_03_Habitaciones.mp4
