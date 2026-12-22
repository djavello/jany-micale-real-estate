param([switch]$SoloExportar)
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force temp | Out-Null
$d=$PSScriptRoot
$env:TMP="$d\temp"
$env:TEMP=$env:TMP
$env:PYTHONDONTWRITEBYTECODE=1

$py=(Get-Command python -CommandType Application).Source
$bin="node_modules\@remotion\compositor-win32-x64-msvc"
if((Get-Item .).PSDrive.Free -lt 3GB){throw 'Espacio insuficiente'}
if(!$SoloExportar){
 & $py -W ignore Montaje.py
 if($LASTEXITCODE){throw 'Error de plano'}
 & $py -W ignore Finaliza.py extras mix
 if($LASTEXITCODE){throw 'Error de mezcla'}
 if(!(Test-Path public/tour/cierre.mp4)){
 pwsh -NoProfile -File .\renderCierre.ps1 *>temp\cierre.log
 if($LASTEXITCODE){throw 'Error de cierre'}
 }
 & $py -W ignore Finaliza.py export
 if($LASTEXITCODE){throw 'Error de normalizacion'}
}
$out='Jany_Micale_6007_Gene_Ave_Final.mp4'
& "$bin\ffmpeg.exe" -v warning -n -f concat -safe 0 -i playlist.txt -i public/tour/final.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart $out
if($LASTEXITCODE){throw 'Error de MP4'}
& "$bin\ffprobe.exe" -v error -show_entries stream=codec_name,width,height,duration,nb_frames,r_frame_rate -of compact $out
& $py Control.py final
