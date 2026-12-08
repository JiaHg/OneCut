import json,numpy as np,cv2
N=400;S=800
m=np.zeros((S,S),np.uint8)
ts=np.linspace(0,1,N)
cx=lambda t:.2+.66*t
cy=lambda t:.5-.26*np.sin(2*np.pi*(1.0*t)+0.6)*(0.75+0.25*t)
for t in ts:
    w=max(.012,.04+.06*np.sin(np.pi*min(1,t*1.2)))
    cv2.circle(m,(int(cx(t)*S),int(cy(t)*S)),int(w*S),1,-1)
# head: oval at start, slightly larger
hx,hy=cx(0)-.07,cy(0)-.0
cv2.ellipse(m,(int(hx*S),int(hy*S)),(int(.1*S),int(.07*S)),-15,0,360,1,-1)
# tongue
pts=np.array([[hx-.07,hy-.02],[hx-.15,hy-.05],[hx-.125,hy-.02],[hx-.15,hy+.01],[hx-.07,hy+.0]])*S
cv2.fillPoly(m,[pts.astype(np.int32)],1)
m=cv2.GaussianBlur(m.astype(np.float32)*255,(0,0),4);m=(m>128).astype(np.uint8)
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=cv2.contourArea)
p=cv2.approxPolyDP(c,2.5,True)[:,0,:].astype(float)
x0,y0=p.min(0);x1,y1=p.max(0);s=max(x1-x0,y1-y0);p=(p-[(x0+x1)/2,(y0+y1)/2])/s+.5
d=json.load(open('sil.json'));d['snake']=[[round(x,3),round(y,3)] for x,y in p];json.dump(d,open('sil.json','w'));print(len(p))
