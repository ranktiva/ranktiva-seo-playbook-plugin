# report-design.md: the monthly report's design
### Ranktiva SEO Playbook — Report design
### Version: Base v1.1.0

> **Who this is for.** Claude reads this in SOP-7 STEP 13 when it builds the client report. It holds the
> stylesheet, the building blocks and the chart rules. Your agency's colors, logo and name come from the agency file.

Text in [square brackets] is an example or a note: replace it, and leave no bracket in the finished report.
Every section title from STEP 12 goes in the small line (`topic`), and its finding line is the big heading.
Put every search term, page title and business name inside `<bdi>`. When it holds Hebrew or Arabic letters and the report
runs left to right, write `<bdi dir="rtl">`. Put a phone number in `<span class="nb" dir="ltr">`.

## Stylesheet

Copy this block unchanged, then set `--brand` and `--accent`.

```css
:root{
  --brand:#1d4ed8;            /* agency main color */
  --accent:#14b8a6;           /* agency second color, or the same as --brand */
  --on-brand:#ffffff;         /* text on the brand color: white or #0d1526 */
  --brand-ink:color-mix(in srgb,var(--brand) 82%,#0b1220);
  --deep:color-mix(in srgb,var(--brand) 24%,#070b14);
  --wash:color-mix(in srgb,var(--brand) 7%,#ffffff);
  --page:#f4f6f9;--card:#ffffff;--ink:#141c2b;--soft:#566176;--line:#e0e5ec;
  --good:#0b7a55;--good-bg:#e3f5ee;--bad:#b4232f;--bad-bg:#fcebec;--warn:#8a5a00;--warn-bg:#fdf3dd;
  --head:"Segoe UI Variable Display","SF Pro Display",-apple-system,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;
  --text:"Segoe UI Variable Text","SF Pro Text",-apple-system,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font:16px/1.6 var(--text);color:var(--ink);background:var(--page);font-variant-numeric:tabular-nums}
h1,h2,h3,.big{font-family:var(--head);text-wrap:balance}
.wrap{max-width:1120px;margin:0 auto;padding:0 32px}
.progress{position:fixed;inset:0 0 auto 0;height:4px;background:var(--accent);transform-origin:left;transform:scaleX(0);z-index:9}
/* cover */
.cover{background:radial-gradient(900px 620px at 88% 8%,color-mix(in srgb,var(--accent) 42%,transparent),transparent 70%),radial-gradient(1000px 760px at 0% 100%,color-mix(in srgb,var(--brand) 62%,transparent),transparent 72%),var(--deep);color:#fff}
.cover .wrap{min-height:min(100vh,900px);display:flex;flex-direction:column}
.ctop{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:30px 0;font-weight:600}
.agency{font:700 20px/1.2 var(--head)}.agency img{display:block;max-height:46px;width:auto}
.cmain{flex:1;display:grid;grid-template-columns:1.35fr 1fr;gap:56px;align-items:center;padding:36px 0 52px}
.cover h1{font-size:clamp(46px,7.2vw,92px);line-height:.98;letter-spacing:-.035em;font-weight:700}
.cover .what{font-size:20px;margin-bottom:20px;color:rgba(255,255,255,.82)}
.cover .meta{margin-top:26px;font-size:18px;color:rgba(255,255,255,.82)}
.verdict{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:22px;padding:26px 28px}
.verdict svg{display:block;width:100%;max-width:300px;margin:0 auto}
.verdict .state{font:700 26px/1.2 var(--head);text-align:center;margin:2px 0 14px}
.verdict dl{display:grid;gap:10px}.verdict dl div{display:grid;grid-template-columns:74px 1fr;gap:12px;font-size:15px;line-height:1.45}
.verdict dt{font-weight:700}.verdict dd{color:rgba(255,255,255,.88)}
.band{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid rgba(255,255,255,.2)}
.band>div{padding:20px 18px 24px;border-inline-start:1px solid rgba(255,255,255,.14)}
.band>div:first-child{border:0;padding-inline-start:0}
.band .name{font-size:14px;color:rgba(255,255,255,.8);min-height:2.8em;line-height:1.4}
.band .big{font-size:34px;font-weight:700;line-height:1.15;letter-spacing:-.02em}
.band .chg{font-size:14px;margin-top:2px;color:rgba(255,255,255,.88)}
.band svg{display:block;width:100%;height:36px;margin-top:10px}
/* navigation */
.nav{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav .wrap{max-width:1280px;display:flex;justify-content:safe center;gap:2px;overflow-x:auto;scrollbar-width:none}
.nav a{padding:15px 10px;font-size:14px;font-weight:600;color:var(--soft);text-decoration:none;white-space:nowrap}
.nav a:hover,.nav a:focus-visible{color:var(--brand-ink);box-shadow:inset 0 -3px var(--brand)}
/* sections: the heading carries the finding */
.sec{padding:68px 0 8px;scroll-margin-top:44px}
.topic{color:var(--brand-ink);font-weight:700;font-size:15px;margin-bottom:8px}
.sec h2{font-size:clamp(27px,3.4vw,40px);line-height:1.12;letter-spacing:-.022em;max-width:24em;margin-bottom:14px}
.sec h3{font-size:19px;line-height:1.3;margin:30px 0 12px}
.lead{font-size:18px;max-width:44em;margin-bottom:22px}
.sec p{max-width:46em}.small{font-size:14px;color:var(--soft)}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px 26px;margin:16px 0}
.card>h3:first-child{margin-top:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:16px 0}
.three .hb{grid-template-columns:1fr 1fr 44px;gap:10px}.two>.card{margin:0;min-width:0}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:16px 0}.three>.card{margin:0}
/* summary */
.sum.g h3{color:var(--good)}.sum.b h3{color:var(--bad)}.sum.n h3{color:var(--brand-ink)}
.sum h3{margin:0 0 8px}th.r+th:not(.r),td.r+td:not(.r){padding-inline-start:28px}
.sum .big{font-size:38px;font-weight:700;line-height:1.1;letter-spacing:-.02em;margin-bottom:8px}
/* figures */
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:20px;margin:16px 0}
.fig{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.fig .name{font-size:15px;color:var(--soft)}.fig .big{font-size:38px;font-weight:700;line-height:1.2;letter-spacing:-.02em}
.fig .from{font-size:14px;color:var(--soft);margin-top:4px}
.chg.up,.chg.down,.chg.flat{display:inline-block;font-weight:700;font-size:14px;border-radius:6px;padding:1px 7px;white-space:nowrap}
.chg.up{color:var(--good);background:var(--good-bg)}.chg.down{color:var(--bad);background:var(--bad-bg)}.chg.flat{color:var(--soft);background:#edf0f4}
/* tables */
.tw{overflow-x:auto}.phone{display:none}
table{width:100%;border-collapse:collapse;font-size:15px}
th{font-size:14px;font-weight:600;color:var(--soft);text-align:start;padding:10px 14px 10px 0;border-bottom:2px solid var(--line);vertical-align:bottom}
td{padding:11px 14px 11px 0;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}.r{text-align:end}th.r,td.r{padding:11px 0 11px 14px}
tr.now td{background:var(--wash);font-weight:700}tr.now td:first-child{padding-inline-start:10px;border-radius:8px 0 0 8px}tr.now td:last-child{padding-inline-end:10px;border-radius:0 8px 8px 0}
.path{overflow-wrap:break-word}
/* charts */
.chart{display:block;width:100%;height:auto;direction:ltr;font-family:var(--text)}
.chart text{font-size:13px;fill:var(--soft)}.chart .val{font-weight:700;fill:var(--ink)}
.grid{stroke:var(--line)}
.legend{font-size:14px;color:var(--soft);margin:2px 0 10px}.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-inline:0 6px;vertical-align:-1px}.legend span{margin-inline-end:18px}
.hb{display:grid;grid-template-columns:minmax(120px,1.1fr) 2.4fr 64px;gap:14px;align-items:center;padding:7px 0;font-size:15px}
.hb .track{display:grid;gap:3px}.hb .track i{display:block;height:13px;border-radius:3px;min-width:3px}
.hb b{text-align:end}
/* milestones and tags */
.mil{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin:0 0 20px}
.mil>div{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px;display:grid;grid-template-columns:auto 1fr;gap:0 16px;align-items:center;break-inside:avoid}
.mil .place{grid-row:1/3;font:700 30px/1 var(--head);color:var(--good);background:var(--good-bg);border-radius:12px;min-width:58px;padding:14px 8px;text-align:center}
.mil b{line-height:1.3;align-self:end}.mil p{align-self:start}
.tag{display:inline-block;font-weight:700;color:var(--brand-ink);background:var(--wash);border-radius:6px;padding:1px 8px;margin-inline-end:8px}
/* reasons */
.why{display:grid;grid-template-columns:120px 1fr;gap:8px 24px;padding:20px 0;border-bottom:1px solid var(--line)}
.why:last-child{border-bottom:0}.why .big{font-size:32px;font-weight:700;line-height:1.1;letter-spacing:-.02em}
.why .up{color:var(--good)}.why .down{color:var(--bad)}.why h3{margin:0 0 4px}.why .sure{font-size:14px;color:var(--soft);margin-top:4px}
/* work and plan */
.items{list-style:none}.items>li{display:grid;grid-template-columns:1fr auto;gap:4px 24px;padding:20px 0;border-bottom:1px solid var(--line)}
.items>li:last-child{border-bottom:0}.items h3{margin:0}.items p{grid-column:1}
.seal{align-self:start;font-size:14px;font-weight:700;border-radius:8px;padding:4px 11px;white-space:nowrap;color:var(--good);background:var(--good-bg)}
.seal.wait{color:var(--warn);background:var(--warn-bg)}.seal.word{color:var(--soft);background:#edf0f4}
.need{background:var(--warn-bg);border-color:#ecd9a8}
.plan{list-style:none;counter-reset:p}.plan li{counter-increment:p;display:grid;grid-template-columns:60px 1fr;padding:20px 0;border-bottom:1px solid var(--line)}
.plan li:last-child{border-bottom:0}.plan li::before{content:counter(p);font:700 40px/1 var(--head);color:var(--brand-ink)}.plan h3{margin:0 0 4px}.plan div{min-width:0}
footer{background:var(--deep);color:rgba(255,255,255,.84);margin-top:72px;padding:40px 0;font-size:14px}
footer .agency{color:#fff;margin-bottom:12px}footer p{max-width:70em;margin-bottom:8px}
@media (max-width:900px){.cmain{grid-template-columns:1fr;gap:34px}.band{grid-template-columns:1fr 1fr}.band>div,.band>div:first-child{padding:16px 12px;border:0;border-top:1px solid rgba(255,255,255,.14)}.two,.three{grid-template-columns:1fr}}
@media (max-width:600px){.figs{grid-template-columns:1fr 1fr;gap:12px}.fig{padding:14px}.fig .big{font-size:30px}.path{overflow-wrap:anywhere;display:inline-block;min-width:7em}.wrap{padding:0 18px}.sec{padding-top:48px}.card{padding:18px 16px}.verdict{padding:20px 18px}table{font-size:14px}th{font-size:12.5px}td,th{padding-inline-end:8px}td.r,th.r{padding-inline-start:6px}.hide{display:none}.hb{grid-template-columns:104px 1fr 46px;gap:10px;font-size:14px}.why{grid-template-columns:1fr}.items>li{grid-template-columns:1fr}.items p{grid-row:auto}.seal{justify-self:start;margin-top:6px}.chart text{font-size:16px}.chart.cols text{font-size:21px}.phone{display:block!important}.chart.big-m{min-width:620px}.chart.big-m text{font-size:14px}.plan li{grid-template-columns:44px 1fr}}
/* movement: only where the browser can do it, never in print, and the page is complete without it */
@media screen and (prefers-reduced-motion:no-preference){
  .needle{animation:sweep 1.5s cubic-bezier(.2,.8,.2,1) both;transform-origin:150px 150px}
  @supports (animation-timeline:view()){
    .progress{animation:fill linear both;animation-timeline:scroll(root)}
    .grow{animation:grow linear both;animation-timeline:view();animation-range:entry 0% cover 28%;transform-origin:left}
    .rise{animation:rise linear both;animation-timeline:view();animation-range:entry 0% cover 26%;transform-box:fill-box;transform-origin:bottom}
  }
}
@keyframes sweep{from{transform:rotate(var(--back))}}
@keyframes fill{to{transform:scaleX(1)}}
@keyframes grow{from{transform:scaleX(0)}}
@keyframes rise{from{transform:scaleY(0)}}
@media print{
  @page{size:A4;margin:12mm}
  body{background:#fff;font-size:10.5pt;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .nav,.progress{display:none}.wrap{max-width:none;padding:0}.mil{grid-template-columns:repeat(3,1fr);gap:10px}
  .cover{border-radius:0;break-after:page}.cover .wrap{min-height:262mm;padding:0 12mm}.cmain{grid-template-columns:1fr;gap:26px;padding:20px 0}.band{grid-template-columns:repeat(5,1fr)}.band>div,.band>div:first-child{border:0;padding:14px 8px 14px 0}.band .big{font-size:24px}.band .name{font-size:11px}.band .chg{font-size:10.5px}
  .cover h1{font-size:60px}
  .sec{padding:26px 0 0}.sec h2{font-size:24px}.lead{font-size:12.5pt}.card,.fig{padding:14px 16px}.fig .big,.sum .big{font-size:27px}
  .two{grid-template-columns:1fr 1fr}.three{grid-template-columns:repeat(3,1fr)}.two,.three,.figs{gap:12px}table{font-size:9.5pt}th{font-size:9pt}
  h2,h3,.topic,.lead,.legend{break-after:avoid}.fig,tr,.why,.items>li,.plan li,.chart,.hb,.keep,h2,.lead,.figs,.three,.two{break-inside:avoid}
  .figs{grid-template-columns:repeat(auto-fit,minmax(118px,1fr))}.nav+main{padding:0}
  footer{margin-top:26px;padding:20px 12mm}
}
:root{--tile:linear-gradient(140deg,var(--accent),var(--brand) 70%)}

/* the rich layer: icons, medals, gradients. No scripts, nothing loaded from outside */
.ic{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}
.topic{display:flex;align-items:center;gap:12px;font-size:16px;margin-bottom:12px}
.topic .tile{display:grid;place-items:center;width:44px;height:44px;border-radius:13px;color:#fff;background:var(--tile);box-shadow:0 8px 18px color-mix(in srgb,var(--brand) 32%,transparent)}
.cover{position:relative;overflow:hidden}.cover:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.055) 1px,transparent 1px);background-size:56px 56px;-webkit-mask-image:radial-gradient(90% 90% at 70% 20%,#000,transparent);mask-image:radial-gradient(90% 90% at 70% 20%,#000,transparent)}
.cover .rings{position:absolute;right:-190px;top:-190px;width:760px;height:760px;opacity:.5}.cover .wrap{position:relative}
.verdict{background:linear-gradient(160deg,rgba(255,255,255,.17),rgba(255,255,255,.05));box-shadow:0 30px 60px rgba(0,0,0,.35)}
.verdict svg{filter:drop-shadow(0 0 12px rgba(62,207,154,.35))}
.band .big{background:linear-gradient(180deg,#fff,color-mix(in srgb,var(--accent) 45%,#fff));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero{position:relative;overflow:hidden;display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center;color:#fff;border-radius:24px;padding:34px 42px;margin:22px 0;background:radial-gradient(520px 300px at 92% 0%,color-mix(in srgb,var(--accent) 70%,transparent),transparent 70%),linear-gradient(120deg,var(--deep),var(--brand));box-shadow:0 22px 44px color-mix(in srgb,var(--brand) 28%,transparent)}
.hero .trophy{width:128px;filter:drop-shadow(0 12px 20px rgba(0,0,0,.35))}.hero p{max-width:34em;font-size:18px;color:rgba(255,255,255,.9)}.hero .k{font-weight:700;color:#ffe08a;font-size:16px}.hero p.n{color:#fff;font:800 clamp(34px,4.600vw,54px)/1.08 var(--head);letter-spacing:-.025em;margin:4px 0 8px}
.card,.fig,.mil>div{box-shadow:0 1px 2px rgba(20,28,43,.04),0 12px 28px rgba(20,28,43,.05)}
.fig{position:relative;overflow:hidden}.fig:before,.sum:before{content:"";position:absolute;inset:0 0 auto 0;height:5px;background:linear-gradient(90deg,var(--brand),var(--accent))}
.sum{position:relative;overflow:hidden}.sum h3{display:flex;gap:10px;align-items:center}.sum.g:before{background:var(--good)}.sum.b:before{background:var(--bad)}
.sum.g{background:linear-gradient(180deg,var(--good-bg),#fff 60%)}.sum.b{background:linear-gradient(180deg,var(--bad-bg),#fff 60%)}.sum.n{background:linear-gradient(180deg,var(--wash),#fff 60%)}
thead th{background:linear-gradient(180deg,color-mix(in srgb,var(--brand) 92%,#fff),var(--brand));color:var(--on-brand);border:0;padding-top:12px;padding-bottom:12px}
thead th:first-child{border-radius:10px 0 0 10px;padding-inline-start:14px}thead th:last-child{border-radius:0 10px 10px 0;padding-inline-end:14px}tbody td:first-child{padding-inline-start:14px}tbody td:last-child{padding-inline-end:14px}tbody tr:nth-child(even) td{background:#f8fafc}tr.now td{background:var(--wash)!important}
.mil>div{gap:0 14px;background:linear-gradient(160deg,#fffaf0,#fff 55%)}.mil .medal{grid-row:1/3;width:58px;filter:drop-shadow(0 6px 8px rgba(20,28,43,.18))}
.hb .track i{border-radius:8px}.card>p+.tw,.card>.stars+.tw{margin-top:12px}.tw+.small{margin-top:12px}
.items>li{grid-template-columns:52px 1fr auto}.items>li>.tile{grid-row:1/4;display:grid;place-items:center;width:46px;height:46px;border-radius:13px;color:var(--brand-ink);background:var(--wash)}.items p,.items h3{grid-column:2}.items .seal{grid-column:3;grid-row:1}
.plan li::before{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;font-size:21px;color:#fff;background:var(--tile)}
.rings3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:16px 0}.ring{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;display:grid;grid-template-columns:112px 1fr;gap:18px;align-items:center;box-shadow:0 12px 28px rgba(20,28,43,.05)}.ring svg{width:112px}.ring text{font:800 24px var(--head);fill:var(--ink)}.ring p{font-size:16px;line-height:1.45}
.stars{display:flex;gap:4px;margin:2px 0 6px}.stars svg{width:26px}
.figs.six{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}.plan li{column-gap:16px}thead th,.topic .tile,.plan li::before{color:var(--on-brand)}
.sec>.card>.chart:not(.cols):not(.big-m){max-width:660px;margin-inline:auto}
.chart .val{paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}.nb{white-space:nowrap}
@media (max-width:600px){thead th.r,tbody td.r{padding-inline-end:6px}}
@media print{.card:has(table){break-inside:avoid}footer{break-before:avoid}}
td.r{white-space:nowrap}tr.now td:first-child{padding-inline-start:14px}tr.now td:last-child{padding-inline-end:14px}
@media (max-width:600px){tr.now td:first-child{padding-inline-start:6px}tr.now td:last-child{padding-inline-end:6px}}
@media print{main.wrap{padding-inline:1px}.card:not(:has(.items,.plan)){break-inside:avoid}}
thead th{background:var(--brand)}thead th+th{box-shadow:-1px 0 0 var(--brand)}
@media (max-width:900px){.rings3{grid-template-columns:1fr}}
@media (max-width:600px){.figs.six{grid-template-columns:1fr 1fr}.plan li{column-gap:14px}.hero{grid-template-columns:1fr;padding:26px 22px;gap:14px}.hero .trophy{width:88px}.items>li{grid-template-columns:46px 1fr}.items>li>.tile{width:40px;height:40px}.items .seal{grid-column:2;grid-row:auto}.cover .rings{width:480px;height:480px;right:-200px;top:-140px}thead th:first-child,tbody td:first-child{padding-inline-start:6px}thead th:last-child,tbody td:last-child{padding-inline-end:6px}.card:has(.tw){padding-inline:10px}.card:has(.tw)>h3,.card:has(.tw)>p{padding-inline:6px}table{font-size:13.5px}th{font-size:12px}td.r,th.r{padding-inline-start:4px}.chg.up,.chg.down,.chg.flat{font-size:13px;padding:1px 5px}}
@media print{.figs.six{grid-template-columns:repeat(3,1fr)}.band .big{background:none;color:#fff}thead th{background:var(--brand)}footer{break-inside:avoid}.rings3{grid-template-columns:repeat(3,1fr);gap:12px;break-inside:avoid}.ring p{font-size:9.5pt}.hero{padding:20px 24px;break-inside:avoid}.hero .trophy{width:80px}.card,.fig,.mil>div,.ring,.hero{box-shadow:none}.ring{grid-template-columns:84px 1fr;padding:12px;break-inside:avoid}.ring svg{width:84px}.topic .tile{width:34px;height:34px}}
@media screen and (prefers-reduced-motion:no-preference){
 .hero .trophy{animation:pop 1s cubic-bezier(.2,1.5,.4,1) both}
 @supports (animation-timeline:view()){
  .draw{stroke-dasharray:1;animation:draw linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
  .arc{animation:arc linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
  .mil .medal,.topic .tile{animation:pop linear both;animation-timeline:view();animation-range:entry 0% cover 18%}
 }
}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes arc{from{stroke-dasharray:0 100}}
@keyframes pop{from{transform:scale(.4) rotate(-14deg)}}
```

