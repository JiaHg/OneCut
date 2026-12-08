from kit import *
from dz import scallop,ring,at,both,U
X=[]
def reg(title,meaning):
    def deco(f):
        X.append((title,meaning,f));return f
    return deco
def starout(w,tipr,notchr,tip_a=0):
    if tip_a==0: return w.outside_xy([w.P(notchr+.1,-1.3),w.P(notchr,-1),w.P(tipr,0),w.P(notchr,1),w.P(notchr+.1,1.3)])
    return w.outside_xy([w.P(tipr,-1.02),w.P(tipr,-1),w.P(notchr,1),w.P(notchr+.02,1.3)])
def starmap(w,st,ed,G,big=.13,small=.09,lw=.013):
    lines=U([w.stroke([G(st[i]),G(st[j])],lw,taper=(False,False)) for i,j in ed])
    stars=U([w.put(star(5,.45),*G(p),big if i==0 else small) for i,p in enumerate(st)])
    return U([lines,stars])

@reg('白羊座','羊角盘旋如卷草，勇敢热烈，敢为人先')
def aries():
    w=Wedge(4)
    w.add(starout(w,1,.8),'八角星芒外缘')
    w.add(w.stroke([(.3,-.1),(.5,-.34),(.64,-.5)],.026,curl=-1,curlsize=.085,taper=(True,True),turns=1.5),'羊角·左')
    w.add(w.stroke([(.3,.1),(.5,.34),(.64,.5)],.026,curl=1,curlsize=.085,taper=(True,True),turns=1.5),'羊角·右')
    w.add(w.put(star(4,.3),.84,0,.14),'亮星')
    w.add(both(w,star(4,.3),.62,.1),'小星')
    w.add(w.put(star(8,.45),0,0,.3),'星芒')
    return w

@reg('金牛座','金牛星图嵌在六角星里，踏实温厚')
def taurus():
    w=Wedge(3)
    w.add(starout(w,1,.76),'六角星外缘')
    st=[(.5,.86),(.42,.6),(.36,.46),(.1,.14),(.6,.48),(.8,.12),(.9,.9)];ed=[(0,1),(1,2),(2,3),(1,4),(4,5),(0,6)]
    G=lambda p:(.83-.44*p[1],(p[0]-.5)*1.05*(.55+.6*p[1]))
    w.add(starmap(w,st,ed,G,.15,.105,.016),'金牛星图')
    w.add(w.put(glyph('♉'),.26,0,.17),'金牛符号')
    w.add(both(w,star(4,.3),.52,.11),'小星')
    w.add(w.put(circle(),0,0,.1),'圆心')
    return w

@reg('双子座','两两相伴，双环相扣，灵动聪慧')
def gemini():
    w=Wedge(4)
    w.add(w.outside(scallop(.05,2)),'双弧外缘')
    w.add(w.put(zoo('twins'),.63,0,.38),'双子')
    w.add(both(w,star(5,.45),.84,.12),'双星')
    w.add(w.arc(.39,-.8,.8,.016),'外环')
    w.add(w.arc(.32,-.74,.74,.016),'内环')
    w.add(ring(w,petal(),.2,1,.16),'花瓣')
    w.add(w.put(circle(),0,0,.08),'圆心')
    return w

@reg('巨蟹座','蟹立水波，气泡串串，温柔顾家')
def cancer():
    w=Wedge(4)
    w.add(w.outside(lambda a:1-.04*(1+math.cos(pi*a*2))/2),'水波外缘')
    w.add(w.put(zoo('crab'),.64,-1,.44),'巨蟹')
    w.add(U([w.put(circle(),.5,1,.12),w.put(circle(),.66,1,.085),w.put(circle(),.79,1,.06),w.put(circle(),.89,1,.04)]),'气泡')
    w.add(w.stroke([(.3,-.6),(.33,-.1),(.3,.4),(.33,.8)],.016),'水波')
    w.add(w.stroke([(.22,-.7),(.24,-.2),(.22,.3),(.24,.75)],.014),'水波')
    w.add(w.put(circle(),0,0,.12),'水心')
    return w

def lionface():
    m=zoo('lion2');face=affinity.translate(circle(.56),0,.03)
    mane=m.difference(face.buffer(.035)).difference(poly([(-.07,.2),(.07,.2),(.09,.6),(-.09,.6)]))
    eyes=U([affinity.translate(circle(.085),-.12,-.03),affinity.translate(circle(.085),.12,-.03)])
    nose=affinity.translate(affinity.scale(tri(.5),.12,-.1,origin=(0,0)),0,.1)
    return U([mane,eyes,nose])
@reg('狮子座','三只雄狮鬃毛如日，光芒万丈')
def leo():
    w=Wedge(3)
    w.add(w.outside(lambda a:1-.05*abs(((a+1)*2)%2-1)),'火焰外缘')
    w.add(w.put(lionface(),.58,-1,.56),'雄狮')
    w.add(w.put(glyph('♌'),.7,.45,.2),'狮子符号')
    w.add(w.put(star(5,.45),.48,1,.13).union(w.put(star(5,.45),.86,.9,.08)),'轩辕星')
    w.add(at(w,tri(.1),.22,[-.5,.5],.14),'光芒')
    w.add(w.put(circle(),0,0,.14),'太阳')
    return w

