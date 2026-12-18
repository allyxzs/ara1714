"""Trilingual web page: a chalk-dusted lifting platform in violet neon."""

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1714 — Olympic Lifting Notebook</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;
background:radial-gradient(900px 500px at 85% -10%,#3b2a6e 0,transparent 60%),
radial-gradient(700px 420px at -10% 30%,#2a1b52 0,transparent 55%),#120b26;color:#f3efff}
.wrap{max-width:1180px;margin:0 auto;padding:22px 16px 48px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end;justify-content:space-between}
h1{margin:0;font-size:clamp(28px,5vw,44px);letter-spacing:.5px}
h1 .n{color:#a78bfa}.sub{color:#c4b5fd;margin:6px 0 0;max-width:640px;line-height:1.45}
.langs{display:flex;gap:6px}.langs button{cursor:pointer;border:1px solid #4c3a86;background:#1d1438;
color:#c4b5fd;border-radius:999px;padding:7px 16px;font-weight:700}
.langs button.on{background:#a78bfa;color:#1c1038;border-color:#a78bfa}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:16px;margin-top:18px}
.card{background:rgba(38,26,74,.55);border:1px solid rgba(167,139,250,.35);border-radius:22px;
padding:18px;backdrop-filter:blur(10px);box-shadow:0 18px 40px rgba(0,0,0,.35)}
.card h2{margin:0 0 12px;font-size:15px;text-transform:uppercase;letter-spacing:2px;color:#c4b5fd}
.platform{position:relative;border-radius:16px;padding:34px 12px 20px;overflow:hidden;
background:repeating-linear-gradient(90deg,#4a3566 0 58px,#41305c 58px 60px),
linear-gradient(#55407a,#3a2a5c);border:2px solid #6d54b8}
.platform:before{content:"";position:absolute;inset:0;opacity:.55;
background:radial-gradient(3px 3px at 18% 72%,#fff 40%,transparent 41%),
radial-gradient(2px 2px at 32% 84%,#fff 40%,transparent 41%),
radial-gradient(4px 4px at 66% 78%,#fff 40%,transparent 41%),
radial-gradient(2px 2px at 82% 66%,#fff 40%,transparent 41%),
radial-gradient(3px 3px at 50% 90%,#fff 40%,transparent 41%),
radial-gradient(2px 2px at 8% 55%,#fff 40%,transparent 41%),
radial-gradient(3px 3px at 92% 86%,#fff 40%,transparent 41%)}
.platform .chalk{position:absolute;top:10px;left:14px;font-family:ui-monospace,monospace;
color:rgba(255,255,255,.75);font-size:13px;letter-spacing:1px}
.barbell{position:relative;display:flex;align-items:center;justify-content:center;min-height:150px}
.bar{height:9px;flex:1;background:linear-gradient(#e9e4ff,#8f83c4);border-radius:5px;min-width:26px}
.side{display:flex;align-items:center;gap:3px}
.plate{border-radius:7px;display:flex;align-items:center;justify-content:center;
font-size:11px;font-weight:800;color:#17102e;border:2px solid rgba(255,255,255,.35)}
.big{font-size:clamp(44px,8vw,68px);font-weight:800;line-height:1;color:#fff}
.big small{font-size:20px;color:#a78bfa}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:12px}
.stat{background:rgba(20,12,44,.6);border:1px solid rgba(167,139,250,.3);border-radius:16px;padding:13px}
.stat .v{font-size:30px;font-weight:800}.stat .k{color:#c4b5fd;font-size:12px;
text-transform:uppercase;letter-spacing:1.4px;margin-top:3px}
input[type=range]{width:100%;accent-color:#a78bfa;height:34px}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.pill{border:1px solid #4c3a86;background:#1d1438;color:#e6defc;border-radius:999px;
padding:6px 13px;font-size:13px}.pill b{color:#a78bfa}
button.act{cursor:pointer;border:0;border-radius:999px;padding:10px 20px;font-weight:800;
background:linear-gradient(90deg,#a78bfa,#f0abfc);color:#1c1038}
button.barbtn{cursor:pointer;border:1px solid #4c3a86;background:#1d1438;color:#c4b5fd;
border-radius:999px;padding:7px 15px;font-weight:700}
button.barbtn.on{background:#a78bfa;color:#1c1038}
.tbar{display:grid;grid-template-columns:minmax(86px,120px) 1fr 38px;gap:10px;align-items:center;margin:8px 0}
.track{height:13px;border-radius:99px;background:#241747;overflow:hidden}
.fill{height:100%;border-radius:99px;background:linear-gradient(90deg,#7c5cd6,#a78bfa,#f0abfc)}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{padding:7px 6px;text-align:left;border-bottom:1px solid rgba(167,139,250,.18);white-space:nowrap}
th{color:#c4b5fd;text-transform:uppercase;font-size:11px;letter-spacing:1.2px}
.scroll{overflow-x:auto}.miss{color:#fda4af}.ok{color:#86efac}
textarea{width:100%;min-height:86px;border-radius:14px;border:1px solid #4c3a86;
background:#160e30;color:#f3efff;padding:11px;font-family:ui-monospace,monospace;font-size:12.5px}
input[type=number]{width:92px;border-radius:10px;border:1px solid #4c3a86;background:#160e30;
color:#f3efff;padding:8px}
.note{color:#a794d8;font-size:13px;line-height:1.55}.err{color:#fda4af;min-height:18px}
label{color:#c4b5fd;font-size:13px;font-weight:700}
</style>
</head>
<body>
<div class="wrap">
<header>
<div><h1><span class="n">ARA 1714</span> · <span data-i18n="title"></span></h1>
<p class="sub" data-i18n="subtitle"></p></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
</nav>
</header>

<div class="grid">
<section class="card">
<h2 data-i18n="loadLab"></h2>
<div class="platform"><span class="chalk" data-i18n="chalkNote"></span>
<div class="barbell" id="barbell"></div></div>
<div class="row" style="justify-content:space-between;margin-top:14px">
<div class="big"><span id="loadVal">100</span><small> kg</small></div>
<div class="row"><label data-i18n="bar"></label>
<button class="barbtn on" data-bar="20">20 kg</button>
<button class="barbtn" data-bar="15">15 kg</button></div></div>
<label data-i18n="targetLoad"></label>
<input type="range" id="load" min="20" max="200" step="1" value="100">
<p class="note"><span data-i18n="platesSide"></span>: <b id="platesTxt"></b></p>
<h2 data-i18n="warmup"></h2><div class="row" id="warmup"></div>
</section>

<section class="card">
<h2 data-i18n="indicators"></h2>
<div class="stats" id="stats"></div>
<h2 style="margin-top:20px" data-i18n="attemptPlan"></h2>
<div id="plan"></div>
<h2 style="margin-top:20px" data-i18n="zones"></h2>
<div class="row" id="zones"></div>
</section>

<section class="card">
<h2 data-i18n="technique"></h2><div id="tech"></div>
<p class="note"><span data-i18n="weakest"></span>: <b id="weakest"></b></p>
<h2 style="margin-top:18px" data-i18n="faults"></h2>
<div class="row" id="faults"></div>
</section>

<section class="card">
<h2 data-i18n="analyze"></h2>
<p class="note" data-i18n="pasteHint"></p>
<textarea id="json" spellcheck="false"></textarea>
<div class="row" style="margin-top:10px">
<label><span data-i18n="bodyweight"></span>
<input type="number" id="bw" value="73" min="30" max="250"></label>
<button class="act" id="go" data-i18n="analyze"></button></div>
<p class="err" id="err"></p>
<p class="note" data-i18n="limits"></p>
</section>
</div>

<section class="card" style="margin-top:16px">
<h2 data-i18n="log"></h2>
<div class="scroll"><table><thead><tr>
<th data-i18n="date"></th><th data-i18n="lift"></th><th data-i18n="weight"></th>
<th data-i18n="setsReps"></th><th data-i18n="result"></th><th>RPE</th>
</tr></thead><tbody id="tbody"></tbody></table></div>
</section>
</div>
<script>
const I18N={
en:{title:"Olympic Lifting Notebook",subtitle:"Snatch and clean-and-jerk technique and load notebook — best lifts, total, make rate, plate loading and warm-up ramps, all on your machine.",
loadLab:"Platform · load lab",chalkNote:"CHALK UP · PLATFORM 4",bar:"Bar",targetLoad:"Target load",
platesSide:"Plates per side",warmup:"Warm-up ramp",indicators:"Notebook indicators",
total:"Total",snatchBest:"Snatch best",cjBest:"Clean & jerk best",makeRate:"Make rate",
volume:"Volume",sessions:"Sessions",perBodyweight:"× bodyweight",attemptPlan:"Attempt plan",
opener:"Opener",second:"Second",third:"Third",zones:"Intensity zones (reps)",
z_under_70:"<70%",z_70_80:"70–80%",z_80_90:"80–90%",z_90_plus:"90%+",
technique:"Technique phases (1–5)",weakest:"Weakest phase",faults:"Recurring faults",
analyze:"Analyze my log",pasteHint:"Paste entries as JSON: a list, or {\"entries\":[...]} with date, lift, weight_kg, reps, sets, made, rpe, technique, faults.",
bodyweight:"Bodyweight (kg)",log:"Training log",date:"Date",lift:"Lift",weight:"Weight",
setsReps:"Sets × reps",result:"Result",made:"Made",missed:"Missed",
limits:"Local and private: nothing leaves 127.0.0.1. A notebook, not a coach or medical advice — learn technique with a qualified coach and stop if something hurts.",
setup:"Setup",pull:"Pull",turnover:"Turnover",catch:"Catch",recovery:"Recovery",
l_snatch:"Snatch",l_clean_jerk:"Clean & jerk",l_power_snatch:"Power snatch",l_power_clean:"Power clean",
l_clean:"Clean",l_jerk:"Jerk",l_front_squat:"Front squat",l_back_squat:"Back squat",
f_early_arm_bend:"Early arm bend",f_bar_away:"Bar away",f_slow_turnover:"Slow turnover",
f_soft_catch:"Soft catch",f_forward_jump:"Forward jump",f_press_out:"Press-out",
f_shallow_dip:"Shallow dip",f_split_short:"Short split",f_heels_lift:"Heels lift",
f_hips_rise_early:"Hips rise early"},
pt:{title:"Caderno de Levantamento Olímpico",subtitle:"Caderno de técnica e carga do arranco e do arremesso — melhores marcas, total, taxa de acertos, montagem de anilhas e aquecimento, tudo na sua máquina.",
loadLab:"Plataforma · laboratório de carga",chalkNote:"MAGNÉSIO · PLATAFORMA 4",bar:"Barra",targetLoad:"Carga alvo",
platesSide:"Anilhas por lado",warmup:"Rampa de aquecimento",indicators:"Indicadores do caderno",
total:"Total",snatchBest:"Melhor arranco",cjBest:"Melhor arremesso",makeRate:"Taxa de acertos",
volume:"Volume",sessions:"Sessões",perBodyweight:"× peso corporal",attemptPlan:"Plano de tentativas",
opener:"Abertura",second:"Segunda",third:"Terceira",zones:"Zonas de intensidade (reps)",
z_under_70:"<70%",z_70_80:"70–80%",z_80_90:"80–90%",z_90_plus:"90%+",
technique:"Fases da técnica (1–5)",weakest:"Fase mais fraca",faults:"Falhas recorrentes",
analyze:"Analisar meu registro",pasteHint:"Cole as entradas em JSON: uma lista, ou {\"entries\":[...]} com date, lift, weight_kg, reps, sets, made, rpe, technique, faults.",
bodyweight:"Peso corporal (kg)",log:"Registro de treino",date:"Data",lift:"Levantamento",weight:"Peso",
setsReps:"Séries × reps",result:"Resultado",made:"Acertou",missed:"Errou",
limits:"Local e privado: nada sai de 127.0.0.1. É um caderno, não um treinador nem conselho médico — aprenda a técnica com um treinador qualificado e pare se algo doer.",
setup:"Posição inicial",pull:"Puxada",turnover:"Virada",catch:"Recepção",recovery:"Recuperação",
l_snatch:"Arranco",l_clean_jerk:"Arremesso",l_power_snatch:"Arranco de força",l_power_clean:"Clean de força",
l_clean:"Clean",l_jerk:"Jerk",l_front_squat:"Agachamento frontal",l_back_squat:"Agachamento costas",
f_early_arm_bend:"Braço dobra cedo",f_bar_away:"Barra longe",f_slow_turnover:"Virada lenta",
f_soft_catch:"Recepção mole",f_forward_jump:"Salto para frente",f_press_out:"Press-out",
f_shallow_dip:"Dip curto",f_split_short:"Split curto",f_heels_lift:"Calcanhar sobe",
f_hips_rise_early:"Quadril sobe cedo"},
es:{title:"Cuaderno de Halterofilia Olímpica",subtitle:"Cuaderno de técnica y carga de arrancada y dos tiempos — mejores marcas, total, tasa de aciertos, montaje de discos y calentamiento, todo en tu máquina.",
loadLab:"Plataforma · laboratorio de carga",chalkNote:"MAGNESIO · PLATAFORMA 4",bar:"Barra",targetLoad:"Carga objetivo",
platesSide:"Discos por lado",warmup:"Rampa de calentamiento",indicators:"Indicadores del cuaderno",
total:"Total",snatchBest:"Mejor arrancada",cjBest:"Mejor dos tiempos",makeRate:"Tasa de aciertos",
volume:"Volumen",sessions:"Sesiones",perBodyweight:"× peso corporal",attemptPlan:"Plan de intentos",
opener:"Apertura",second:"Segundo",third:"Tercero",zones:"Zonas de intensidad (reps)",
z_under_70:"<70%",z_70_80:"70–80%",z_80_90:"80–90%",z_90_plus:"90%+",
technique:"Fases de la técnica (1–5)",weakest:"Fase más débil",faults:"Fallos recurrentes",
analyze:"Analizar mi registro",pasteHint:"Pega las entradas en JSON: una lista, o {\"entries\":[...]} con date, lift, weight_kg, reps, sets, made, rpe, technique, faults.",
bodyweight:"Peso corporal (kg)",log:"Registro de entrenamiento",date:"Fecha",lift:"Levantamiento",weight:"Peso",
setsReps:"Series × reps",result:"Resultado",made:"Válido",missed:"Nulo",
limits:"Local y privado: nada sale de 127.0.0.1. Es un cuaderno, no un entrenador ni consejo médico — aprende la técnica con un entrenador cualificado y para si algo duele.",
setup:"Posición inicial",pull:"Tirón",turnover:"Giro",catch:"Recepción",recovery:"Recuperación",
l_snatch:"Arrancada",l_clean_jerk:"Dos tiempos",l_power_snatch:"Arrancada de fuerza",l_power_clean:"Cargada de fuerza",
l_clean:"Cargada",l_jerk:"Envión",l_front_squat:"Sentadilla frontal",l_back_squat:"Sentadilla trasera",
f_early_arm_bend:"Brazo se dobla pronto",f_bar_away:"Barra lejos",f_slow_turnover:"Giro lento",
f_soft_catch:"Recepción blanda",f_forward_jump:"Salto adelante",f_press_out:"Press-out",
f_shallow_dip:"Dip corto",f_split_short:"Split corto",f_heels_lift:"Talones suben",
f_hips_rise_early:"Cadera sube pronto"}};
let lang=localStorage.getItem("ara1714-lang")||"en";
if(!I18N[lang])lang="en";
let data=null,barKg=20;
const $=id=>document.getElementById(id),t=()=>I18N[lang];
const PLATES=[25,20,15,10,5,2.5,2,1.5,1.25,1,.5];
const COLORS={25:"#f87171",20:"#60a5fa",15:"#facc15",10:"#4ade80",5:"#f8fafc",2.5:"#fda4af",2:"#93c5fd",1.5:"#fde68a",1.25:"#c4b5fd",1:"#86efac",.5:"#e2e8f0"};
function platesFor(w){let rest=(w-barKg)/2,out=[];for(const p of PLATES){while(rest>=p-1e-9){out.push(p);rest=Math.round((rest-p)*100)/100}}return out}
function drawBar(){
 const w=+$("load").value;$("loadVal").textContent=w;
 const ps=platesFor(w);
 $("platesTxt").textContent=ps.length?ps.join(" + ")+" kg":"—";
 const side=rev=>ps.slice(rev?0:0).map(p=>{
   const h=44+p*3.4,wd=p>=10?26:p>=2.5?19:14;
   return `<div class="plate" style="height:${h}px;width:${wd}px;background:${COLORS[p]}">${p}</div>`}).join("");
 $("barbell").innerHTML=`<div class="side" style="flex-direction:row-reverse">${side(1)}</div><div class="bar"></div><div class="side">${side(0)}</div>`;
 const steps=[];for(const pct of [0,40,55,70,80,88,94,100]){
   let load=pct===0?barKg:pct===100?w:Math.max(barKg,Math.round(w*pct/100));
   if(load<=w&&(!steps.length||load>steps[steps.length-1]))steps.push(load)}
 $("warmup").innerHTML=steps.map(s=>`<span class="pill"><b>${s} kg</b> · ${Math.round(s/w*100)}%</span>`).join("");
}
function stat(v,k){return `<div class="stat"><div class="v">${v}</div><div class="k">${k}</div></div>`}
function render(){
 document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(el=>el.textContent=t()[el.dataset.i18n]||"");
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 drawBar();if(!data)return;const d=data;
 $("stats").innerHTML=
  stat((d.total_kg??"—")+" kg",t().total)+stat((d.best_kg.snatch??"—")+" kg",t().snatchBest)+
  stat((d.best_kg.clean_jerk??"—")+" kg",t().cjBest)+stat(d.make_rate_pct+"%",t().makeRate)+
  stat(d.volume_kg.toLocaleString()+" kg",t().volume)+stat(d.sessions,t().sessions)+
  stat((d.total_per_bodyweight??"—")+t().perBodyweight,t().total);
 $("plan").innerHTML=Object.entries(d.attempt_plan).map(([lift,plan])=>
  `<div class="row" style="margin:6px 0"><span class="pill"><b>${t()["l_"+lift]}</b></span>`+
  plan.map(a=>`<span class="pill">${t()[a.attempt]} <b>${a.weight_kg} kg</b> · ${a.pct}%</span>`).join("")+"</div>").join("");
 $("zones").innerHTML=Object.entries(d.zones_reps).map(([z,n])=>
  `<span class="pill">${t()["z_"+z]} <b>${n}</b></span>`).join("");
 $("tech").innerHTML=Object.entries(d.technique_avg).map(([p,v])=>
  `<div class="tbar"><span>${t()[p]}</span><div class="track"><div class="fill" style="width:${(v||0)/5*100}%"></div></div><b>${v??"—"}</b></div>`).join("");
 $("weakest").textContent=d.weakest_phase?t()[d.weakest_phase]:"—";
 $("faults").innerHTML=Object.entries(d.faults).map(([f,n])=>
  `<span class="pill">${t()["f_"+f]||f} <b>×${n}</b></span>`).join("")||"—";
 $("tbody").innerHTML=d.log.map(e=>`<tr><td>${e.date}</td><td>${t()["l_"+e.lift]||e.lift}</td>
  <td><b>${e.weight_kg} kg</b></td><td>${e.sets||1} × ${e.reps||1}</td>
  <td class="${e.made===false?"miss":"ok"}">${e.made===false?t().missed:t().made}</td>
  <td>${e.rpe??"—"}</td></tr>`).join("");
}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{
 lang=b.dataset.lang;localStorage.setItem("ara1714-lang",lang);render()});
document.querySelectorAll("[data-bar]").forEach(b=>b.onclick=()=>{
 barKg=+b.dataset.bar;
 document.querySelectorAll("[data-bar]").forEach(x=>x.classList.toggle("on",x===b));
 if(+$("load").value<barKg)$("load").value=barKg;drawBar()});
$("load").oninput=drawBar;
$("go").onclick=async()=>{
 $("err").textContent="";
 try{const parsed=JSON.parse($("json").value);
  const entries=Array.isArray(parsed)?parsed:parsed.entries;
  const r=await fetch("/api/notebook",{method:"POST",headers:{"Content-Type":"application/json"},
   body:JSON.stringify({entries,bodyweight_kg:+$("bw").value})});
  const j=await r.json();if(!r.ok)throw new Error(j.error||r.status);
  data=j;render();
 }catch(e){$("err").textContent="⚠ "+e.message}};
fetch("/api/demo").then(r=>r.json()).then(j=>{data=j;
 $("json").value=JSON.stringify({entries:j.log.slice(0,4)},null,1);render()});
render();
</script>
</body>
</html>
"""
