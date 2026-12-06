import sys
from PIL import Image
im=Image.open(sys.argv[1]);h=int(sys.argv[2]);w,H=im.size
for i in range(0,min(H,h*int(sys.argv[3])),h):
    im.crop((0,i,w,min(i+h,H))).save(sys.argv[1].replace('.png',f'_{i//h}.png'))
print(w,H)
