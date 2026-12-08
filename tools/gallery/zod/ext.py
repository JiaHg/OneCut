from PIL import Image, ImageDraw, ImageFont
import numpy as np, cv2, json,sys
f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
names=['xtree','santa','snowman','bell2','gift','sock','candle','angel','sled','mitten','house','ribbon','bird','dove','swan','crane','peacock','deer','bat2','lantern','lotusf','maple','turtle','fanf','elephant','sakura','dolphin','tulip','twins','lion2','wheat','scales','amphora','rat','ox','tiger','rabbit','dragon','snake','horse','goat','monkey','rooster','dog','pig','poodle','cat','dog2','fish2','butterfly','crab','lion','scorp','ram']
ems=['🎄','🎅','⛄','🔔','🎁','🧦','🕯','👼','🛷','🧤','🏠','🎀','🐦','🕊','🦢','🦩','🦚','🦌','🦇','🏮','🪷','🍁','🐢','🪭','🐘','🌸','🐬','🌷','🧑‍🤝‍🧑','🦁','🌾','⚖️','🏺','🐀','🐂','🐅','🐇','🐉','🐍','🐎','🐐','🐒','🐓','🐕','🐖','🐩','🐈','🦮','🐟','🦋','🦀','🦁','🦂','🐏']
out={}
for n,e in zip(names,ems):
    im=Image.new('RGBA',(160,140),(0,0,0,0));ImageDraw.Draw(im).text((8,4),e,font=f,embedded_color=True)
    A=np.array(im).astype(np.float32);a=A[:,:,3].copy()
    if n=='dog2':
        sat=A[:,:,:3].max(2)-A[:,:,:3].min(2);xs=np.arange(A.shape[1])[None,:].repeat(A.shape[0],0)
        a[(sat<40)&(xs>50)&(A[:,:,3]>0)]=0
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,k)
    a=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(a,(0,0),2.0 if n in('scales','wheat','deer','crane','dove','maple','fanf','sled','angel','santa','xtree','snowman','gift') else 3.0)
    m=(a>128).astype(np.uint8)
    CL={'crab':15,'wheat':11,'scorp':9,'monkey':21}
    if n in CL:
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(CL[n],CL[n]));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea)
    p=cv2.approxPolyDP(c,1.6 if n in('scales','wheat','deer','crane','dove','maple','fanf','sled','angel','santa','xtree','snowman','gift') else 2.2,True)[:,0,:].astype(float)
    x0,y0=p.min(0);x1,y1=p.max(0);s=max(x1-x0,y1-y0)
    p=(p-[(x0+x1)/2,(y0+y1)/2])/s+.5
    out[n]=[[round(x,3),round(y,3)] for x,y in p]
    print(n,len(p))
d0=json.load(open('sil.json'));out['snake']=d0['snake'];json.dump(out,open('sil.json','w'))
