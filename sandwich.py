

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="ROSY'S DELI", layout="wide")

HTML = r"""
<!doctype html>
<html>
<head>
<meta charset='utf-8'>
<meta name='viewport' content='width=device-width, initial-scale=1'>
<style>
body{margin:0;font-family:Arial,sans-serif;background:#f5e3c3;overflow:hidden}
#game{height:100vh;position:relative;background:linear-gradient(#f8e7be,#ddb56b)}
.top{display:flex;justify-content:space-between;padding:14px;background:#5c2c06;color:#fff}
.score{font-weight:bold}
.center{display:flex;justify-content:space-between;align-items:flex-end;height:70vh;padding:20px}
.customer,.rosy{width:180px;text-align:center}
.avatar{font-size:90px}
.board{background:#fff7ea;border-radius:18px;padding:18px;min-width:380px;box-shadow:0 8px 20px rgba(0,0,0,.2)}
.stack{min-height:180px;display:flex;flex-direction:column-reverse;align-items:center;gap:4px}
.layer{width:260px;padding:8px;border-radius:999px;text-align:center;font-weight:bold;border:2px solid rgba(0,0,0,.15)}
.bread{background:#d7a04b}.turkey{background:#d48d8d}.cheese{background:#f6d54a}
.lettuce{background:#66bb66}.tomato{background:#ef5a5a}.mayo{background:#faf7e8}
.controls{position:absolute;left:0;right:0;bottom:18px;display:flex;justify-content:center;gap:10px;flex-wrap:wrap}
button{border:none;border-radius:12px;padding:12px 14px;font-size:16px;cursor:pointer}
.ing{background:#fff}.serve{background:#2ca24f;color:#fff}.redo{background:#cc4a3d;color:#fff}
.ticket{background:#fff;border-radius:14px;padding:12px;margin-bottom:10px}
.timer{height:14px;background:#ddd;border-radius:99px;overflow:hidden}
.bar{height:100%;background:#32a852;width:100%;transition:width .2s linear}
</style>
</head>
<body>
<div id='game'>
<div class='top'>
<div class='score'>ROSY'S DELI</div>
<div>💰 $<span id='score'>0</span> &nbsp; ❤️ <span id='lives'>3</span></div>
</div>
<div style='padding:10px 20px'><div class='timer'><div class='bar' id='bar'></div></div></div>
<div class='center'>
<div class='customer'>
<div class='avatar'>🧍</div>
<div id='speech'>I'd like a sandwich!</div>
</div>
<div class='board'>
<div class='ticket'><b>ORDER:</b> <span id='order'></span></div>
<div class='stack' id='stack'></div>
</div>
<div class='rosy'>
<div class='avatar'>👨‍🍳</div>
<div><b>ROSY</b></div>
<div style='color:#b22222'>deli legend</div>
</div>
</div>
<div class='controls' id='controls'></div>
</div>
<script>
const ingredients=['bread','turkey','cheese','lettuce','tomato','mayo'];
const recipes=[
{name:'Turkey Club', items:['bread','turkey','cheese','lettuce','tomato','mayo']},
{name:'Simple Melt', items:['bread','cheese','mayo']},
{name:'Fresh Veggie', items:['bread','lettuce','tomato','mayo']}
];
const emoji={bread:'🍞',turkey:'🍗',cheese:'🧀',lettuce:'🥬',tomato:'🍅',mayo:'🥛'};
let score=0,lives=3,current=[],order=null,time=30,timer;
function pickOrder(){order=recipes[Math.floor(Math.random()*recipes.length)];document.getElementById('order').textContent=order.name+' → '+order.items.map(i=>emoji[i]).join(' ');current=[];render();resetTimer();}
function render(){
const s=document.getElementById('stack'); s.innerHTML='';
current.forEach(i=>{const d=document.createElement('div');d.className='layer '+i;d.innerHTML=emoji[i]+' '+i;s.appendChild(d)});
document.getElementById('score').textContent=score;
document.getElementById('lives').textContent=lives;
}
function add(i){current.push(i);render();}
function serve(){
if(JSON.stringify(current.sort())===JSON.stringify([...order.items].sort())){score+=10;alert('Perfect sandwich! +$10')}else{lives--;alert('Wrong order!')}
if(lives<=0){alert('Rosy closed shop! Final score $'+score); score=0; lives=3;}
pickOrder(); render();
}
function reset(){current=[];render();}
function resetTimer(){clearInterval(timer);time=30;timer=setInterval(()=>{time-=0.1;let pct=(time/30)*100;document.getElementById('bar').style.width=pct+'%'; if(pct<35)document.getElementById('bar').style.background='#d9534f'; if(time<=0){clearInterval(timer); lives--; if(lives<=0){alert('Out of customers!'); score=0; lives=3;} pickOrder(); render();}},100)}
const c=document.getElementById('controls');
ingredients.forEach(i=>{const b=document.createElement('button');b.className='ing';b.innerHTML=emoji[i]+' '+i;b.onclick=()=>add(i);c.appendChild(b)});
let s=document.createElement('button');s.className='serve';s.textContent='🥪 SERVE';s.onclick=serve;c.appendChild(s);
let r=document.createElement('button');r.className='redo';r.textContent='🗑 REDO';r.onclick=reset;c.appendChild(r);
pickOrder();
</script>
</body>
</html>
"""

components.html(HTML, height=900, scrolling=False)
