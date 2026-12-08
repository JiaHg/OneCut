from kit import *
U=unary_union
def scallop(d=.05,k=2): return lambda a: 1-d*(1-abs(math.sin(pi*(a+1)/2*k)))
def ring(w,g,r,count,size,rot=0): return U([w.put(g,r,-1+(2*i+1)/count,size,rot) for i in range(count)])
def at(w,g,r,As,size,rot=0): return U([w.put(g,r,a,size,rot) for a in As])
def both(w,g,r,size,rot=0): return U([w.put(g,r,-1,size,rot),w.put(g,r,1,size,rot)])
def paw():
    return U([affinity.scale(Point(0,.12).buffer(.26),1.15,.9,origin=(0,.12))]+[Point(x,y).buffer(.105) for x,y in [(-.33,-.12),(-.12,-.33),(.12,-.33),(.33,-.12)]])
Z=[]
def reg(title,meaning):
    def deco(f):
        Z.append((title,meaning,f));return f
    return deco

@reg('子鼠纳福','鼠咬天开，葫芦藤蔓绵绵，多子多福')
def rat():
    w=Wedge(4)
    w.add(w.outside(scallop(.045,2)),'花边外缘')
    w.add(ring(w,circle(),.925,4,.035),'连珠纹')
    w.add(w.put(zoo('rat'),.69,.05,.38),'鼠·机灵')
    w.add(w.stroke([(.3,-1.06),(.42,-.5),(.44,0),(.4,.4)],.022,curl=1,curlsize=.075,taper=(False,True)),'葫芦藤')
    w.add(w.stroke([(.43,-.2),(.52,-.5),(.5,-.72)],.016,curl=-1,curlsize=.04),'卷须')
    w.add(w.put(gourd(),.27,.45,.17,180),'葫芦·福禄')
    w.add(w.put(leaf(.24),.5,.72,.13,35),'藤叶')
    w.add(w.put(plum(),0,0,.2),'花心')
    return w

@reg('丑牛耕春','方方正正，勤恳踏实，牛转乾坤')
def ox():
    w=Wedge(2);c=.72
    w.add(w.outside(lambda a:c/math.cos(a*w.h)),'方胜外缘')
    y=-c*R
    w.add(U([poly([(x-2.4,y+5),(x+2.4,y+5),(x+2.4,y+9.8),(x-2.4,y+9.8)]) for x in np.arange(-52.5,53,7.5)]),'回纹边')
    w.add(poly([(-50,y+13.5),(50,y+13.5),(50,y+15),(-50,y+15)]),'边线')
    w.add(w.put(zoo('ox'),.42,0,.4),'牛·勤恳')
    w.add(both(w,plum(),.82,.12),'角花')
    w.add(w.put(star(4,.3),0,0,.24,45),'四角星')
    w.add(both(w,diamond(.4),.3,.09),'菱花')
    return w

@reg('寅虎生威','虎踞竹林，威风八面，驱邪护佑')
def tiger():
    w=Wedge(3)
    tip=w.P(1,0);n1=w.P(.8,-1);n2=w.P(.8,1);n0=w.P(.9,-1.3);n3=w.P(.9,1.3)
    w.add(w.outside_xy([n0,n1,tip,n2,n3]),'六角山形外缘')
    w.add(at(w,tri(.32),.8,[-.3,.3],.06,180),'锯齿·虎牙')
    w.add(w.put(zoo('tiger'),.56,0,.42),'虎·威武')
    w.add(U([w.put(leaf(.2),.4,-1,.26),w.put(leaf(.2),.4,1,.26),w.put(leaf(.2),.36,-.5,.14,32),w.put(leaf(.2),.36,.5,.14,-32)]),'竹叶·平安')
    w.add(at(w,tri(.1),.2,[-.5,.5],.16),'光芒')
    w.add(w.put(circle(),0,0,.09),'圆心')
    return w

@reg('卯兔望月','月窗里卧着玉兔，花好月圆')
def rabbit():
    w=Wedge(3)
    w.add(ring(w,crescent(.34),.93,4,.07),'月牙纹')
    win=w.put(circle(),.6,0,.5)
    fig,eye=w.figure('rabbit',.5,-.08,.31)
    w.add(w.yang(win,fig,eye),'月窗·玉兔')
    w.add(both(w,cloud(),.8,.15),'云纹·如意')
    w.add(both(w,plum(),.4,.12),'桂花')
    w.add(ring(w,petal(),.21,2,.13),'花瓣')
    w.add(w.put(circle(),0,0,.09),'花心')
    return w

@reg('辰龙祥云','龙腾云海，鳞光闪闪，鸿运当头')
def dragon():
    w=Wedge(4)
    w.add(w.outside(lambda a:1-.075*(1-abs(math.sin(pi*(a+1))))**.8),'云头外缘')
    w.add(w.put(zoo('dragon'),.66,0,.42),'龙·腾飞')
    w.add(at(w,crescent(.36),.42,[-.5,.5],.085),'龙鳞·外')
    w.add(at(w,crescent(.36),.33,[-1,0,1],.075),'龙鳞·中')
    w.add(at(w,crescent(.36),.245,[-.5,.5],.062),'龙鳞·内')
    w.add(w.put(circle(),0,0,.13),'宝珠')
    w.add(both(w,cloud(),.84,.13),'祥云')
    return w

