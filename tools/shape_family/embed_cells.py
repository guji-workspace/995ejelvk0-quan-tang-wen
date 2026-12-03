import numpy as np,sys,torch
from open_guji_cv.clustering import sim_cnn
torch.set_num_threads(4)
z=np.load(sys.argv[1]+'/cells.npz'); ids=z['ids']; X=np.unpackbits(z['bits'],axis=1).astype(np.uint8)
net=sim_cnn.load_net('/home/user/open-guji/open-guji-cv/models/glyph_sim_qtw_v2/model.pt')
E=sim_cnn.embed(net,X)
np.savez(sys.argv[1]+'/emb_v2.npz',ids=ids,E=E.astype(np.float32)); print(E.shape,X.shape)
