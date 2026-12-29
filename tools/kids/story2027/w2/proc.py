# process raw ElevenLabs line -> character voice wav (trim 60ms lead / 150ms tail, character fx, -16 LUFS)
import sys,json,subprocess,os
FX={'duggu':'asetrate=44100*0.917,aresample=44100,atempo=1.0905',
    'chia':'asetrate=44100*1.1225,aresample=44100,atempo=0.8909',
    'pip':'asetrate=44100*1.1892,aresample=44100,atempo=0.8409,aecho=0.8:0.85:6|11:0.45|0.3,highpass=f=180,lowpass=f=7000',
    'hoot':'anull'}
lines=json.load(open(sys.argv[1])); lang=sys.argv[2]; src=sys.argv[3]; out=sys.argv[4]; os.makedirs(out,exist_ok=True)
for ep,L in lines.items():
  for lid,who,en,hi in L:
    i=f'{src}/{lang}_{lid}.mp3'; o=f'{out}/{lid}.wav'
    trim='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse'
    af=f"aresample=44100,{trim},{FX[who]},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100"
    subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-af',af,'-ac','1','-ar','44100',o],check=True)
print('ok')
