import json,re
import dz,dx,df,dc
G=[]
for mod,cat,grp in [(dz,'生肖','十二生肖'),(dx,'星座','十二星座'),(df,'花鸟','花鸟吉庆'),(dc,'圣诞','圣诞节')]:
    for t,m,f in getattr(mod,'Z',None) or getattr(mod,'X',None) or getattr(mod,'F',None) or mod.C:
        w=f();G.append(w.export(t,m,cat,grp))
json.dump(G,open('gallery.json','w'),ensure_ascii=False,separators=(',',':'))
s=open('../../index.html').read()
i=s.index('const GALLERY=[');j=s.index('\n',i)
s=s[:i]+'const GALLERY='+json.dumps(G,ensure_ascii=False,separators=(',',':'))+';'+s[j:]
open('../../index.html','w').write(s)
print(len(G),'designs',len(s),'bytes; max els',max(len(d['elements']) for d in G),'max pts',max(len(e['pts']) for d in G for e in d['elements']))