## Skeleton

```html
<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>[Client]: SEO report, [Month Year]</title><style>[stylesheet]</style></head>
<body>[shared colors]<div class="progress"></div>
<header class="cover">[cover rings]<div class="wrap">
  <div class="ctop"><div class="agency">{{agency_name}}[or <img src="data:..." alt="{{agency_name}}">]</div><div>[Month Year]</div></div>
  <div class="cmain">
    <div><p class="what">SEO report</p><h1>[Client]</h1><p class="meta">[website]<br>[What the business is and where. Month number together, if known.]</p></div>
    <div class="verdict">[dial]<p class="state">[On track]</p><dl>
      <div><dt>Results</dt><dd>[Up. 56 quote requests, from 45 in October.]</dd></div>
      <div><dt>Search</dt><dd>[...]</dd></div><div><dt>Work</dt><dd>[...]</dd></div></dl></div>
  </div>
  <div class="band"><!-- exactly five, or change the column count -->
    <div><div class="name">[Quote requests]</div><div class="big">[56]</div><div class="chg">[+24% on October]</div>[small trend line]</div>
  </div>
</div></header>
<nav class="nav" aria-label="Report sections"><div class="wrap"><a href="#summary">Summary</a>[one link per section]</div></nav>
<main class="wrap">[sections]</main>
<footer><div class="wrap"><div class="agency">[agency]</div><p>[sources and exact dates]</p><p>[what cannot be compared, and why]</p></div></footer>
</body></html>
```

