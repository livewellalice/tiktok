import sys,subprocess,glob,numpy as np,sherpa_onnx
D=glob.glob('dl/th/*')[0]
g=lambda p:sorted(glob.glob(D+'/'+p))[0]
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=g('encoder*int8.onnx'),decoder=[x for x in glob.glob(D+'/decoder*.onnx') if 'int8' not in x][0],joiner=g('joiner*int8.onnx'),tokens=D+'/tokens.txt',num_threads=4)
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);print(f,round(len(a)/16000,2),s.result.text)
