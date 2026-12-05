import sys
from PIL import Image
import os
src=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
im=Image.open(src); W,H=im.size; base=os.path.basename(src)[:-4]
if W>1000:
    step=1500
    for k,y in enumerate(range(0,H,step)):
        c=im.crop((0,y,W,min(H,y+step))); c=c.resize((1000,round(c.height*1000/W)))
        c.save(f'{out}/{base}-{k}.png')
else:
    # phone: columns of 1500px tall, up to 4 per sheet
    cols=[im.crop((0,y,W,min(H,y+1500))) for y in range(0,H,1500)]
    for s in range(0,len(cols),4):
        grp=cols[s:s+4]; sheet=Image.new('RGB',(len(grp)*(W+20),1500),'#888')
        for i,c in enumerate(grp): sheet.paste(c,(i*(W+20),0))
        sheet.save(f'{out}/{base}-{s//4}.png')