**Shared colors** (once, right after `<body>`; the medals, the trophy, the rings and the chart areas use them):

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset=".5" stop-color="#f3b52f"/><stop offset="1" stop-color="#c98309"/></linearGradient>
<linearGradient id="silver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f7fb"/><stop offset=".5" stop-color="#bcc7d6"/><stop offset="1" stop-color="#8693a7"/></linearGradient>
<linearGradient id="bronze" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3c39a"/><stop offset=".5" stop-color="#cd8a52"/><stop offset="1" stop-color="#96592a"/></linearGradient>
<linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--brand)" stop-opacity=".38"/><stop offset="1" stop-color="var(--brand)" stop-opacity=".02"/></linearGradient>
<linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--accent)" stop-opacity=".42"/><stop offset="1" stop-color="var(--accent)" stop-opacity=".02"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--accent)"/><stop offset="1" stop-color="var(--brand)"/></linearGradient>
</defs></svg>
```

**Cover rings:**

```html
<svg class="rings" viewBox="0 0 760 760" aria-hidden="true"><g fill="none" stroke="rgba(255,255,255,.16)"><circle cx="380" cy="380" r="150"/><circle cx="380" cy="380" r="230"/><circle cx="380" cy="380" r="310"/><circle cx="380" cy="380" r="378"/></g></svg>
```

## Section, figures and summary cards

```html
<section class="sec" id="[id]"><p class="topic"><span class="tile">[icon]</span>[Topic]</p><h2>[The finding]</h2><p class="lead">[One to three sentences]</p>[evidence]</section>

