set -e
P="fps=30,settb=1/30,setsar=1"; pad(){ echo "tpad=stop_mode=clone:stop_duration=2,trim=duration=$1,setpts=PTS-STARTPTS,$P"; }
ffmpeg -v error -y -i s2/1a.mp4 -i s2/1b.mp4 -i s2/1c.mp4 -i seg/2a.mp4 -i seg/2b.mp4 -i seg/2c.mp4 -i s2/3a.mp4 -i s2/3b.mp4 -i s2/4.mp4 -i seg/5.mp4 -i sfx.wav -i voice.mp3 -filter_complex "
[0]$(pad 4.2)[a];[1]$(pad 1.8)[b];[2]$(pad 1.3)[c];[3]setpts=PTS*0.8636,$(pad 1.9)[d];[4]$(pad 3.2)[e];
[5]$(pad 1.5),scale=w='1080*(1+0.04*exp(-t*3))':h='1920*(1+0.04*exp(-t*3))':eval=frame:flags=bilinear,crop=1080:1920,setsar=1[f];
[6]$(pad 1.75)[g];[7]$(pad 3.55)[h];[8]$(pad 4.55)[i];[9]setpts=PTS*1.08,$(pad 5.35)[j];
[a][b][c][d][e][f][g][h][i]concat=n=9:v=1,settb=1/30[k];[k][j]xfade=transition=zoomin:duration=0.4:offset=23.2,ass=caps2.ass:fontsdir=/home/user/tiktok/fonts,format=yuv420p[v];
[11]aresample=48000,highpass=f=75,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=28.5,asplit[vo][sc];
[10]volume=0.9[fx];[fx][sc]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=220[fd];
[vo][fd]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[au]" \
 -map '[v]' -map '[au]' -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 256k -movflags +faststart -t 28.5 final.mp4
