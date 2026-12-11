import json
L=open('template.html').read().split('\n')
ins={230:"bike.children.forEach(o=>o.userData.step='base');function TG(s){[kit,bike].forEach(p=>p.children.forEach(o=>{if(o.userData.step===undefined)o.userData.step=s}))}",
233:"TG('tabs');",238:"TG('rack');",244:"TG('struts');",252:"TG('motor');",262:"TG('roller');",266:"TG('spring');",
269:"TG('shell');",270:"TG('floor');",271:"TG('bat');",274:"TG('elec');",294:"TG('base');",296:"TG('base');",
300:"TG('sensors');",302:"TG('sensors');",304:"TG('sensors');",306:"TG('sensors');",311:"TG('none');",324:"TG('phone');",
332:"TG('panel');",334:"TG('lights');",341:"TG('lights');",348:"TG('beam');",354:"TG('elec');",356:"TG('sensors');",358:"TG('shell');",
367:"TG('base');",376:"TG('struts');",379:"TG('motor');",381:"TG('base');",383:"TG('base');",390:"TG('shell');",393:"TG('panel');",
396:"TG('splash');",398:"TG('rack');",419:"boxG.userData.step='group';",426:"latches.forEach(l=>l.userData.step='latch');TG('latch');",
448:"/*GUIDE*/"}
# line 490 change
assert 'ctl.update();r.render(scene,cam);requestAnimationFrame(tick)}' in L[489]
L[489]=L[489].replace('ctl.update();r.render','guideTick(dt);ctl.update();r.render')
for n in sorted(ins,reverse=True): L.insert(n, ins[n])
t='\n'.join(L)
STEPS=[
 ('tabs','Beslag på cyklen','Skru de 4 små stålbeslag fast under bolte, der allerede sidder på cyklen: 2 ved bagakslen og 2 ved hullerne på bagstiverne. De bliver altid siddende på cyklen.',['bike_tab ×4 (4 mm stål)','M5-bolte']),
 ('sensors','Sensorer og ledning','PAS-ringen med 12 magneter på krankboksen, med A3144-sensoren ved siden af. Fartmagnet på en eger og sensor på kædestaget. Reed-kontakter og magneter ved begge bremsegreb. Forlygten på styret (LED-stjerne + linse; GX16 pin 8 = 12 V, pin 3 = minus. 22 Ω-modstanden sidder i kassen). Ledningen går langs overrøret til GX16-stikket.',['A3144 ×2, magneter 6×3','Reed GPS-14A ×2','GX16 8-pin','LED-stjerne + linse 15°']),
 ('phone','Telefonholder','Klem holderen på styret med et stykke cykelslange under. Telefonen skubbes ned i holderen, og den orange klo låser den.',['cradle, clamp, jaw (3D-print)','Cykelslange-stykke']),
 ('rack','Bagagebæreren','Svejs de 2 lange rør (365 mm) og 4 tværrør (20×2 mm). Tværrørenes midte: 0, 60, 215 og 360 mm fra den bageste ende (aldrig over rullen). Plus 1 rygrør (20×2, ca. 125 mm) fra det forreste tværrør og frem på midten: motorophænget svejses på siden af det. Svejs de 4 latch_plate under rørene, hvor låsene skal gribe. Gummikapper på de bageste ender.',['Rør 20×2 mm','latch_plate ×4 (4 mm stål)','Gummikapper ×2']),
 ('struts','Stiverne','4 stivere med strut_eye svejset i enderne. Toppen hængsles på bagagebæreren med M6. Bunden låses fast i beslagene på cyklen med de røde quick pins.',['strut_eye ×12','Quick pins 6 mm ×4','M6-bolte + nylock']),
 ('motor','Motorophæng','Svejs motor_hanger fast på det forreste tværrør. Bolt motoren fast med M6 i de 4 slidser. Tandhjulet på motoren bliver siddende.',['motor_hanger (4 mm stål)','MY1016-motor','M6-bolte ×4']),
 ('roller','Svingarm, rulle og rem','Svingarmen sættes på bøsningen. PU-rullen med 2 lejer (6201) og det store tandhjul (48T) sidder på M12-akslen. Læg remmen (366 mm) på, og stram den ved at skubbe akslen ud i slidsen.',['swing_arm (4 mm stål)','PU-rulle + 6201 ×2','48T tandhjul, rem 366 mm','M12×60 + låsering']),
 ('spring','Fjeder og park-håndtag','Fjederen trækker rullen ind mod dækket (cirka 250 N). Det røde håndtag løfter rullen af dækket, så du kan træde uden motor.',['Trækfjeder (Biltema)','park_lever + park_link','M5/M6-bolte']),
 ('splash','Stænkskærm','splash_tray skrues under kassen bag rullen, med den bukkede kant nedad. Den holder vand og snavs fra dækket væk fra kassen.',['splash_tray (1,5 mm alu)','M4 ×4']),
 ('floor','Kassens bund','Buk box_body, så du får bund og sider (2 × 90°). Nit forvæg og bagvæg på (3,2 mm popnitter).',['box_body, box_front, box_rear','Popnitter 3,2×8']),
 ('latch','Låsene','4 TK4001-låse på bunden (2 på hver side, M5). Haspen griber om latch_plate på bagagebæreren. Så klikker kassen fast og af igen.',['TK4001-2 ×4','M5-bolte ×8']),
 ('bat','Batterierne','Skru de 4 Makita-adaptere fast i bunden med M4 (slidserne gør, at du kan rette dem ind). Klik de 4 batterier i. 2 i serie × 2 parallelt = 36 V. VIGTIGT: brug altid 4 batterier med samme ladning (lad dem op sammen), ellers kan et svagt batteri blive tømt for langt og låse sig.',['Makita-adapter ×4','Makita 18 V ×4','M4-bolte']),
 ('elec','Elektronikken','Kølepladen (5 mm, M3-gevind) på forvæggen. MOSFET med isoleringssæt og diode på kølepladen. Printet med ESP32, de 2 buck-moduler og sikringen. Motorens XT60 og GX16 kommer ud gennem kabelforskruningen.',['heatsink (5 mm alu)','Printplade + ESP32','XL7015 + MP1584','Sikring 30 A, ledning 14 AWG']),
 ('shell','Låg og sider','Nit de 6 lid_bracket på siderne og sæt M4-rivnøtter i. Låget skrues på med M4. Gummifødder (eller EVA-skum) under kassen.',['box_lid','lid_bracket ×6','Rivnøtter M4 ×6']),
 ('panel','Toppanelet','Det printede toppanel skrues i lågets vindue med 4× M3. Det har de 2 missile switches (tænd og Turbo), status-LED og lyssensor-kuplen.',['top_panel (3D-print)','Missile switch ×2','LDR + LED']),
 ('lights','Lys','De 2 lys-pods på siderne af kassen (LED-stjerne, linse, 22 Ω-modstand 3 W. Koden kører lyset på ca. 60 %, så modstanden ikke bliver for varm) og den røde baglygte-strip bagpå.',['light_pod ×2 (3D-print)','LED-stjerne ×2 + linse','Rød LED-strip 0,5 m','tail_diffuser']),
]
G="""
const STEPS=%s;
const GOBJ=[];world.traverse(o=>{const s=o.userData.step;if(s&&!['base','none','beam','group'].includes(s))GOBJ.push({o,s,h:o.position.clone()})});
const GBOX={};world.updateMatrixWorld(true);GOBJ.forEach(g=>{const b=new THREE.Box3().setFromObject(g.o);if(b.isEmpty())return;(GBOX[g.s]=GBOX[g.s]||new THREE.Box3()).union(b)});
let gi=0,gt=1,gAuto=false,gAutoT=0;const camA={p:V(0,0,0),t:V(0,0,0)},camB={p:V(0,0,0),t:V(0,0,0)};let camK=1;
const gIdx=s=>STEPS.findIndex(x=>x[0]===s);
function camFor(i){if(i>=STEPS.length){return{p:V(-7.5,8.5,11),t:V(1.2,3.2,0)}}
 const b=GBOX[STEPS[i][0]];if(!b)return{p:cam.position.clone(),t:ctl.target.clone()};const c=b.getCenter(V(0,0,0)),s=b.getSize(V(0,0,0)).length();
 const d=Math.max(5.2,s*1.25+3.2);return{p:c.clone().add(V(-0.55,0.5,0.68).normalize().multiplyScalar(d)),t:c}}
function gShow(i){gi=Math.max(0,Math.min(STEPS.length,i));gt=0;camA.p.copy(cam.position);camA.t.copy(ctl.target);const c=camFor(gi);camB.p.copy(c.p);camB.t.copy(c.t);camK=0;
 const done=gi>=STEPS.length;$('gN').textContent=done?'Færdig':'Trin '+(gi+1)+' af '+STEPS.length;
 $('gT').textContent=done?'Færdig – klar til at køre':STEPS[gi][1];$('gD').textContent=done?'Hele kittet er samlet. Tænd på den gule kontakt, og træd i pedalerne: motoren hjælper, så snart du træder. Kittet kommer af igen med 4 quick pins.':STEPS[gi][2];
 $('gP').innerHTML=done?'':STEPS[gi][3].map(x=>'<li>'+x+'</li>').join('');$('gPrev').disabled=gi===0;$('gNext').textContent=done?'Start forfra':'Næste';
 document.querySelectorAll('#gBar i').forEach((e,k)=>e.className=k<gi?'d':k===gi?'c':'')}
const ease=k=>k<0?0:k>1?1:1-Math.pow(1-k,3);
function guideTick(dt){gt+=dt/1.4;camK=Math.min(1,camK+dt/1.2);const ck=ease(camK);
 if(camK<1){cam.position.lerpVectors(camA.p,camB.p,ck);ctl.target.lerpVectors(camA.t,camB.t,ck)}
 GOBJ.forEach(g=>{const k=gIdx(g.s);if(k<0){g.o.visible=true;return}
  if(k<gi){g.o.visible=true;g.o.position.copy(g.h)}else if(k===gi){g.o.visible=true;const e=ease(gt);const zs=Math.sign(g.h.z)||1;g.o.position.set(g.h.x,g.h.y+2.2*(1-e),g.h.z+zs*0.9*(1-e))}else g.o.visible=false});
 if(gAuto){gAutoT+=dt;if(gAutoT>4.5){gAutoT=0;if(gi<STEPS.length)gShow(gi+1);else{gAuto=false;$('gAuto').textContent='Afspil alle trin'}}}}
$('gBar').innerHTML=STEPS.map((s,k)=>'<i title="'+s[1]+'" data-k="'+k+'"></i>').join('')+'<i title="Færdig" data-k="'+STEPS.length+'"></i>';
$('gBar').onclick=e=>{const k=e.target.dataset.k;if(k!==undefined){gAuto=false;$('gAuto').textContent='Afspil alle trin';gShow(+k)}};
$('gNext').onclick=()=>{gAuto=false;$('gAuto').textContent='Afspil alle trin';gShow(gi>=STEPS.length?0:gi+1)};
$('gPrev').onclick=()=>{gAuto=false;$('gAuto').textContent='Afspil alle trin';gShow(gi-1)};
$('gAgain').onclick=()=>gShow(gi);
$('gAuto').onclick=e=>{gAuto=!gAuto;gAutoT=0;e.target.textContent=gAuto?'Stop':'Afspil alle trin';if(gAuto)gShow(gi>=STEPS.length?0:gi)};
gShow(0);
"""%json.dumps(STEPS,ensure_ascii=False)
t=t.replace('/*GUIDE*/',G)
# html: header, panel, hide sections
t=t.replace('<html lang="en">','<html lang="da">').replace('<title>E-bike kit test</title>','<title>E-bike kit – samleguide</title>')
a=t.index('<header class="band top">');b=t.index('</header>')+9
t=t[:a]+'<header class="band top"><h1>Samleguide: e-bike kit</h1><p class="lead">Trin for trin. Delene flyver på plads i den rækkefølge, du skal samle dem. Træk i modellen for at dreje den, og knib for at zoome.</p></header>'+t[b:]
t=t.replace('<section class="band" style="padding-top:0">','<section class="band keep" style="padding-top:0">',1)
a=t.index(' <div class="panel">');b=t.index('<div class="legend">',a);b=t.index('</div>',b)+6
old=t[a:b]
gp='''  <div class="panel">
   <div id="gBar"></div>
   <div id="gN" class="mut"></div>
   <h2 id="gT" style="margin:.2em 0 .3em"></h2>
   <p id="gD"></p>
   <ul id="gP"></ul>
   <div class="row2"><button id="gPrev">Forrige</button><button class="go" id="gNext">Næste</button></div>
   <div class="row2"><button id="gAgain">Vis igen</button><button id="gAuto">Afspil alle trin</button></div>
   <div hidden>'''+old.replace(' <div class="panel">','',1)+'</div>'
t=t[:a]+gp+t[b:]
t=t.replace('</style>\n<section class="band keep"','#gBar{display:flex;gap:3px;margin-bottom:8px}#gBar i{flex:1;height:8px;border-radius:3px;background:var(--line);cursor:pointer}#gBar i.d{background:var(--teal)}#gBar i.c{background:var(--org)}#gP{margin:.3em 0;padding-left:1.2em;font-size:15px}#gD{min-height:6.5em}section.band:not(.keep){display:none}\n</style>\n<section class="band keep"',1)
t=t.replace('Drag to turn · pinch or scroll to zoom','Træk for at dreje · knib for at zoome')
open('assembly_template.html','w').write(t)
# fill in the simulation data and write the finished page
t=open('assembly_template.html').read()
t=t.replace('__SIM__',json.dumps(json.load(open('sim_results.json')),separators=(',',':'))).replace('__CHECKS__',json.dumps(json.load(open('geometry_pu.json'))['checks'],separators=(',',':'))).replace('__WH__',json.dumps(json.load(open('wheelie_results.json')),separators=(',',':')))
open('samleguide.html','w').write(t)
import os; os.remove('assembly_template.html')