<div class="three">
  <div class="card sum g"><h3>[icon]What went well</h3><div class="big">[+73]</div><p>[...]</p></div>
  <div class="card sum b"><h3>[icon]What needs attention</h3><div class="big">[-155]</div><p>[...]</p></div>
  <div class="card sum n"><h3>[icon]What we do next</h3><div class="big">[Costs guide]</div><p>[...]</p></div>
</div>

<div class="figs"><div class="fig"><div class="name">[Clicks from Google]</div><div class="big">[1,174]</div><span class="chg down">[-7%]</span><div class="from">[1,262 in October, 1,048 a year ago]</div></div></div>
```

Change labels: `chg up` for good news, `chg down` for bad news, `chg flat` for no change. Use a real minus
sign. For the average place write words, "3.3 better" or "1.2 worse", because a lower place is better and a
plus or minus sign confuses people.

`<div class="two">` puts two cards side by side. Add `keep` to a card that must not be split in print.

## Highlight of the month

One banner in the Summary, above the three cards. It names the best real result of the month, with the figure
and what it is compared with: a record in the client's main result, a clear gain in clicks from Google (at least 50 clicks this month, and at least 20% more than last month), or a search that reached
the top 3. "What went well" then shows a different fact, so nothing is said twice.

**Leave the banner out when there is no such result, and always when the status is Needs action (ACT).** A trophy in a
bad month costs trust. Never call something a record without the months in the report to prove it.

```html
<div class="hero"><svg class="trophy" viewBox="0 0 120 120" aria-hidden="true"><path d="M30 24H14c0 20 8 31 24 33M90 24h16c0 20-8 31-24 33" fill="none" stroke="url(#gold)" stroke-width="7" stroke-linecap="round"/><path d="M30 14h60v26c0 20-12 34-30 34S30 60 30 40z" fill="url(#gold)"/><path d="M41 22v18c0 10 4 18 10 23" fill="none" stroke="#fff" stroke-opacity=".65" stroke-width="5" stroke-linecap="round"/><path d="M54 73h12v14H54z" fill="#c98309"/><path d="M40 87h40l5 17H35z" fill="url(#gold)"/></svg><div><p class="k">Highlight of the month</p><p class="n">[56 quote requests]</p><p>[The best of the 13 months in this report, and almost twice as many as a year ago (29).]</p></div></div>
```

## Icons

Every section title, the three summary cards and every finished job have one icon. Put the drawing between these tags:
`<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">[drawing]</svg>`. Never use emoji: they look different on every device.

