from kit import *
from dz import scallop,ring,at,both,U
from dx import starout
C=[]
def reg(title,meaning):
    def deco(f):
        C.append((title,meaning,f));return f
    return deco
def box(wd,ht): return poly([(-wd/2,-ht/2),(wd/2,-ht/2),(wd/2,ht/2),(-wd/2,ht/2)])
def holly():
    g=leaf(.3)
    for y in (-.25,0,.25):
        for sx in (-1,1): g=g.difference(Point(sx*.36,y).buffer(.16))
    return g
def seg(a,b,wd): return LineString([a,b]).buffer(wd)

@reg('雪夜小镇','小屋和松树围着雪地站成一圈，平安夜的灯亮了')
def village():
    w=Wedge(3);r0=.5
    figs=U([w.put(zoo('house'),r0+.19,-1,.4),w.put(zoo('xtree'),r0+.2,.22,.42),w.put(zoo('xtree'),r0+.12,1,.26)])
    w.add(w.outside(lambda a:r0).difference(figs.buffer(.8)),'小镇剪影外缘')
    hx=w.put(affinity.translate(box(.2,.2),.2,.14),r0+.19,-1,.4)
    w.add(hx,'窗·灯光')
    w.add(U([w.put(circle(),.62,.14,.045),w.put(circle(),.72,.3,.04)]),'树上彩球')
    w.add(ring(w,star(4,.3),.36,1,.14),'雪夜星')
    w.add(both(w,circle(),.38,.05),'雪粒')
    w.add(w.put(star(6,.42),0,0,.3),'雪花')
    return w

@reg('驯鹿星夜','六只驯鹿踏着星光而来')
def reindeer():
    w=Wedge(3)
    w.add(starout(w,1,.74),'六角星外缘')
    dg=zoo('deer').buffer(.012).buffer(-.012)
    dg=max(getattr(dg,'geoms',[dg]),key=lambda g:g.area);dg=type(dg)(dg.exterior)
    w.add(w.put(dg,.52,.0,.44),'驯鹿')
    w.add(w.put(star(5,.45),.87,0,.06),'星')
    w.add(U([w.put(holly(),.47,-.7,.15,-35),w.put(holly(),.47,.7,.15,35)]),'冬青叶')
    w.add(both(w,circle(),.64,.06),'冬青果')
    w.add(both(w,star(4,.3),.26,.12),'小星')
    w.add(w.put(star(6,.45),0,0,.2,30),'星心')
    return w

@reg('雪人迎冬','四个戴帽子的雪人，雪花纷纷落下')
def snowman():
    w=Wedge(4)
    w.add(w.outside(scallop(.045,2)),'雪堆外缘')
    sm=zoo('snowman').difference(box(.6,.05).buffer(0)).difference(affinity.translate(box(.9,.045),0,-.3))
    w.add(w.put(sm,.62,-1,.44),'雪人')
    w.add(w.put(zoo('xtree'),.62,1,.3),'小松树')
    w.add(U([w.put(circle(),r,a,s) for r,a,s in [(.88,.25,.05),(.8,-.3,.04),(.42,.3,.05),(.9,-.2,.03),(.36,-.35,.04),(.74,.1,.035),(.5,-.05,.035)]]),'雪花点点')
    w.add(w.put(star(8,.4),0,0,.24),'雪晶')
    return w

@reg('铃儿响叮当','系着蝴蝶结的铃铛，配上冬青枝叶')
def bells():
    w=Wedge(4)
    w.add(w.outside(scallop(.06,1)),'连弧外缘')
    b=zoo('bell2').difference(affinity.translate(box(1.2,.05),0,.24))
    w.add(w.put(b,.54,-1,.36),'铃铛')
    w.add(w.put(zoo('ribbon'),.8,-1,.24),'蝴蝶结')
    w.add(w.put(circle(),.32,-1,.07),'铃舌')
    w.add(U([w.put(holly(),.66,.62,.24,40),w.put(holly(),.5,.72,.2,-10)]),'冬青叶')
    w.add(U([w.put(circle(),.6,1,.075),w.put(circle(),.7,.86,.05)]),'冬青果')
    w.add(ring(w,petal(),.17,1,.15),'花瓣')
    w.add(w.put(circle(),0,0,.07),'花心')
    return w

@reg('圣诞礼盒','一整张就是一只系着缎带的方礼盒')
def giftbox():
    w=Wedge(2);c=.72;y=-c*R
    w.add(w.outside(lambda a:c/math.cos(a*w.h)),'礼盒外缘')
    w.add(U([poly([(sx*8,y+7),(sx*9.8,y+7),(sx*9.8,-17),(sx*8,-17)]) for sx in (-1,1)]),'缎带边线')
    w.add(U([poly([(sx*x,y+4.2),(sx*(x+5.5),y+4.2),(sx*(x+5.5),y+6.4),(sx*x,y+6.4)]) for sx in (-1,1) for x in np.arange(15,58,9.5)]),'缝线边')
    w.add(both(w,drop(),.2,.22),'蝴蝶结')
    w.add(w.put(circle(),0,0,.09),'结心')
    w.add(U([w.put(zoo('xtree'),.6,.5,.26,-22),w.put(zoo('xtree'),.6,-.5,.26,22)]),'小松树')
    w.add(both(w,star(5,.45),.74,.17),'金星')
    w.add(U([w.put(circle(),.42,s*.62,.045) for s in (-1,1)]+[w.put(circle(),.86,s*.74,.04) for s in (-1,1)]),'圆点')
    return w

