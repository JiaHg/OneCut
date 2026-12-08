from kit import *
from dz import scallop,ring,at,both,U
F=[]
def reg(title,meaning,cat='花鸟'):
    def deco(f):
        F.append((title,meaning,f));return f
    return deco

@reg('喜上眉梢','喜鹊登上梅枝，喜事临门')
def magpie():
    w=Wedge(3)
    w.add(w.outside(scallop(.035,3)),'花边外缘')
    w.add(w.stroke([(.4,-1.06),(.52,-.55),(.6,-.05),(.72,.45),(.8,.7)],.03,taper=(False,True)),'梅枝')
    w.add(w.stroke([(.56,-.3),(.44,.1),(.4,.45)],.018,taper=(False,True)),'细枝')
    w.add(w.put(zoo('bird'),.77,-.2,.27),'喜鹊·报喜')
    w.add(U([w.put(plum(),.88,.62,.15),w.put(plum(),.36,.66,.14),w.put(plum(),.6,.5,.11)]),'梅花·报春')
    w.add(U([w.put(circle(),.5,-.82,.05),w.put(circle(),.7,.05,.045),w.put(circle(),.9,.28,.04)]),'花苞')
    w.add(w.put(plum(),0,0,.24),'梅花·花心')
    return w

@reg('花开富贵','牡丹层层盛放，富贵满堂')
def peony():
    w=Wedge(6)
    w.add(w.outside(lambda a:1-.16*abs(a)**1.6),'花瓣外缘')
    w.add(w.put(leaf(.2),.8,0,.26),'瓣脉')
    w.add(both(w,petal(),.62,.3),'花瓣·中层')
    w.add(w.put(petal(),.41,0,.22),'花瓣·内层')
    w.add(both(w,petal(),.23,.14),'花蕊')
    w.add(w.put(circle(),0,0,.1),'花心')
    return w

@reg('莲年有鱼','鱼戏莲间，连年有余')
def lotusfish():
    w=Wedge(4)
    w.add(w.outside(lambda a:1-.12*abs(a)**1.5),'莲瓣外缘')
    w.add(w.put(zoo('fish2'),.66,.0,.4,72),'鱼·有余')
    w.add(w.put(zoo('lotusf'),.33,-1,.26),'莲花')
    w.add(w.put(circle(),.36,1,.09).union(w.put(circle(),.5,1,.06)),'水泡')
    w.add(w.arc(.9,-.5,.5,.016),'水纹')
    w.add(w.put(circle(),0,0,.1),'莲心')
    return w

@reg('蝶恋花','蝶舞花间，情意绵绵')
def butterfly():
    w=Wedge(4)
    w.add(w.outside(scallop(.055,1)),'连弧外缘')
    w.add(w.put(zoo('butterfly'),.68,-1,.42),'蝴蝶')
    w.add(w.put(zoo('sakura'),.6,1,.3),'花')
    w.add(w.stroke([(.44,.95),(.36,.4),(.34,-.1)],.02,curl=-1,curlsize=.05,taper=(False,True)),'花藤')
    w.add(w.put(leaf(.26),.44,.3,.12,60),'叶')
    w.add(ring(w,petal(),.17,1,.15),'花瓣')
    w.add(w.put(circle(),0,0,.07),'花心')
    return w

@reg('鹿鸣呦呦','花窗里小鹿回首，福禄平安')
def deer():
    w=Wedge(3)
    w.add(w.outside(scallop(.05,1)),'连弧外缘')
    w.add(ring(w,crescent(.34),.92,3,.07),'月牙纹')
    win=w.put(petal(),.62,0,.58).difference(w.sector(.2,.435,-1,1))
    fig,eye=w.figure('deer',.6,0,.38,eye=False)
    w.add(w.yang(win,fig,None,grow=.9),'花窗·小鹿')
    w.add(both(w,zoo('maple'),.7,.24),'枫叶')
    w.add(both(w,drop(),.36,.12),'露珠')
    w.add(w.put(plum(),0,0,.22),'花心')
    return w

def pine():
    return U([affinity.rotate(affinity.translate(tri(.09),0,-.5),ang,origin=(0,0)) for ang in range(-75,76,25)])
@reg('松鹤延年','仙鹤立松间，福寿绵长')
def crane():
    w=Wedge(3)
    w.add(w.outside(lambda a:1-.07*(1-abs(math.sin(pi*(a+1))))**.8),'云头外缘')
    w.add(w.put(zoo('crane'),.6,.1,.5),'仙鹤·长寿')
    w.add(w.put(pine(),.56,-1,.26).union(w.put(pine(),.3,1,.2)),'松针·长青')
    w.add(w.put(cloud(),.8,-.62,.16),'祥云')
    w.add(w.put(circle(),0,0,.16),'红日')
    return w

