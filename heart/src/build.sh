set -e
P="fps=30,settb=1/30,setsar=1"; pad(){ echo "tpad=stop_mode=clone:stop_duration=2,trim=duration=$1,setpts=PTS-STARTPTS,$P"; }
ffmpeg -v error -y -i seg/1.mp4 -i seg/2a.mp4 -i seg/2b.mp4 -i seg/2c.mp4 -i seg/3.mp4 -i seg/4.mp4 -i seg/5.mp4 -i sfx.wav -filter_complex "
[0]$(pad 8.0)[a];[1]$(pad 2.2)[b];[2]$(pad 3.2)[c];
[3]$(pad 2.6),scale=w='1080*(1+0.045*exp(-t*2.2))':h='1920*(1+0.045*exp(-t*2.2))':eval=frame:flags=bilinear,crop=1080:1920,setsar=1[d];
[4]$(pad 6.0)[e];[5]$(pad 5.1)[f];[6]$(pad 4.8)[g];
[a][b][c][d][e][f]concat=n=6:v=1,settb=1/30[h];[h][g]xfade=transition=zoomin:duration=0.4:offset=26.7,ass=caps.ass:fontsdir=/home/user/tiktok/fonts,format=yuv420p[v]" \
 -map '[v]' -map 7:a -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k -movflags +faststart -t 31.5 rough.mp4