@reg('巳蛇盘福','灵蛇蜿蜒盘绕，鳞纹如锦，聪慧献瑞')
def snake():
    w=Wedge(3)
    w.add(w.outside(lambda a:1-.035*(1+math.cos(pi*a*3))/2),'水波外缘')
    w.add(ring(w,diamond(.34),.91,5,.065),'蛇鳞纹')
    w.add(w.put(zoo('snake'),.6,0,.56,-12),'蛇·灵动')
    w.add(both(w,cloud(),.6,.17),'灵芝·如意')
    w.add(ring(w,diamond(.36),.3,3,.1),'菱纹')
    w.add(ring(w,drop(),.15,1,.13),'水滴')
    return w

@reg('午马奔腾','走马灯里六匹骏马，马到成功')
def horse():
    w=Wedge(3)
    w.add(w.outside(scallop(.04,3)),'莲瓣外缘')
    w.add(ring(w,tri(.3),.9,6,.065,180),'锯齿纹')
    win=w.sector(.45,.83,-.7,.7)
    fig,eye=w.figure('horse',.61,0,.46)
    w.add(w.yang(win,fig,eye,grow=1.1),'走马灯·骏马')
    w.add(ring(w,crescent(),.355,3,.1),'月牙纹')
    w.add(ring(w,petal(),.225,2,.15),'花瓣')
    w.add(w.put(circle(),0,0,.07),'花心')
    return w

@reg('未羊开泰','海棠形里三阳开泰，吉祥如意')
def goat():
    w=Wedge(2)
    w.add(w.outside(lambda a:1-.2*(1-abs(math.sin(pi*(a+1)/2)))**1.3),'海棠外缘')
    w.add(ring(w,crescent(.34),.9,3,.075),'月牙纹')
    w.add(w.put(zoo('goat'),.62,0,.42),'羊·吉祥')
    w.add(both(w,cloud(),.56,.17),'云纹·如意')
    w.add(at(w,tri(.07),.29,[-.75,-.25,.25,.75],.2),'阳光长芒')
    w.add(at(w,tri(.1),.25,[-1,-.5,0,.5,1],.1),'阳光短芒')
    w.add(w.put(circle(),0,0,.24),'太阳')
    return w

@reg('申猴献寿','灵猴攀枝摘桃，福寿安康')
def monkey():
    w=Wedge(3)
    w.add(w.outside(lambda a:1-.11*abs(a)**1.5),'桃瓣外缘')
    w.add(w.put(zoo('monkey'),.56,.12,.42),'猴·灵巧')
    w.add(w.stroke([(.8,-1.06),(.77,-.6),(.8,-.15),(.79,.2)],.022,curl=1,curlsize=.045,taper=(False,True)),'桃枝')
    w.add(w.put(peach(),.63,-.62,.15,180),'寿桃·长寿')
    w.add(U([w.put(leaf(.24),.69,-.32,.12,150)]),'桃叶')
    w.add(both(w,peach(),.3,.12),'小桃')
    w.add(w.put(plum(),0,0,.2),'桃花')
    return w

@reg('酉鸡报晓','金鸡立在旭日边上，一唱天下白')
def rooster():
    w=Wedge(3)
    fig,eye=w.figure('rooster',.775,0,.42)
    out=w.outside(lambda a:.62).difference(fig.buffer(.9))
    w.add(U([out,eye]),'金鸡剪影外缘')
    w.add(at(w,tri(.08),.42,[-.66,0,.66],.3),'朝阳长芒')
    w.add(at(w,tri(.11),.36,[-.33,.33,-1,1],.16),'朝阳短芒')
    w.add(w.put(circle(),0,0,.22),'旭日')
    return w

@reg('戌狗守岁','六角窗棂下小狗守家，雪地踏梅')
def dog():
    w=Wedge(3);c=.86
    w.add(w.outside(lambda a:c/math.cos(a*w.h)),'六角窗外缘')
    y=-c*R
    w.add(poly([(-40,y+4.5),(40,y+4.5),(40,y+6.2),(-40,y+6.2)]),'窗框线')
    w.add(w.put(zoo('dog2'),.52,0,.43),'狗·忠诚')
    w.add(both(w,paw(),.74,.13),'梅花脚印')
    w.add(both(w,paw(),.32,.1),'梅花脚印')
    w.add(w.put(plum(),0,0,.2),'梅花')
    return w

@reg('亥猪纳财','肥猪拱门，铜钱滚滚，富贵满堂')
def pig():
    w=Wedge(4)
    w.add(w.outside(scallop(.07,1)),'连弧外缘')
    w.add(ring(w,circle(),.915,3,.04),'连珠纹')
    w.add(w.put(zoo('pig'),.63,0,.37),'猪·富足')
    w.add(both(w,coin(.8),.43,.2),'铜钱·纳财')
    w.add(w.sector(.085,.15,-.6,.6),'钱纹')
    w.add(w.put(circle(),0,0,.07),'钱眼')
    return w

if __name__=='__main__':
    L=[]
    for t,m,f in Z:
        w=f();L.append((t,w,0))
    sheet(L,'dz.png',4,440)
    for t,w,_ in L:
        dd=w.debug()
        if dd:print(t,dd)
