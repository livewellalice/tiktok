import sys,cv2,numpy as np,onnxruntime as ort
k=int(sys.argv[1]);o=ort.SessionOptions();o.intra_op_num_threads=1
s=ort.InferenceSession('/root/.u2net/isnet-general-use.onnx',o,providers=['CPUExecutionProvider']);n=s.get_inputs()[0].name
for i in range(73+k,244,4):
    im=cv2.imread(f'fr/a{i:04d}.png');x=cv2.resize(im[...,::-1],(1024,1024)).astype(np.float32)/255-.5
    m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min())
    cv2.imwrite(f'mt/a{i:04d}.png',(cv2.resize(m,(im.shape[1],im.shape[0]))*255).astype(np.uint8))
