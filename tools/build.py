#!/usr/bin/env python3
"""Maakt index.html uit de spelversie van claude.ai.

Het spel bouwt bij het starten eerst de hele wereld op. Op een telefoon duurt dat
soms tien seconden of meer, en zonder hulp zie je dan alleen een zwart scherm.
Dit script zet er een laadscherm voor: het spelscript start pas nadat het
laadscherm getekend is, en een fout bij het starten komt in beeld te staan.
Gebruik: python3 tools/build.py bron.html index.html
"""
import sys

src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()

LOADER = """<div id="bkLoad" style="position:fixed;inset:0;z-index:99;background:#100b08;color:#fbf1e3;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font:600 16px system-ui,sans-serif;text-align:center;padding:24px">
<div style="font:900 clamp(40px,12vw,72px)/.9 'Black Ops One',Impact,sans-serif;color:#ffc94a;letter-spacing:.03em;text-shadow:0 3px 0 #6a2d0c">BOOR<br>KEVER</div>
<div style="width:180px;height:10px;border-radius:5px;background:#0a0705;border:1px solid #3a2c21;overflow:hidden"><i style="display:block;height:100%;width:40%;border-radius:5px;background:linear-gradient(180deg,#ffd27a,#f5a01c);animation:bkl 1.6s ease-in-out infinite alternate"></i></div>
<div id="bkLoadMsg" style="color:#cdb8a0">De wereld wordt gegraven&hellip;</div>
<style>@keyframes bkl{from{transform:translateX(-10%)}to{transform:translateX(160%)}}</style>
</div>
<script>
window.__bkErr=function(m){var e=document.getElementById('bkLoadMsg');if(e){e.style.color='#ff8a7a';e.textContent='Het spel kon niet starten: '+m}};
window.addEventListener('error',function(ev){if(document.getElementById('bkLoad'))window.__bkErr(ev.message||'onbekende fout')});
</script>
"""

RUNNER = """<script>
(function(){
 function go(){var parts=document.querySelectorAll('script[type="text/bk-game"]');
  for(var k=0;k<parts.length;k++){var s=document.createElement('script');if(parts[k].id&&parts[k].id!=='bkGame')s.id=parts[k].id+'-run';s.text=parts[k].textContent;document.body.appendChild(s)}
  var t=setInterval(function(){var f=document.getElementById('fuelTxt'),l=document.getElementById('bkLoad');
   if(!l){clearInterval(t);return}if(f&&f.textContent){clearInterval(t);l.remove()}},150)}
 requestAnimationFrame(function(){setTimeout(go,30)});})();
</script>
"""

import re
# Alle uitvoerbare scripts (zonder type) wachten op het laadscherm en draaien daarna in hun
# oorspronkelijke volgorde. Een later script (sneltoetsen, coop) gebruikt functies uit het
# spelscript, dus het mag niet eerder draaien dan het spelscript zelf.
tags = list(re.finditer(r"(?m)^<script(\s[^>]*)?>", s))
run = [m for m in tags if "type=" not in (m.group(1) or "") and "src=" not in (m.group(1) or "")]
if not run:
    sys.exit("Geen spelscript gevonden")
for k, m in reversed(list(enumerate(run))):
    attrs = (m.group(1) or "")
    new = '<script type="text/bk-game" id="bkGame">' if k == 0 else '<script type="text/bk-game"%s>' % attrs
    s = s[:m.start()] + new + s[m.end():]

i = s.find('<div id="game">')
if i < 0:
    sys.exit('Kan <div id="game"> niet vinden')
s = s[:i] + LOADER + s[i:]

j = s.rfind("</body>")
s = (s[:j] + RUNNER + s[j:]) if j >= 0 else s + RUNNER
open(out, "w", encoding="utf-8").write(s)
print("index.html gebouwd")