@reg('冬青花环','中间镂空的冬青环，可以直接挂在门上')
def wreath():
    w=Wedge(6)
    w.add(w.outside(lambda a:1-.05*(1-math.cos(pi*a*2))/2),'叶缘外圈')
    w.add(poly([(0,0)]+[w.P(.4+.03*(1-math.cos(pi*a*2))/2,a) for a in np.linspace(-1.2,1.2,60)]),'中心镂空')
    w.add(U([w.put(holly(),.83,-.45,.24,-70),w.put(holly(),.62,.45,.22,70)]),'冬青叶')
    w.add(U([w.put(circle(),.72,-1,.08),w.put(circle(),.72,1,.08)]),'冬青果')
    w.add(U([w.put(circle(),.58,-.5,.045),w.put(circle(),.86,.5,.045)]),'小果')
    return w

@reg('姜饼人手拉手','六个姜饼人围成一圈手拉手')
def ginger():
    w=Wedge(3)
    P=lambda r,a:w.P(r,a)
    man=U([Point(P(.82,0)).buffer(12),seg(P(.68,0),P(.5,0),12.5),seg(P(.63,0),P(.66,-1.12),6.2),seg(P(.63,0),P(.66,1.12),6.2),seg(P(.5,0),P(.26,-.55),7.5),seg(P(.5,0),P(.26,.55),7.5)])
    w.add(w.outside(lambda a:.25).difference(man),'姜饼人外缘')
    w.add(U([Point(P(.84,-.13)).buffer(1.9),Point(P(.84,.13)).buffer(1.9)]),'眼睛')
    w.add(w.stroke([(.79,-.14),(.775,0),(.79,.14)],.016),'笑脸')
    w.add(U([Point(P(.65,0)).buffer(2.6),Point(P(.55,0)).buffer(2.6)]),'糖扣子')
    w.add(w.stroke([(.63,-.62),(.615,-.5),(.63,-.38)],.016).union(w.stroke([(.63,.62),(.615,.5),(.63,.38)],.016)),'糖霜袖口')
    w.add(w.put(star(6,.45),0,0,.24,30),'糖霜星')
    return w

@reg('烛光星','六支蜡烛朝六个星尖点亮')
def candles():
    w=Wedge(6)
    w.add(starout(w,1,.72,tip_a=-1),'六角星外缘')
    w.add(w.put(box(.1,.3),.46,-1,1),'蜡烛')
    w.add(w.put(drop(),.72,-1,.15),'烛焰')
    w.add(w.arc(.72,-.62,-.3,.016),'烛光')
    w.add(w.put(star(4,.3),.5,1,.16),'小星')
    w.add(w.put(circle(),.34,.2,.045),'雪粒')
    w.add(w.put(circle(),0,0,.12),'圆心')
    return w

@reg('拐杖糖','系着蝴蝶结的拐杖糖和爱心，甜甜的祝福')
def canes():
    w=Wedge(4)
    w.add(w.outside(scallop(.04,3)),'花边外缘')
    w.add(w.stroke([(.36,-.25),(.52,-.12),(.68,.0)],.06,curl=1,curlsize=.1,taper=(False,False),turns=.6),'拐杖糖')
    w.add(w.put(zoo('ribbon'),.66,-1,.24),'蝴蝶结')
    w.add(w.put(heart(),.56,1,.2),'爱心')
    w.add(U([w.put(circle(),.88,.3,.05),w.put(circle(),.36,.6,.045),w.put(circle(),.88,-.5,.04),w.put(circle(),.36,-.75,.04)]),'糖豆')
    w.add(ring(w,heart(),.19,1,.11),'小爱心')
    return w

@reg('平安夜白鸽','衔着橄榄枝的白鸽，愿世界平安')
def doves():
    w=Wedge(3)
    w.add(w.outside(lambda a:1-.07*(1-abs(math.sin(pi*(a+1))))**.8),'云朵外缘')
    w.add(w.put(zoo('dove'),.6,0,.46),'白鸽·平安')
    w.add(both(w,star(4,.3),.8,.16),'夜星')
    w.add(both(w,crescent(.3),.36,.14),'弯月')
    w.add(w.put(star(6,.45),0,0,.22),'星心')
    return w

@reg('伯利恒之星','十六道星芒层层放射')
def bstar():
    w=Wedge(8)
    w.add(starout(w,1,.8),'十六角星外缘')
    w.add(w.put(tri(.07),.6,0,.44),'长芒')
    w.add(w.put(diamond(.4),.62,-1,.2).union(w.put(diamond(.4),.62,1,.2)),'菱星')
    w.add(both(w,tri(.2),.36,.16),'短芒')
    w.add(w.put(circle(),.88,0,.035),'星点')
    w.add(w.put(circle(),0,0,.14),'星心')
    return w

@reg('松树雪花','六棵圣诞树树尖相对，拼成一片大雪花')
def treeflake():
    w=Wedge(3)
    tree=w.put(zoo('xtree'),.56,0,.8,180)
    keep=U([tree.buffer(.4),w.sector(.7,.765,-1.25,1.25),Point(0,0).buffer(17)])
    w.add(w.wedge(1.2,1.25).difference(keep),'树形外缘')
    w.add(U([w.put(circle(),r,a,s) for r,a,s in [(.86,-.2,.06),(.84,.22,.05),(.62,.12,.05),(.6,-.14,.045),(.42,0,.045)]]),'彩球')
    w.add(w.put(star(6,.45),0,0,.2,30),'雪花心')
    return w

if __name__=='__main__':
    L=[]
    for t,m,f in C:
        w=f();L.append((t,w,0))
    sheet(L,'dc.png',4,440)
    for t,w,_ in L:
        dd=w.debug()
        if dd:print(t,dd)
