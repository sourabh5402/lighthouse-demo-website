import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,base64
s=open(ROOT+'/src/home.template.html').read().replace('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/playfair-display@5/600-italic.css">','<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/playfair-display@5/600-italic.css">\n<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/playfair-display@5/500-italic.css">')
head=s[:s.index('</style>')].replace('Lighthouse home v38','Lighthouse product page: Pocket Note v14')
nav=re.search(r'<header class="nav[^"]*">.*?</header>',s,re.S).group(0).replace('class="nav pre"','class="nav"')
banner=re.search(r'<div class="banner[^"]*">.*?</div>',s,re.S).group(0).replace('class="banner pre"','class="banner"')
foot=re.search(r'<footer class="foot">.*?</footer>',s,re.S).group(0)
css='''
body{background:var(--paper)}
.wrap{padding:0 var(--pad)}
.p-hero{height:clamp(380px,62vh,640px);background:var(--i-perf) center 55%/cover no-repeat}
.p-intro{text-align:center;padding:clamp(40px,6vh,64px) var(--pad) clamp(24px,4vh,40px)}
.p-intro .series{font-size:12px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--brown);margin:0 0 14px}
.p-intro h1{font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--deep);font-size:clamp(48px,5vw,84px);line-height:1;margin:0 0 12px}
.p-intro .sub{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:clamp(18px,1.5vw,23px);color:var(--deep);margin:0 0 18px}
.film-link{display:inline-flex;align-items:center;gap:10px;font-size:13px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--brown);text-decoration:none;border-bottom:1px solid currentColor;padding-bottom:3px}
.film-link svg{width:12px;height:12px;fill:currentColor}
.buy{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(32px,5vw,88px);align-items:center;padding:clamp(24px,4vh,48px) var(--pad) clamp(56px,8vh,96px)}
.buy-media{background:#F3ECDC;aspect-ratio:1/1;display:grid;place-items:center;position:relative}
.buy-media img{width:82%;height:auto;filter:drop-shadow(0 14px 22px rgba(120,84,44,.16));transition:opacity .35s}
.buy-media .badge{position:absolute;left:16px;top:16px;background:var(--deep);color:var(--paper);font-size:11px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;padding:7px 10px}
.price{font-family:'Playfair Display',Georgia,serif;font-size:34px;font-weight:600;color:var(--deep);margin:0 0 4px}
.price small{font-family:Poppins,sans-serif;font-size:13px;font-weight:400;color:#7a6346;margin-left:8px}
.opt{margin-top:26px}
.opt h4{margin:0 0 12px;font-size:12px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--deep)}
.opt h4 span{font-weight:400;letter-spacing:.04em;text-transform:none;color:#7a6346;margin-left:6px}
.seg{display:grid;grid-template-columns:1fr 1fr;border:1.5px solid var(--deep)}
.seg button{font:500 14px Poppins,sans-serif;background:none;border:0;padding:14px 12px;color:var(--deep);cursor:pointer;text-align:left;line-height:1.35}
.seg button small{display:block;font-size:12px;font-weight:400;opacity:.7}
.seg button+button{border-left:1.5px solid var(--deep)}
.seg button.on{background:var(--deep);color:var(--paper)}
.swatches{display:flex;gap:12px}
.sw{width:44px;height:44px;border:0;padding:0;cursor:pointer;position:relative;background:#F2EBDD;outline:1.5px solid rgba(74,52,33,.25);outline-offset:3px}
.sw i{position:absolute;left:0;top:0;bottom:0;width:30%}
.sw.on{outline:2px solid var(--deep)}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{font:500 13.5px Poppins,sans-serif;background:none;border:1.5px solid rgba(74,52,33,.35);color:var(--deep);padding:10px 16px;cursor:pointer}
.chip.on{border-color:var(--deep);background:var(--deep);color:var(--paper)}
.fixed-note{font-size:13.5px;color:#7a6346;padding:11px 0}
.includes{margin-top:22px;padding:14px 16px;background:#F3ECDC;font-size:13.5px;color:var(--deep);line-height:1.6}
.includes b{font-weight:600}
.cart-row{display:flex;gap:12px;margin-top:26px;align-items:stretch}
.qty{display:flex;border:1.5px solid var(--deep)}
.qty button{width:42px;background:none;border:0;font-size:18px;color:var(--deep);cursor:pointer}
.qty span{width:36px;display:grid;place-items:center;font-weight:500}
.pw{position:relative;flex:1;--k:22px}
.pw a{display:block;text-align:center;background:var(--deep);color:var(--paper);font-weight:600;font-size:14px;letter-spacing:.16em;text-transform:uppercase;padding:17px 24px;text-decoration:none;clip-path:polygon(0 0,calc(100% - var(--k)) 0,100% var(--k),100% 100%,0 100%)}
.pw .c{position:absolute;top:0;right:0;width:var(--k);height:var(--k);background:var(--deep);border-top-right-radius:8px;clip-path:polygon(0 0,100% 0,100% 100%);transform-origin:0 100%;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.pw .l{position:absolute;top:0;left:calc(100% - var(--k));width:calc(var(--k)*1.414);border-top:2px dashed #E8CF9A;transform-origin:0 0;transform:rotate(45deg) translateY(-1px)}
.pw:hover .c{transform:translate(5px,-5px) rotate(16deg)}
.ship{margin:14px 0 0;font-size:13px;color:#7a6346}
.h2{font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--deep);font-size:clamp(30px,2.6vw,42px);margin:0 0 28px}
.pairs{padding:0 var(--pad) clamp(64px,9vh,110px)}
.pair-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
.pair{text-decoration:none;color:var(--deep)}
.pair .im{aspect-ratio:4/3;background:#F3ECDC center/cover no-repeat;transition:transform .5s}
.pair:hover .im{transform:scale(1.02)}
.pair h5{margin:14px 0 2px;font-size:16px;font-weight:500;color:var(--brown)}
.pair p{margin:0;font-size:14px}
.edit{max-width:720px;margin:0 auto;padding:clamp(40px,6vh,72px) var(--pad) clamp(56px,8vh,90px)}
.edit .kick{font-size:12px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--brown);margin:0 0 12px}
.edit h2{font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--deep);font-size:clamp(36px,3.4vw,56px);line-height:1.05;margin:0 0 26px}
.edit p{font-size:17px;line-height:1.8;color:var(--deep);margin:0 0 20px}
.edit h2+p::first-letter{font-family:'Playfair Display',Georgia,serif;font-size:3.6em;float:left;line-height:.85;margin:6px 10px 0 0;font-weight:600}
.plink{color:var(--brown);text-decoration:none;border-bottom:1.5px dotted var(--brown);cursor:zoom-in}
.plink::after{content:"";display:inline-block;width:12px;height:12px;margin-left:4px;vertical-align:-1px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23977042' stroke-width='2'%3E%3Crect x='3' y='5' width='18' height='14'/%3E%3Ccircle cx='9' cy='10' r='2'/%3E%3Cpath d='M21 16l-5-5-9 8'/%3E%3C/svg%3E") center/contain no-repeat}
.fblock{display:grid;grid-template-columns:1.15fr 1fr;min-height:clamp(420px,62vh,620px)}
.fblock .ph{background:#F3ECDC center/cover no-repeat}
.fblock .tx{display:flex;flex-direction:column;justify-content:center;padding:clamp(32px,5vw,96px) var(--pad) clamp(32px,5vw,96px) clamp(40px,5vw,96px)}
.fblock.rev .ph{order:2}.fblock.rev .tx{padding:clamp(32px,5vw,96px) clamp(40px,5vw,96px) clamp(32px,5vw,96px) var(--pad)}
.fblock:nth-of-type(even){background:#F7F1E2}
.fblock .num{font-size:12px;font-weight:500;letter-spacing:.24em;color:var(--brown);margin:0 0 14px}
.fblock h3{font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--deep);font-size:clamp(30px,2.8vw,46px);line-height:1.08;margin:0 0 16px}
.fblock p{font-size:16px;line-height:1.75;color:var(--deep);margin:0;max-width:30em}
.rv{opacity:0;transform:translateY(22px);transition:opacity .9s cubic-bezier(.2,.8,.2,1),transform .9s cubic-bezier(.2,.8,.2,1)}.rv.in{opacity:1;transform:none}
.film{padding:clamp(64px,9vh,110px) var(--pad)}
.film .frame{position:relative;aspect-ratio:16/9;background:#2B2826 center/cover no-repeat;display:grid;place-items:center}
.film .frame::before{content:"";position:absolute;inset:0;background:rgba(43,40,38,.45)}
.film .play{position:relative;width:84px;height:84px;background:var(--paper);border:0;border-radius:0;display:grid;place-items:center;cursor:pointer;transition:transform .25s}
.film .play:hover{transform:scale(1.06)}
.film .play svg{width:26px;height:26px;fill:var(--deep);margin-left:4px}
.film .cap{position:absolute;left:24px;bottom:20px;color:var(--paper);font-size:12px;letter-spacing:.2em;text-transform:uppercase}
.specs{padding:0 var(--pad) clamp(72px,10vh,120px)}
.specs ol{list-style:none;margin:0;padding:0;columns:2;column-gap:clamp(40px,6vw,110px);counter-reset:s}
.specs li{break-inside:avoid;counter-increment:s;display:grid;grid-template-columns:44px 1fr;gap:6px;padding:16px 0;border-top:1px solid rgba(74,52,33,.18);font-size:15.5px;line-height:1.6;color:var(--deep)}
.specs li::before{content:counter(s,decimal-leading-zero);font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--brown)}
.specs li b{font-weight:600}
.lb{position:fixed;inset:0;z-index:100;background:rgba(33,31,30,.82);display:none;place-items:center;padding:5vh 5vw;cursor:zoom-out}
.lb.open{display:grid}.lb img{max-width:100%;max-height:90vh;box-shadow:0 20px 60px rgba(0,0,0,.4)}
/* ---- v2 layout: info + images left, buy box right ---- */
.pdp{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(340px,1fr);grid-template-areas:"gal buy" "rest buy";column-gap:clamp(40px,5vw,88px);padding:clamp(28px,4vh,48px) var(--pad) clamp(72px,10vh,120px)}
.gal{grid-area:gal;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.rest{grid-area:rest;min-width:0}
.bcol{grid-area:buy}
.bcol .buy-info{position:sticky;top:28px;padding-bottom:8px}
.g{margin:0;background:#F3ECDC center/cover no-repeat;aspect-ratio:4/5;cursor:zoom-in;position:relative}
.g.main{grid-column:1/-1;aspect-ratio:5/4;display:grid;grid-template-columns:100%;place-items:center}
.g.main img{width:80%!important}
.g.main img{width:76%;height:auto;filter:drop-shadow(0 14px 22px rgba(120,84,44,.16))}
.g.wide{grid-column:1/-1;aspect-ratio:16/9}
.g .badge{position:absolute;left:16px;top:16px;background:var(--deep);color:var(--paper);font-size:11px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;padding:7px 10px}
.buy-info .series{font-size:12px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--brown);margin:0 0 12px}
.buy-info h1{font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--deep);font-size:clamp(40px,3.6vw,60px);line-height:1;margin:0 0 12px}
.buy-info .sub{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:clamp(17px,1.3vw,20px);color:var(--deep);margin:0 0 16px}
.buy-info .rule{height:1px;background:rgba(74,52,33,.18);margin:24px 0}
.rest .edit{max-width:none;margin:0;padding:clamp(56px,8vh,88px) 0 0}
.rest .edit p{max-width:36em}
.points{padding-top:clamp(40px,6vh,64px)}
.points ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:28px clamp(28px,3vw,48px)}
.points li{border-top:1px solid rgba(74,52,33,.18);padding-top:16px}
.points .num{font-size:12px;font-weight:500;letter-spacing:.24em;color:var(--brown);margin:0 0 8px}
.points h3{font-family:'Playfair Display',Georgia,serif;font-weight:600;color:var(--deep);font-size:22px;line-height:1.2;margin:0 0 8px}
.points p{font-size:15px;line-height:1.7;color:var(--deep);margin:0}
.rest .film{padding:clamp(56px,8vh,88px) 0 0}
.rest .specs{padding:clamp(56px,8vh,88px) 0 0}
.rest .specs ol{column-gap:clamp(28px,3vw,48px)}

/* ---- responsive ---- */
@media (max-width:1180px){.rest .specs ol{columns:1}}
@media (max-width:900px){
 .pdp{grid-template-columns:minmax(0,1fr);grid-template-areas:"gal" "buy" "rest";padding-top:20px}
 .bcol .buy-info{position:static;padding-top:32px}
 .rest .specs ol{columns:2}
 .pair-grid{gap:16px}
}
@media (max-width:760px){
 .nav{grid-template-columns:auto 1fr auto;grid-template-areas:"crew logo cart" "links links links";row-gap:16px;padding:16px var(--pad) 14px;align-items:center}
 .center{display:contents}
 .crew{grid-area:crew;font-size:0;gap:0;margin:0}
 .logo{grid-area:logo;justify-self:center;font-size:18px}
 .links{grid-area:links;justify-content:center;gap:28px;font-size:11.5px}
 .right{grid-area:cart;margin:0;gap:14px;font-size:11px;letter-spacing:.12em}
 .right a:first-child{font-size:0}.right a:first-child svg{margin:0}.right .sep{display:none}
 .banner{height:auto;padding:9px var(--pad);flex-wrap:wrap;gap:4px 10px;text-align:center}
 .gal{gap:8px}
 .points ol{grid-template-columns:1fr}
 .rest .specs ol{columns:1}
 .seg button{padding:12px 10px;font-size:13.5px}
 .pair-grid{grid-template-columns:1fr 1fr}
 .pair-grid .pair:last-child{grid-column:1/-1}
 .film .play{width:64px;height:64px}
 .foot-top{grid-template-columns:1fr;row-gap:36px}
 .foot-top>div:nth-child(2){display:none}
 .foot-links{grid-template-columns:repeat(3,auto);column-gap:20px;justify-content:space-between}
 .foot-links a{font-size:13px}
 .foot-links ul{gap:14px}
 .foot-horizon{height:100px}
 .foot-horizon svg{left:72%}
 .foot-bottom{position:static;flex-direction:column;align-items:flex-start;gap:18px;padding:8px 0 28px}
 .ftag{text-align:left}
}
/* ---- v3 minimal buy box ---- */
.buy-info .price{font-family:Poppins,sans-serif;font-size:20px;font-weight:500;color:var(--deep);margin:22px 0 0}
.buy-info .price small{font-size:13px;font-weight:400;color:#7a6346;margin-left:10px}
.bimg{margin:22px 0 6px;background:#F3ECDC}
.bimg svg{display:block;width:100%;height:auto}
.bimg figcaption{font-size:11px;color:#9a8466;padding:0 14px 10px;text-align:center}
.orow{display:grid;grid-template-columns:88px 1fr;align-items:center;gap:16px;padding:15px 0;border-bottom:1px solid rgba(74,52,33,.14)}
.price+.orow{border-top:1px solid rgba(74,52,33,.14);margin-top:20px}
.ol{font-size:13px;color:#7a6346}
.ov{display:flex;align-items:center;flex-wrap:wrap;gap:6px 18px}
.tx,.chip{font:400 14px Poppins,sans-serif;background:none;border:0;padding:4px 0;color:#7a6346;cursor:pointer;border-bottom:1px solid transparent;transition:color .2s,border-color .2s}
.tx:hover,.chip:hover{color:var(--deep)}
.tx.on,.chip.on{color:var(--deep);border-bottom-color:var(--deep);background:none}
.chips{display:flex;flex-wrap:wrap;gap:6px 18px}
.chips.all .chip{color:var(--deep);cursor:default;border-bottom-color:transparent}
.swatches{display:flex;gap:10px}
.sw{width:22px;height:22px;display:grid;grid-template-columns:1fr 1fr;overflow:hidden;border:0;padding:0;cursor:pointer;outline:1px solid transparent;outline-offset:3px;transition:outline-color .2s}
.sw.on{outline-color:var(--deep)}
.sw i{position:static;display:block;width:auto}
.swatches.all .sw{cursor:default;outline-color:transparent}
.oval{font-size:12.5px;color:#9a8466;font-style:italic;font-family:'Playfair Display',Georgia,serif}
.inc{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:15px;color:var(--deep);margin:16px 0 0}
.cartrow{display:flex;gap:10px;margin-top:20px}
.cartrow .qty{border:1px solid rgba(74,52,33,.4)}
.cartrow .qty button{width:38px}
.more{border-bottom:1px solid rgba(74,52,33,.14)}
.cartrow+.more{margin-top:22px;border-top:1px solid rgba(74,52,33,.14)}
.more summary{list-style:none;cursor:pointer;font-size:13px;color:var(--deep);padding:13px 0;display:flex;justify-content:space-between}
.more summary::-webkit-details-marker{display:none}
.more summary::after{content:"+";color:#7a6346;font-size:15px}
.more[open] summary::after{content:"−"}
.more p{font-size:13px;line-height:1.7;color:#7a6346;margin:0 0 14px}
@media (max-width:760px){.orow{grid-template-columns:70px 1fr}}
/* ---- v5 ---- */
.gal{display:flex;flex-direction:column;gap:12px}
.gal img{display:block;width:100%;height:auto}
.buy-info .series{text-align:center;margin:0 0 16px}
.bimg{position:relative;margin:0 0 22px;background:#F3ECDC}
.bimg img{display:block;width:100%;height:auto;max-height:38vh;object-fit:cover}
.bimg .badge{position:absolute;left:12px;top:12px;background:var(--deep);color:var(--paper);font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;padding:6px 9px}
.buy-info h1{font-size:clamp(34px,2.8vw,46px);margin:0}
.buy-info .price{margin:10px 0 0}
.price+.orow{border-top:1px solid rgba(74,52,33,.14);margin-top:20px}
@media (max-width:900px){.bimg img{max-height:none}}
/* ---- v6 ---- */
.buy-info{text-align:center}
.buy-info h1{font-family:Poppins,sans-serif;font-weight:500;font-size:20px;letter-spacing:.02em;margin:4px 0 0;color:var(--deep)}
.opt2{margin-top:26px;display:flex;flex-direction:column;align-items:center;gap:12px}
.opt2 .ol{font-size:10.5px;letter-spacing:.24em;text-transform:uppercase;color:#9a8466}
.opt2 .chips{justify-content:center;gap:6px 20px}
.opt2 .swatches{gap:12px}
.cartrow{margin-top:32px}
.info-tabs{display:flex;justify-content:center;gap:28px;margin-top:22px}
.info-tabs button{font:400 12.5px Poppins,sans-serif;color:#7a6346;background:none;border:0;padding:2px 0;cursor:pointer;border-bottom:1px solid transparent}
.info-tabs button:hover,.info-tabs button.on{color:var(--deep);border-bottom-color:var(--deep)}
.info-text{font-size:12.5px;line-height:1.7;color:#7a6346;margin:0 auto;max-width:30em;max-height:0;overflow:hidden;opacity:0;transition:max-height .35s,opacity .35s,margin .35s}
.info-text.open{max-height:80px;opacity:1;margin-top:12px}
.rest .limg{display:block;width:100%;height:auto;margin-top:clamp(56px,8vh,88px)}
.rest .points{padding-top:clamp(48px,7vh,72px)}
.rest .specs{padding-top:clamp(48px,7vh,72px)}
/* ---- v7 type ---- */
.rest .edit h2{font-size:clamp(28px,2.3vw,36px);line-height:1.15;margin:0 0 20px}
.rest .edit p{font-size:16px;line-height:1.8}
.rest .edit h2+p::first-letter{font-size:3.1em}
.rest .h2{font-size:clamp(24px,1.9vw,30px);margin:0 0 22px}
.points li{border-top:0;padding-top:0}
.bcol .buy-info{background:#FBF6E6;border:1px solid rgba(74,52,33,.12);padding:clamp(24px,2.4vw,36px) clamp(22px,2.2vw,34px) clamp(26px,2.4vw,34px)}
.bcol .bimg{background:#F3ECDC}
.pdp{column-gap:clamp(36px,4vw,64px)}
.points h3{font-size:19px}
/* ---- v8 notebook-shaped buy box ---- */
.bcol .buy-info{aspect-ratio:90/140;display:flex;flex-direction:column;justify-content:space-between;border-radius:0 24px 24px 0;padding:clamp(22px,2vw,30px) clamp(22px,2vw,30px) clamp(22px,2vw,28px);box-sizing:border-box}
.bcol .bimg{flex:1 1 0;min-height:170px;margin:0 0 18px;position:relative}
.bcol .bimg img{position:absolute;inset:0;width:100%;height:100%;max-height:none;object-fit:cover}
.bcol .series{margin-bottom:14px}
.bcol .bimg .badge{z-index:2}
.opt2{margin-top:18px}
.cartrow{margin-top:24px}
.info-tabs{margin-top:16px}
.bcol .buy-info>*{flex:none}
.bcol .buy-info>.bimg{flex:1 1 0}
@media (max-width:900px){.bcol .buy-info{aspect-ratio:auto;border-radius:0 24px 24px 0}.bcol .bimg{flex:none;height:300px}.bcol .buy-info>.bimg{flex:none}}
/* ---- v9 fixed-size product image ---- */
.bcol .buy-info>.bimg{flex:none;width:min(100%,calc(42vh*1240/1520));aspect-ratio:1240/1520;min-height:0;height:auto;margin:0 auto 20px;background:#F3ECDC;overflow:hidden}
.bcol .buy-info>.bimg img{position:static;inset:auto;display:block;width:100%;height:100%;max-height:none;object-fit:contain;transition:opacity .16s ease}
@media (max-width:900px){.bcol .buy-info>.bimg{width:min(100%,440px)}}
.bcol .buy-info>.bimg{background:transparent}
/* ---- v11 left column ---- */
.rest .edit h2,.rest .h2{font-family:Poppins,sans-serif;font-weight:700;letter-spacing:-.01em;color:var(--deep)}
.rest .edit h2{font-size:clamp(22px,1.8vw,28px);line-height:1.25;margin:0 0 14px}
.rest .h2{font-size:clamp(20px,1.6vw,24px);margin:0 0 18px}
.rest .edit.intro{padding-top:clamp(40px,6vh,64px)}
.rest .edit.intro p{font-family:'Playfair Display',Georgia,serif;font-size:17px;line-height:1.7;max-width:34em;margin:0}
.rest .edit.intro p::first-letter{all:unset}
.pair2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:clamp(40px,6vh,64px)}
.zoom{margin:0;cursor:zoom-in;outline:none}
.zoom img{display:block;width:100%;aspect-ratio:1/1;object-fit:cover}
.zoom:focus-visible{outline:2px solid var(--brown);outline-offset:3px}
.zoom figcaption{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-size:14px;color:#7a6346;margin-top:8px}
.dimwrap{position:relative;overflow:hidden;aspect-ratio:1/1}
.dimwrap img{position:absolute;inset:0;height:100%;aspect-ratio:auto;object-fit:cover}
.dimov{position:absolute;left:50%;top:0;height:100%;width:auto;aspect-ratio:1000/853;transform:translateX(-50%);filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.45))}
.dimwrap img{left:50%;width:auto;transform:translateX(-50%)}
.dimov text{font:600 36px Caveat,'Comic Sans MS',cursive}
.rest .specs li{font-family:'Playfair Display',Georgia,serif;font-size:16px;border-top:1px solid rgba(74,52,33,.14)}
.rest .specs li b{font-family:'Playfair Display',Georgia,serif;font-weight:700}
.rest .specs li::before{font-family:Poppins,sans-serif;font-weight:600;font-size:13px;padding-top:3px}
.lbx{position:fixed;inset:0;z-index:100;background:rgba(33,31,30,.86);display:none;align-items:center;justify-content:center;padding:4vh 4vw;cursor:zoom-out}
.lbx.on{display:flex}
.lbx-in{max-width:min(92vw,1200px);max-height:88vh;width:100%;display:flex;justify-content:center}
.lbx-in>img{max-width:100%;max-height:88vh;object-fit:contain;aspect-ratio:auto;width:auto;height:auto}
.lbx-in>.dimwrap{aspect-ratio:1000/853;width:min(92vw,calc(88vh*1000/853));height:auto}
.lbx-in>.dimwrap img{position:absolute;inset:0;left:0;transform:none;width:100%;height:100%;object-fit:contain}
.lbx-in>.dimwrap .dimov{left:0;transform:none;width:100%;height:100%}
.lbx-x{position:absolute;top:18px;right:24px;background:none;border:0;color:#FFFEF0;font:300 40px/1 Poppins,sans-serif;cursor:pointer}
@media (max-width:760px){.rest .specs ol{columns:1}}
/* ---- v12 ---- */
:root{--rr:18px}
.gal img,.zoom img,.dimwrap,.rest .film .frame,.pair .im,.lbx-in>img,.lbx-in>.dimwrap{border-radius:0 var(--rr) var(--rr) 0}
.dimwrap img{border-radius:0}
.dimov .dlab rect{fill:#FFFEF0;stroke:none}
.dimov .dlab text{fill:#4A3421;stroke:none;font:600 30px Poppins,sans-serif;letter-spacing:.04em}
.rest .edit h2,.rest .h2{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-style:italic;letter-spacing:0}
.rest .edit h2{font-size:clamp(24px,2vw,30px)}
.rest .h2{font-size:clamp(22px,1.8vw,27px)}
/* features: original one-line layout, new type only */
.rest .specs li::before{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-weight:600;font-size:16px;color:var(--brown);padding-top:0}
.rest .specs li{font-family:'Playfair Display',Georgia,serif;font-size:16px;line-height:1.6}
.rest .specs li b{font-family:Poppins,sans-serif;font-weight:500;font-size:14px;color:var(--deep)}
/* headings: medium Poppins, key words in Playfair bold italic */
.rest .edit h2,.rest .h2{font-family:Poppins,sans-serif;font-weight:500;font-style:normal;letter-spacing:-.01em;line-height:1.2}
.rest .edit h2 em,.rest .h2 em{font-family:'Playfair Display',Georgia,serif;font-weight:700;font-style:italic;letter-spacing:0;font-size:1.08em}
.rest .edit h2{font-size:clamp(24px,2vw,30px);max-width:15em}
/* ---- v14 ---- */
.rest .specs ol{columns:1!important}
.rest .edit h2,.rest .h2{font-weight:500}
.rest .edit h2 em,.rest .h2 em{font-weight:500;font-size:1.14em;letter-spacing:-.005em}
.dimov{aspect-ratio:var(--ar,1000/853)}
.lbx-in>.dimwrap{aspect-ratio:var(--ar,1000/853);width:min(92vw,calc(88vh*var(--arn,1.1723)))}
.dimov .hand text{font:500 80px Caveat,'Comic Sans MS',cursive;fill:#4A3421}
.dimov .hand path{stroke:#4A3421;stroke-width:4.5;stroke-linecap:round;stroke-linejoin:round}
.zoom .dimwrap .dimov{filter:none}
.zoom .dimwrap[style*="853"] .dimov,.lbx-in>.dimwrap[style*="853"] .dimov{filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.45))}
</style>'''
lh='<svg class="lhm" viewBox="0 0 24 30" aria-hidden="true"><path d="M1 12h22M7 12l3-7h4l3 7M7 12L5 30M17 12l2 18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></svg>'
specs=[('Corner perforation','a tear-off corner on every page, so the notebook opens where you left off'),('Size','90 × 140 mm, made to fit a back pocket'),('Pages','48 pages, 24 sheets'),('Rulings','dot grid, grid, ruled (5 mm) or blank'),('Paper','100 gsm acid-free cream that takes fountain pens and fineliners without bleeding'),('Cover','300 gsm textured cream board'),('Spine','cloth tape in maroon, green, black or kraft'),('Corners','rounded, 4 mm radius'),('Binding','sewn and taped, opens flat'),('Designed','in-house at Lighthouse'),('Made in','India'),('SKU','LH-PN-04 (pack of 4)')]
spec_html=''.join(f'<li><span><b>{a}:</b> {b}</span></li>' for a,b in specs)
blocks=[('01','Corner Perforation','A perforated corner on every page. Tear it off to mark where you are, and your notebook always opens to the right place.','perf',False),
 ('02','Four rulings, one size','Dot grid for sketches, grid for plans, ruled for writing, blank for everything else. Pick one, or carry all four.','feat',True),
 ('03','Paper that takes ink','100 gsm cream paper that handles fountain pens and fineliners without bleeding through to the next page.','habit',False),
 ('04','Made to be carried','Rounded corners, a cloth-taped spine and a size that disappears into a pocket, so it goes wherever you do.','fan',True)]