| For | Drawing |
|---|---|
| Summary | `<path d="M5 4h14v16H5zM8.5 9h7M8.5 12.5h7M8.5 16h4"/>` |
| Your results | `<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6"/>` |
| Traffic | `<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.4-3.4 2.6-5.2 5.5-5.2s5.1 1.8 5.5 5.200M15.5 6a3 3 0 0 1 0 5.200M17 14.200c2 .6 3.2 2.2 3.5 4.8"/>` |
| Search performance | `<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>` |
| What changed | `<path d="M4 19h4v-6h4V9h4V5h4"/>` |
| Pages and searches, and On-page jobs | `<path d="M7 3.500h7l4 4V20H7zM14 3.500v4h4M10 12h5M10 15.500h5"/>` |
| Rankings | `<path d="M4 20V13h5v7M9.5 20V6h5v14M15 20v-9.500h5V20"/>` |
| AI search | `<path d="M12 3.5 13.9 9l5.6 2-5.6 2L12 18.5 10.1 13 4.5 11l5.6-2zM18.5 16l.8 2.2 2.2.8-2.2.8-.8 2.2"/>` |
| Links | `<path d="M10 14a4 4 0 0 0 6 .4l2.5-2.500a4 4 0 0 0-5.7-5.700L11.5 7.500M14 10a4 4 0 0 0-6-.4l-2.5 2.500a4 4 0 0 0 5.7 5.700l1.3-1.3"/>` |
| Competitors | `<path d="M6 21V4M6 5h12l-2.5 3.500L18 12H6"/>` |
| Local | `<path d="M12 21c4.3-4.6 6.5-8 6.5-11a6.5 6.5 0 0 0-13 0c0 3 2.2 6.4 6.5 11z"/><circle cx="12" cy="10" r="2.3"/>` |
| Site health | `<path d="M12 3.5 19 6v5.500c0 4.3-2.8 7.3-7 9-4.2-1.7-7-4.7-7-9V6zM8.8 12l2.3 2.3 4.2-4.3"/>` |
| Work completed, and What went well | `<circle cx="12" cy="12" r="8.5"/><path d="m8 12.3 2.7 2.700L16 9.5"/>` |
| Next month | `<path d="M4 6h1.500M9 6h11M4 12h1.500M9 12h11M4 18h1.500M9 18h11"/>` |
| KPI tracker | `<path d="M4.5 6h15v14h-15zM4.5 10.500h15M8.5 3.500v4M15.5 3.500v4"/>` |
| What needs attention | `<path d="M12 4 21 19.500H3zM12 10v4.500M12 17v.2"/>` |
| What we do next | `<path d="M13 5h6v6M19 5l-8 8M10 7H5v12h12v-5"/>` |
| Content jobs | `<path d="M5 19l1-4L16.5 4.500l3 3L9 18z"/>` |
| Technical jobs | `<path d="m8.5 8-4 4 4 4M15.5 8l4 4-4 4"/>` |