@reg('处女座','麦穗编成花环，细致纯净，丰收在望')
def virgo():
    w=Wedge(4)
    w.add(ring(w,circle(),.93,4,.035),'连珠纹')
    w.add(w.put(zoo('wheat'),.64,0,.4,78),'麦穗花环')
    w.add(ring(w,star(4,.3),.3,1,.13),'小星')
    w.add(both(w,circle(),.3,.05),'星点')
    w.add(w.put(star(8,.45),0,0,.22),'星芒')
    return w

@reg('天秤座','八方端正，四架天平，平衡和谐')
def libra():
    w=Wedge(4);c=.92
    w.add(w.outside(lambda a:c/math.cos(a*w.h)),'八角外缘')
    y=-c*R
    w.add(U([affinity.translate(affinity.scale(diamond(.5),5,5,origin=(0,0)),x,y+9.5) for x in np.arange(-20,21,10)]),'菱格边')
    w.add(w.put(zoo('scales'),.58,-1,.4),'天平')
    w.add(w.put(star(4,.3),.56,1,.2),'四角星')
    w.add(w.put(glyph('♎'),.74,.42,.15),'天秤符号')
    w.add(w.put(circle(),0,0,.12),'圆心')
    return w

@reg('天蝎座','蝎尾高扬，尖刺成环，坚定深情')
def scorpio():
    w=Wedge(3)
    w.add(w.outside(lambda a:1-.07*abs(((a+1)*2.5)%2-1)),'尖刺外缘')
    w.add(w.put(zoo('scorp'),.58,0,.5,10),'天蝎')
    w.add(both(w,star(4,.3),.76,.13),'心宿星')
    w.add(ring(w,diamond(.4),.25,3,.085),'菱纹')
    w.add(w.put(star(6,.5),0,0,.2),'星心')
    return w

@reg('射手座','六支箭射向六角星尖，志在远方')
def sagittarius():
    w=Wedge(6)
    w.add(starout(w,1,.74,tip_a=-1),'六角星外缘')
    w.add(w.sector(.34,.8,-1.2,-.93),'箭杆')
    w.add(w.put(tri(.5),.86,-1,.15),'箭头')
    w.add(U([w.put(leaf(.3),.4,-.72,.13,-35),w.put(leaf(.3),.3,-.7,.11,-35)]),'箭羽')
    w.add(w.stroke([(.5,-.55),(.62,-.2),(.62,.4),(.5,.95)],.022,taper=(True,False)),'弓')
    w.add(w.put(star(4,.3),.42,1,.14),'小星')
    w.add(w.put(circle(),0,0,.12),'圆心')
    return w

@reg('摩羯座','山羊登高，海浪在下，坚韧踏实')
def capricorn():
    w=Wedge(3)
    w.add(w.outside_xy([w.P(.9,-1.3),w.P(.83,-1),w.P(.94,-.56),w.P(.88,-.32),w.P(1,0),w.P(.88,.32),w.P(.94,.56),w.P(.83,1),w.P(.9,1.3)]),'群山外缘')
    w.add(w.put(zoo('goat'),.6,0,.4),'山羊')
    w.add(w.stroke([(.36+.022*math.cos(pi*a*3),a) for a in np.linspace(-.92,.92,13)],.018),'海浪')
    w.add(w.stroke([(.28+.02*math.cos(pi*a*3+pi),a) for a in np.linspace(-.9,.9,13)],.016),'海浪')
    w.add(both(w,star(4,.3),.62,.15),'亮星')
    w.add(w.put(star(6,.5),0,0,.2),'星心')
    return w

@reg('水瓶座','四只宝瓶倾出水纹，独立创新')
def aquarius():
    w=Wedge(4)
    w.add(w.outside(lambda a:1-.035*(1+math.cos(pi*a*3))/2),'水波外缘')
    w.add(w.put(zoo('amphora'),.62,-1,.5),'宝瓶')
    w.add(w.stroke([(.84+.02*math.cos(pi*a*4),a) for a in np.linspace(-.3,.95,11)],.016),'水纹')
    w.add(w.stroke([(.72+.02*math.cos(pi*a*4+pi),a) for a in np.linspace(-.2,.95,11)],.016),'水纹')
    w.add(U([w.put(drop(),.56,.55,.11),w.put(drop(),.42,1,.12),w.put(drop(),.56,1,.08)]),'水滴')
    w.add(ring(w,petal(),.2,1,.15),'涟漪')
    w.add(w.put(circle(),0,0,.08),'水心')
    return w

@reg('双鱼座','双鱼首尾相逐，丝带相连，心有灵犀')
def pisces():
    w=Wedge(3)
    w.add(w.outside(scallop(.03,4)),'浪花外缘')
    f=zoo('fish2')
    w.add(w.put(f,.64,-.48,.34,90),'鱼·游向外')
    w.add(w.put(f,.6,.48,.34,-90),'鱼·游向里')
    w.add(w.stroke([(.44,-.5),(.34,-.2),(.33,.2),(.4,.48)],.016),'丝带')
    w.add(U([w.put(circle(),.88,0,.06),w.put(circle(),.8,.0,.04),w.put(circle(),.3,1,.07),w.put(circle(),.3,-1,.07)]),'气泡')
    w.add(w.put(plum(6),0,0,.26),'水花')
    return w

if __name__=='__main__':
    L=[]
    for t,m,f in X:
        w=f();L.append((t,w,0))
    sheet(L,'dx.png',4,440)
    for t,w,_ in L:
        dd=w.debug()
        if dd:print(t,dd)
