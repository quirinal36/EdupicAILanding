const fs=require('fs'),path=require('path'),mods=path.join(require('os').homedir(),'workspace/LecoRoom/node_modules')
const js=require(mods+'/esbuild').buildSync({entryPoints:['viewer.js'],bundle:true,nodePaths:[mods],minify:true,write:false}).outputFiles[0].text
fs.writeFileSync('Hanbit-360.html',`<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>한빛베이커리 | 1호 홀케이크 박스</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#50252b;font:14px 'Malgun Gothic',sans-serif;background:#faf3e9}main{display:grid;grid-template-columns:1fr 320px;height:100dvh}
#stage{position:relative;background:radial-gradient(ellipse at 55% 46%,#fff8e9,#eed8cc);overflow:hidden;min-height:0}
canvas{display:block}aside{align-self:center;padding:28px}h1{font-size:20px;letter-spacing:-1px;margin:12px 0}em{font:italic 22px Georgia;color:#91233d}
p{line-height:1.8;color:#765c56;font-size:13px}button{font:inherit;color:inherit;padding:11px 10px;background:transparent;border:1px solid #d4b5a9;border-radius:8px;cursor:pointer}button:hover{background:#f0dbcc}#spin{background:#8f1e37;color:white}nav{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:20px 0}#spin{grid-column:span 2}input{width:100%;accent-color:#952336;margin:15px 0}output{float:right}#hint{position:absolute;bottom:15px;width:100%;text-align:center;font-size:12px;pointer-events:none}hr{border:none;border-top:1px solid #ddc5b5;margin:20px 0}
@media(max-width:740px){main{grid-template-columns:1fr;grid-template-rows:56dvh auto}aside{padding:16px 24px}h1{font-size:20px;margin:5px 0}nav{margin:10px 0}em{font-size:17px}button{padding:7px}hr{margin:8px 0}}
</style><main><div id="stage"><div id="hint">모델을 불러오는 중입니다. WebGL 지원 브라우저에서 열어 주세요.</div></div>
<aside><em>Strawberry & Cream</em><h1>한빛베이커리 홀케이크 상자</h1><p>1호용 종이 상자 시안 · 분리형 뚜껑</p>
<nav><button id="front">정면</button><button id="top">윗면</button><button id="bottom">바닥</button><button id="spin">자동 회전</button><button id="reset">초기화</button></nav>
<label for="lift">뚜껑 열기</label><output id="value">0%</output><input type="range" min="0" max="100" value="0" id="lift"><hr>
<p>본체　200 × 200 × 150 mm<br>뚜껑　204 × 204 × 55 mm</p><p>가정 치수입니다. 제작 전 받침판 크기와 케이크 높이, 종이 두께를 확인해 주세요.</p></aside></main>
<!-- ${fs.readFileSync(mods+'/three/LICENSE','utf8')} -->
<script id="data" type="application/octet-stream">${fs.readFileSync('Hanbit.glb').toString('base64')}</script><script>${js}</script></html>`)

