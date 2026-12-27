const $ = id => document.getElementById(id);
const courses = [
  ['엑셀 보고서 자동화','매주 받는 엑셀 파일을 한데 모아, 보고서에 넣을 요약표를 자동으로 만듭니다.','전주 시민대학 · 엑셀 자동화'],
  ['말로 만드는 첫 웹페이지','AI에 원하는 화면을 설명하고 코드를 수정한 뒤, 완성한 페이지를 배포합니다.','일반인 대상 · 디자인부터 배포까지'],
  ['기획안 한 장으로 홍보 영상 만들기','행사 소개문을 짧은 대본으로 바꾸고 자막을 입혀 홍보 영상을 완성합니다.','한국농업연구원 · 업무 자동화 및 영상 편집']
];
const buttons = [...document.querySelectorAll('.topics button')];
const drafts = [];
let selected, timer;
function updateMail(){
  $('mail').href='mailto:leehg@letscoding.kr?subject='+encodeURIComponent('[강의 문의] '+buttons[selected].textContent)+'&body='+encodeURIComponent($('draft').value);
}
function select(i){
  if(selected!==undefined) drafts[selected]=$('draft').value;
  selected=i;
  buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
  ['course','desc','case'].forEach((id,j)=>$(id).textContent=(j===2?'관련 강의　':'')+courses[i][j]);
  $('draft').value=drafts[i]??('이형구 강사님, '+buttons[i].textContent+' 강의를 문의드립니다.\n기관명 / 담당자명: \n교육 대상 / 인원: \n희망 일정 / 장소: \n실습하고 싶은 업무: ');
  updateMail();
}
buttons.forEach((b,i)=>b.onclick=()=>select(i));
$('draft').oninput=updateMail;
select(0);
const video=document.querySelector('video');
$('length').textContent='0:20';
$('watch').onclick=async()=>{
  $('movie').showModal();
  try{await video.play()}catch{video.controls=true}
};
$('movie').onclose=()=>video.pause();
document.querySelectorAll('dialog').forEach(d=>{
  d.querySelector('button').onclick=()=>d.close();
  d.onclick=e=>{if(e.target===d)d.close()};
});
function notice(message){
  clearTimeout(timer);
  $('notice').textContent=message;
  timer=setTimeout(()=>$('notice').textContent='',3000);
}
async function copyText(value){
  try{await navigator.clipboard.writeText(value);notice('복사했습니다.')}
  catch{prompt('아래 내용을 복사하세요.',value)}
}
$('copy').onclick=()=>copyText($('draft').value);
const online=/^https?:$/.test(location.protocol)&&!['localhost','127.0.0.1','[::1]'].includes(location.hostname);
const address=location.origin+location.pathname.replace(/index\.html$/,'');
const contact='이형구 | ㈜렛츠코딩 대표 · AI·AX 강사\n010-5679-0072\nleehg@letscoding.kr';
$('shareBtn').onclick=async()=>{
  if(navigator.share){
    try{await navigator.share({title:document.title,text:contact,...(online?{url:address}:{})});return}
    catch(e){if(e.name==='AbortError')return}
  }
  copyText(online?address:contact);
};
$('qrBtn').onclick=()=>{
  $('codeTitle').textContent=online?'전자명함 열기':'연락처 저장';
  $('link').textContent=online?address:'이형구 · 010-5679-0072';
  const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
  if(online){
    const qr=new CardQR(-1,0);
    qr.addData(address);
    qr.make();
    const n=qr.getModuleCount(),size=n+8;
    canvas.width=canvas.height=size*10;
    ctx.fillStyle='white';ctx.fillRect(0,0,canvas.width,canvas.height);
    ctx.fillStyle='#102632';
    for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(qr.isDark(r,c))ctx.fillRect((c+4)*10,(r+4)*10,10,10);
  }else{
    const img=new Image();
    img.onload=()=>{canvas.width=canvas.height=img.width;ctx.drawImage(img,0,0)};
    img.src='contact.png';
  }
  $('code').showModal();
};