## Table

`r` aligns figures, and only figures: names, page addresses, types and sentences stay on the left, without
`r`. `hide` drops a less important column on phones: keep at most four visible there. `now`
marks the current month or the client's own row.

```html
<div class="card keep"><h3>[Title]</h3><div class="tw"><table>
<thead><tr><th>Page</th><th class="r">Clicks</th><th class="r">Change</th><th class="r hide">Times shown</th></tr></thead>
<tbody><tr><td><span class="path">[/shaker-kitchens/]</span></td><td class="r">[241]</td><td class="r"><span class="chg up">[+73]</span></td><td class="r hide">[11,890]</td></tr></tbody>
</table></div></div>
```

## Reasons, work and plan

```html
<div class="card"><div class="why"><div class="big up">[+73]</div><div><h3>[Shaker kitchens]</h3><p>[Reason with its evidence]</p><p class="sure">How sure we are: [clear, likely or not known yet].</p></div></div></div>

<div class="card"><ul class="items"><li><span class="tile">[icon of the category]</span><h3>[Job]</h3><span class="seal">Checked on the site</span><p>[Why it helps]</p><p class="small path">[page address]</p></li></ul></div>
<div class="card need"><h3>We need one thing from you</h3><p>[What, by when, and what it makes possible]</p></div>

<div class="card"><ol class="plan"><li><div><h3>[Job]</h3><p>[Reason from this report]</p></div></li></ol></div>
```

