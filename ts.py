exec(open('asr.py').read().split('for f in')[0])
for n in ['01','02','03','04','05','06','07b','08','09']:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'aud/{n}.mp3','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);print(n,' '.join(f'{t}@{x:.2f}' for t,x in zip(s.result.tokens,s.result.timestamps)))