@reg('福在眼前','蝙蝠衔铜钱，福气就在眼前')
def bat():
    w=Wedge(4)
    w.add(w.outside(scallop(.045,2)),'花边外缘')
    w.add(w.put(zoo('bat2'),.7,-1,.44),'蝙蝠·福')
    w.add(w.put(coin(.8),.56,1,.26),'铜钱·眼前')
    w.add(w.put(cloud(),.86,.55,.13),'云纹')
    w.add(at(w,tri(.3),.3,[-.6,-.2,.2,.6],.06),'锯齿纹')
    w.add(w.sector(.1,.17,-.6,.6),'钱纹')
    w.add(w.put(circle(),0,0,.08),'钱眼')
    return w

@reg('福禄绵长','葫芦挂满藤蔓，福禄绵绵不断')
def gourdvine():
    w=Wedge(6)
    w.add(w.outside(scallop(.05,1)),'连弧外缘')
    w.add(w.put(gourd(),.62,-1,.34),'葫芦·福禄')
    w.add(w.stroke([(.86,-.7),(.84,-.1),(.7,.5)],.022,curl=1,curlsize=.06,taper=(True,True)),'藤蔓')
    w.add(w.put(leaf(.3),.42,.4,.16,-30),'藤叶')
    w.add(w.put(drop(),.2,1,.12),'水滴')
    return w

@reg('柳岸春风','柳条垂垂，春回大地')
def willow():
    w=Wedge(6)
    w.add(w.outside(lambda a:1-.06*abs(a)),'尖瓣外缘')
    w.add(w.sector(.3,.88,-.045,.045),'柳条')
    lv=[]
    for i,r in enumerate(np.arange(.4,.86,.15)):
        s_=.1+.09*r
        lv+=[w.put(leaf(.24),r+.03,-.14-.16*r/.6,s_,-38),w.put(leaf(.24),r+.03,.14+.16*r/.6,s_,38)]
    w.add(U(lv),'柳叶·新芽')
    w.add(both(w,plum(),.6,.13),'桃花')
    w.add(both(w,circle(),.82,.06),'花苞')
    w.add(w.put(circle(),0,0,.12),'圆心')
    return w

@reg('冰裂窗花','冰裂纹层层错开，瑞雪兆丰年')
def lattice():
    w=Wedge(6);c=.965
    w.add(w.outside(lambda a:c/math.cos(a*w.h)),'十二角外缘')
    w.add(w.sector(.815,.92,-.66,.66),'冰格·外')
    w.add(w.sector(.61,.74,-1.2,-.24).union(w.sector(.61,.74,.24,1.2)),'冰格·二')
    w.add(w.sector(.41,.535,-.6,.6),'冰格·三')
    w.add(w.sector(.23,.335,-1.2,-.36).union(w.sector(.23,.335,.36,1.2)),'冰格·四')
    w.add(w.put(star(6,.5),0,0,.24,30),'冰花')
    return w

def lantern():
    b=zoo('lantern')
    ribs=U([poly([(x-.035,-.7),(x+.035,-.7),(x+.035,.7),(x-.035,.7)]) for x in (-.14,.14)])
    return b.difference(ribs)
@reg('灯笼高照','四盏红灯笼高高挂，红红火火')
def lanterns():
    w=Wedge(4)
    w.add(w.outside(scallop(.035,3)),'花边外缘')
    w.add(w.put(lantern(),.62,-1,.36),'灯笼')
    w.add(w.sector(.84,.93,-1.2,-.975),'挂绳')
    w.add(w.put(drop(),.36,-1,.13,180),'灯穗')
    w.add(w.put(star(4,.3),.62,1,.22),'灯花')
    w.add(U([w.put(circle(),.8,.5,.05),w.put(circle(),.44,.55,.05)]),'火星')
    w.add(w.put(star(8,.45),0,0,.26),'灯心')
    return w

@reg('竹报平安','月洞窗里翠竹挺立，平安长青')
def bamboo():
    w=Wedge(4)
    w.add(w.arc(.9,-.86,.86,.02),'月洞窗框')
    for r1,r2 in [(.2,.36),(.39,.57),(.6,.8)]:
        w.add(w.sector(r1,r2,-1.2,-1+3.2/(((r1+r2)/2)*R*w.h)),'竹节')
    w.add(U([w.put(leaf(.16),.7,-.5,.24,-58),w.put(leaf(.16),.6,-.42,.22,-88),w.put(leaf(.16),.78,-.66,.17,-30)]),'竹叶')
    w.add(U([w.put(leaf(.16),.46,.5,.2,62),w.put(leaf(.16),.38,.42,.17,95),w.put(leaf(.16),.54,.66,.15,30)]),'竹叶')
    w.add(w.put(plum(),.72,.62,.14),'梅花')
    w.add(w.put(circle(),.3,1,.08),'露珠')
    return w

if __name__=='__main__':
    L=[]
    for t,m,f in F:
        w=f();L.append((t,w,0))
    sheet(L,'df.png',4,440)
    for t,w,_ in L:
        dd=w.debug()
        if dd:print(t,dd)