Category and owner go in a small line: `<p class="small"><span class="tag">Content</span>Our job</p>`. In the
work list the tag stands before the page address. Categories: Content, On-page, Technical, Local, Links.

Milestones:

```html
<div class="mil"><div>[medal]<b>[shaker kitchens leeds]</b><p class="small">[Entered the top 5. Was 8.]</p></div></div>
```

**Medal.** The number is the place now. Change `url(#gold)`: gold for places 1 to 3, silver for 4 and 5, bronze for
6 to 10. For 10, use `font-size="18"`. A milestone outside the first ten gets `<span class="place">[14]</span>` instead.

```html
<svg class="medal" viewBox="0 0 64 76" aria-hidden="true"><path d="M17 40 10 73l13-6 7 9 5-31zM47 40l7 33-13-6-7 9-5-31z" fill="var(--brand)"/><path d="M32 2l7 5 8-1 4 8 7 4-1 9 4 8-6 6-1 9-9 1-6 6-7-4-7 4-6-6-9-1-1-9-6-6 4-8-1-9 7-4 4-8 8 1z" transform="translate(3.2 1) scale(.9)" fill="url(#gold)"/><circle cx="32" cy="29" r="17.5" fill="#fff" fill-opacity=".9"/><text x="32" y="36.5" text-anchor="middle" font-size="21" font-weight="800" fill="#1b2333" font-family="Inter,Segoe UI,Arial,sans-serif">3</text></svg>
```

**Rating stars** (above the reviews table, only with a real average rating). Four full stars and a part of the
fifth for 4.8: cut the last one with `style="clip-path:inset(0 [cut]% 0 0)"`, where cut = 8 + 85 x (1 - the part after the
point), so 25 for 4.8. Never round up to five full stars.

```html
<div class="stars" role="img" aria-label="Average rating [4.8] of 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3 6.6 7.2.8-5.400 4.900 1.500 7.100L12 17.800l-6.300 3.600 1.500-7.100L1.800 9.400 9 8.600z" fill="url(#gold)"/></svg>[the other stars]</div>
```

`<div class="three">` puts three small cards side by side, for example the three link breakdowns.

The label is `seal` for "Checked on the site", `seal word` for "Done by our team" and `seal wait` for "In
progress".

## Charts

General rules: every scale starts at zero, except the step chart, which says so. A trend chart needs at least three
months with data. With fewer, show the latest figure in its place and write "The trend starts when there are three months
of data." Never put a different chart in its place. The top of the scale is a
round number just above the highest value. Colors come from the stylesheet variables. Give each chart an
`aria-label` that says what it shows. Percentages keep their sign on the scale (2%).
On tables, last month's figure goes in its own column or a change label, never in brackets after the figure,
because that breaks over two lines on a phone. Scale labels have at most five
characters, so write 80k and not 80,000, and 1.5% and not 1.50%. When two trend charts stand side by side,
draw the first in the brand color and the second in the accent color. Look at every chart once before handing
over. A scale label is the exact value of its grid line: if rounding would change it, choose another top value.

**Trend line** (half width, `viewBox="0 0 480 262"`). Drawing area x 54 to 464, y 34 (top) to 230 (zero).
Point i of N: x = 80 + i x 358 / (N - 1), y = 230 - 196 x value / top. Five grid lines. With more than
eight months, write every second month name, counting back from the last. Label the values of the first and
last point only, plus the one before last when there are six points or fewer. Put the last label below its
point (26 lower) when the line falls into it, otherwise 13 above.