bh='';_x=(f'''<section class="fblock{' rev' if r else ''}"><div class="ph" style="background-image:var(--i-{img})"></div><div class="tx rv"><p class="num">{n}</p><h3>{t}</h3><p>{d}</p></div></section>''' for n,t,d,img,r in blocks)
body=f'''<body>
{nav}
{banner}
<main class="pdp">
 <div class="gal"><img data-key="perf" src="" alt="Perforated corners of the Pocket Note"></div>

 <aside class="bcol"><div class="buy-info" id="buy">
  <p class="series">Direction Series</p>
  <figure class="bimg"><span class="badge">Pack of 4</span><img id="pimg" width="1240" height="1520" src="" alt="Lighthouse Pocket Note"></figure>
  <h1>Pocket Note</h1>
  <div class="opt2"><span class="ol">Colour</span><div class="swatches" id="sws"></div></div>
  <div class="opt2"><span class="ol">Pattern</span><div class="chips" id="chips"></div></div>
  <div class="cartrow"><div class="qty"><button id="qm" aria-label="Less">−</button><span id="qv">1</span><button id="qp" aria-label="More">+</button></div>
   <div class="pw"><a href="#" id="addBtn">Add to Cargo · ₹549</a><i class="c"></i><i class="l"></i></div></div>
  <nav class="info-tabs"><button data-t="0">Shipping</button><button data-t="1">Details</button><button data-t="2">Returns</button></nav>
  <p class="info-text" id="infoText"></p>
 </div></aside>

 <div class="rest">
  <article class="edit intro">
   <h2>Small enough to <em>carry.</em><br>Smart enough to <em>remember.</em></h2>
   <p>A pocket notebook with a perforated corner on every page. Tear it off and the notebook opens straight to where you left off. Four cloth-taped spines, four rulings and cream paper, designed in our own studio.</p>
  </article>
  <div class="pair2">
   <figure class="zoom" tabindex="0" aria-label="Open the back cover photo"><div class="dimwrap" style="--ar:1500/1298;--arn:1.1556"><img data-key="back" src="" alt="Pocket Notes from the back, kraft cover with Lighthouse mark"><svg class="dimov" viewBox="0 0 1500 1298" aria-hidden="true"><g class="hand"><text x="1050" y="118" text-anchor="middle">fits in your pocket</text><text x="1050" y="196" text-anchor="middle">&amp; wrist</text><path d="M1150 222 C1215 262 1240 330 1222 392" fill="none"/><path d="M1194 362 L1220 397 L1250 368" fill="none"/></g></svg></div></figure>
   <figure class="zoom" tabindex="0" aria-label="Open the dimensions photo"><div class="dimwrap" style="--ar:1000/853;--arn:1.1723"><img data-key="dims" src="" alt="Pocket Note on a cutting mat with its dimensions drawn on"><svg class="dimov" viewBox="0 0 1000 853" aria-hidden="true"><g class="dln" fill="none" stroke="#FFFEF0" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M77.9 312.3 Q259.3 245.3 442.2 182.3"/><path d="M83.6 310.3 L98.5 311.5"/><path d="M83.6 310.3 L94.4 300.0"/><path d="M436.6 184.3 L421.6 183.2"/><path d="M436.6 184.3 L425.7 194.7"/><path d="M93.6 338.6 L80.2 300.9" stroke-dasharray="3 5"/><path d="M446.6 212.6 L433.2 174.9" stroke-dasharray="3 5"/><g class="dlab" transform="translate(260.1 247.3) rotate(-19.6)"><rect x="-69.5" y="-24.0" width="139" height="48" rx="3"/><text x="0" y="1" text-anchor="middle" dominant-baseline="middle">90 mm</text></g><path d="M61.9 368.1 Q221.3 566.4 377.3 767.5"/><path d="M65.6 372.8 L69.3 387.3"/><path d="M65.6 372.8 L78.9 379.7"/><path d="M373.6 762.8 L369.9 748.3"/><path d="M373.6 762.8 L360.3 755.8"/><path d="M89.2 354.2 L57.8 379.0" stroke-dasharray="3 5"/><path d="M397.2 744.2 L365.8 769.0" stroke-dasharray="3 5"/><g class="dlab" transform="translate(219.6 567.8) rotate(51.7)"><rect x="-80.0" y="-24.0" width="160" height="48" rx="3"/><text x="0" y="1" text-anchor="middle" dominant-baseline="middle">140 mm</text></g></g></svg></div></figure>
  </div>
  <section class="specs"><h2 class="h2">Features &amp; <em>specs</em></h2><ol>{spec_html}</ol></section>
  <section class="film" id="film"><div class="frame" style="background-image:var(--i-feat)"><button class="play" aria-label="Play film (placeholder)"><svg viewBox="0 0 24 24"><path d="M5 3l16 9-16 9z"/></svg></button><span class="cap">Film coming soon</span></div></section>
 </div>
</main>

<section class="pairs"><h2 class="h2">Pairs well with</h2><div class="pair-grid">
  <a class="pair" href="#"><div class="im" style="background-image:var(--i-habit)"></div><h5>Habit Cheque</h5><p>₹199</p></a>
  <a class="pair" href="#"><div class="im" style="background-image:var(--i-feat)"></div><h5>A5 Notebook</h5><p>₹239</p></a>
  <a class="pair" href="#"><div class="im" style="background-image:var(--i-bar)"></div><h5>Productivity Kit</h5><p>₹899</p></a>
</div></section>
<div class="lbx" id="lbx" role="dialog" aria-modal="true" aria-label="Photo"><button class="lbx-x" aria-label="Close">×</button><div class="lbx-in" id="lbxIn"></div></div>
{foot}
<script>
(function(){{
const IM=__IMAP__;Object.entries(IM).forEach(([k,v])=>document.documentElement.style.setProperty('--i-'+k,`url(${{v}})`));document.querySelectorAll('[data-key]').forEach(e=>e.src=IM[e.dataset.key]);
const COL=[['Maroon','#623232'],['Green','#3D524A'],['Black','#211F1E'],['Kraft','#A37A4C']],RUL=['Dot grid','Grid','Ruled','Blank'],AS=4;
let col=AS,rul=0,q=1;const pimg=document.getElementById('pimg'),ALT=['Maroon','Green','Black','Kraft'];
function swapImg(){{const k=col===AS?'as':'c'+col;if(pimg.dataset.k===k)return;const first=!pimg.dataset.k;pimg.dataset.k=k;pimg.alt=col===AS?'Four Lighthouse Pocket Notes in maroon, green, black and kraft':ALT[col]+' Lighthouse Pocket Note';if(first){{pimg.src=IM[k];return}}pimg.style.opacity=0;setTimeout(()=>{{pimg.src=IM[k];pimg.style.opacity=1}},140)}}
const PRICE=549;
const sws=document.getElementById('sws'),chips=document.getElementById('chips');
[...COL,['Assorted','']].forEach((c,i)=>{{const b=document.createElement('button');b.className='sw';b.title=c[0];if(i<AS)b.style.background=c[1];else b.innerHTML=COL.map(k=>`<i style="background:${{k[1]}}"></i>`).join('');b.onclick=()=>{{col=i;upd()}};sws.appendChild(b)}});
[...RUL,'Assorted'].forEach((r,i)=>{{const b=document.createElement('button');b.className='chip';b.textContent=r;b.onclick=()=>{{rul=i;upd()}};chips.appendChild(b)}});
document.getElementById('qm').onclick=()=>{{q=Math.max(1,q-1);upd()}};document.getElementById('qp').onclick=()=>{{q=Math.min(20,q+1);upd()}};
function upd(){{
  swapImg();
  [...sws.children].forEach((b,i)=>b.classList.toggle('on',i===col));[...chips.children].forEach((b,i)=>b.classList.toggle('on',i===rul));
  document.getElementById('qv').textContent=q;document.getElementById('addBtn').textContent=`Add to Cargo · ₹${{(PRICE*q).toLocaleString('en-IN')}}`}}
upd();
const lbx=document.getElementById('lbx'),lbxIn=document.getElementById('lbxIn');
function openLb(f){{lbxIn.innerHTML='';const src=f.querySelector('.dimwrap')||f.querySelector('img');lbxIn.appendChild(src.cloneNode(true));lbx.classList.add('on');document.body.style.overflow='hidden'}}
function closeLb(){{lbx.classList.remove('on');document.body.style.overflow=''}}
document.querySelectorAll('.zoom').forEach(f=>{{f.onclick=()=>openLb(f);f.onkeydown=e=>{{if(e.key==='Enter')openLb(f)}}}});
lbx.onclick=e=>{{if(e.target===lbx||e.target.classList.contains('lbx-x'))closeLb()}};document.addEventListener('keydown',e=>{{if(e.key==='Escape')closeLb()}});
const INFO=['Free shipping on orders above ₹999. Ships in 2–3 working days across India.','90 × 140 mm · 48 pages · 100 gsm cream paper · cloth-taped spine · perforated corner on every page.','Unused notebooks can be exchanged within 7 days. Placeholder policy text.'];
const it=document.getElementById('infoText');document.querySelectorAll('.info-tabs button').forEach(b=>b.onclick=()=>{{const on=b.classList.contains('on');document.querySelectorAll('.info-tabs button').forEach(x=>x.classList.remove('on'));if(!on){{b.classList.add('on');it.textContent=INFO[+b.dataset.t];it.classList.add('open')}}else it.classList.remove('open')}});
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.25}});document.querySelectorAll('.rv').forEach(el=>io.observe(el));
document.querySelector('.film .play').onclick=()=>alert('Film placeholder: your video goes here.');
}})();
</script>
</body></html>'''
html=head+css+'\n</head>\n'+body
d=lambda p,m='webp':f'data:image/{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
imgs={'__PERF__':d(ROOT+'/assets/photos/perf2.jpg','jpeg'),'__FEAT__':d(ROOT+'/assets/photos/feature.jpg','jpeg'),'__HABIT__':d(ROOT+'/assets/photos/habit.jpg','jpeg'),'__BAR__':d(ROOT+'/assets/photos/bar3.jpg','jpeg'),'__FAN__':d(ROOT+'/assets/product/fan.webp'),'__C0__':d(ROOT+'/assets/product/maroon.webp'),'__C1__':d(ROOT+'/assets/product/green.webp'),'__C2__':d(ROOT+'/assets/product/black.webp'),'__C3__':d(ROOT+'/assets/product/kraft.webp'),'__AS__':d(ROOT+'/assets/product/assorted.webp'),'__DIMS__':d(ROOT+'/assets/photos/dims.jpg','jpeg'),'__BACK__':d(ROOT+'/assets/photos/back.jpg','jpeg')}
# repeated images: define once as CSS vars is complex; just substitute (preview only)
import json
html=html.replace('__IMAP__',json.dumps({k.strip('_').lower().replace('perf','perf'):v for k,v in imgs.items()}))
open(ROOT+'/src/build/pocket-note.raw.html','w').write(html)
import os;print(os.path.getsize(ROOT+'/src/build/pocket-note.raw.html')//1024,'KB')
