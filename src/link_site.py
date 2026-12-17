"""Turn the two built pages into a linked site in ../site/."""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B=os.path.join(R,'src','build')
def rep(s,pairs):
    for a,b in pairs:
        assert a in s,('missing',a[:60]);s=s.replace(a,b)
    return s
home=open(os.path.join(B,'home.raw.html')).read()
home=rep(home,[
 ('<a class="logo" href="#">','<a class="logo" href="index.html">'),
 ('<a href="#">Products</a>','<a href="pocket-note.html">Products</a>'),
 ('<a class="btn" href="#">Explore Direction Series','<a class="btn" href="pocket-note.html">Explore Direction Series'),
 ('<a class="pbtn" href="#pocket-notes">','<a class="pbtn" href="pocket-note.html">'),
 ('<a class="hbtn2 hcopy" href="#habit-cheque">','<a class="hbtn2 hcopy" href="#habit">'),
 ('<a href="#">Direction Series</a>','<a href="pocket-note.html">Direction Series</a>'),
 ('<a href="#">Notebooks</a>','<a href="pocket-note.html">Notebooks</a>'),
 # carousel: Pocket Note opens its page when clicked in the centre
 ("{n:'Pocket Note',p:'₹ 149'}","{n:'Pocket Note',p:'₹ 149',u:'pocket-note.html'}"),
 ("d.onclick=()=>{const o=off(i);if(o)go(cur+o)}","d.onclick=()=>{const o=off(i);if(o)go(cur+o);else if(p.u)location.href=p.u}"),
 # intro plays once per visit, not every time you come back to the home page
 ("else play()}","else{let seen=false;try{seen=sessionStorage.getItem('lhIntro')==='1';sessionStorage.setItem('lhIntro','1')}catch(e){}if(seen){setup();render(END+500)}else play()}}"),
])
import re
def meta(h,txt):
    return re.sub(r'(</title>)',r'\1\n<meta name="claude:search" content="'+txt+'">',h,count=1)
home=meta(home,'Home page prototype for Lighthouse, a stationery brand. It opens with a drawn notebook animation, then a hero, a product carousel, a perforated-corner feature and a scroll story for the Habit Cheque. Links through to the Pocket Note product page.')
open(os.path.join(R,'site','index.html'),'w').write(home)
pdp=open(os.path.join(B,'pocket-note.raw.html')).read()
pdp=rep(pdp,[
 ('<a class="logo" href="#">','<a class="logo" href="index.html">'),
 ('<a href="#">Direction Series</a>','<a href="pocket-note.html">Direction Series</a>'),
 ('<a href="#">Notebooks</a>','<a href="pocket-note.html">Notebooks</a>'),
 ('<a class="pair" href="#"><div class="im" style="background-image:var(--i-habit)">','<a class="pair" href="index.html#habit"><div class="im" style="background-image:var(--i-habit)">'),
])
pdp=pdp.replace('<a href="#">Products</a>','<a href="pocket-note.html">Products</a>')
pdp=meta(pdp,'Product page prototype for the Lighthouse Pocket Note, a pocket notebook sold in packs of four. Pick a cover colour and paper pattern, see the photo change, and read features and specs beside photos with dimensions. Links back to the home page.')
open(os.path.join(R,'site','pocket-note.html'),'w').write(pdp)
print('site built:',[ (f,os.path.getsize(os.path.join(R,'site',f))//1024) for f in os.listdir(os.path.join(R,'site'))])