```html
<svg class="chart" viewBox="0 0 480 262" role="img" aria-label="[...]">
  <line class="grid" x1="54" x2="464" y1="230" y2="230"/><text x="46" y="234" text-anchor="end">0</text><!-- five of these -->
  <polygon fill="url(#fb)" points="[first x],230 [points] [last x],230"/>
  <polyline class="draw" pathLength="1" fill="none" stroke="var(--brand)" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" points="[points]"/>
  <text x="[x]" y="251" text-anchor="middle">Nov</text>
  <circle cx="[x]" cy="[y]" r="5.5" fill="#fff" stroke="var(--brand)" stroke-width="3"/><text class="val" x="[x]" y="[y - 13]" text-anchor="end">1,174</text>
</svg>
```

For a chart in the accent color use `url(#fa)` for the area and `var(--accent)` for the line and points.

**Results by month** (full width, `class="chart cols"`, `viewBox="0 0 760 262"`). Drawing area x 54 to 744,
same heights. Each month has a slot of 690 / N; the column is 64% of the slot, centered. The lower part is
search in the brand color, the upper part is everything else in the lighter tint that the legend below uses.
Write every month name, because the
columns are wide enough. The total stands 7 above the column. Put both parts of a column in `<g class="rise">`. Above the chart:

```html
<p class="legend"><span><i style="background:var(--brand)"></i>From search</span><span><i style="background:color-mix(in srgb,var(--brand) 32%,#fff)"></i>From everywhere else</span></p>
```

**Step chart** (`class="chart big-m"`, `viewBox="0 0 760 312"`, inside `<div class="tw">`). First column: last
month. Last column: this month, both in the brand color. Between them the steps, gains first and losses after,
each starting where the one before it ended: the good color up, the bad color down, with a dashed line joining
each column to the next. Base line y 266, highest point y 40. The scale starts at a round number well below
the lowest step. Columns are 76% of a slot of 740 / N, starting at x 10. Values stand 9 above each column,
names at y 286 and 303 on two lines. Under it: `<p class="small phone">Slide the chart sideways to see
[month].</p>` and `<p class="small">The columns do not start at zero, so that the changes are easy to
see.</p>`

**Bars that compare two months.** One bar instead of two for shares or for competitors, where the client's bar
is in the brand color and the others are `#aab4c3`:

```html
<div class="hb"><span>Places 1 to 3</span><span class="track"><i class="grow" style="width:[36]%;background:var(--brand)"></i><i class="grow" style="width:[21]%;background:color-mix(in srgb,var(--brand) 30%,#fff)"></i></span><b>[10]</b></div>
```

**Rings for shares** (three in a row in AI search, from figures in this report only). The first number of `stroke-dasharray` is
the share in percent; the scale is 0 to 100. The text in the ring is the share or the count, such as 8/15.
The row stands on its own, not inside a card. Leave out a ring without data, and set the grid to the number that is left.

```html
<div class="rings3"><div class="ring"><svg viewBox="0 0 120 120" role="img" aria-label="[the same words]"><circle cx="60" cy="60" r="50" fill="none" stroke="var(--line)" stroke-width="13"/><circle class="arc" pathLength="100" cx="60" cy="60" r="50" fill="none" stroke="url(#bar)" stroke-width="13" stroke-linecap="round" stroke-dasharray="[12] 100" transform="rotate(-90 60 60)"/><text x="60" y="68" text-anchor="middle">[12%]</text></svg><p>[of your Google clicks now come from AI answers. It was 8% in October.]</p></div>[two more]</div>
```

**Small trend line on the cover:** `viewBox="0 0 204 36"`. Lowest value at y 32, highest at y 5, x from 2 to
198. It shows the shape only.

```html
<svg viewBox="0 0 204 36" preserveAspectRatio="none" aria-hidden="true"><polyline fill="none" stroke="rgba(255,255,255,.9)" stroke-width="2" vector-effect="non-scaling-stroke" points="[points]"/></svg>
```

**Status dial.** Only the needle changes. The drawing below shows On track. For the other two, change the
end point of the needle and the starting angle of its movement:

| Status | End point, x2 and y2 | Starting angle |
|---|---|---|
| On track | 229.3 and 103.2 | -149deg |
| Keep an eye on it | 150 and 58 | -90deg |
| Needs action | 70.7 and 103.2 | -31deg |

```html
<svg viewBox="0 0 300 172" role="img" aria-label="Status: on track"><path d="M40.0,150.0 A110,110 0 0 1 92.5,56.2" fill="none" stroke="#ef5a68" stroke-width="18"/>
  <path d="M97.0,53.6 A110,110 0 0 1 203.0,53.6" fill="none" stroke="#f0b13c" stroke-width="18"/>
  <path d="M207.5,56.2 A110,110 0 0 1 260.0,150.0" fill="none" stroke="#3ecf9a" stroke-width="18"/>
  <g class="needle" style="--back:-149deg"><line x1="150" y1="150" x2="229.2" y2="103.2" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
  </g><circle cx="150" cy="150" r="10" fill="#fff"/>
  </svg>
```

*report-design.md — Ranktiva SEO Playbook — Base v1.1.0*
