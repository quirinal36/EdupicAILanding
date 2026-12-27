import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
const el=s=>document.getElementById(s),stage=el('stage'),scene=new T.Scene(),cam=new T.PerspectiveCamera(32,1,.005,8)
const renderer=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true})
renderer.setPixelRatio(Math.min(devicePixelRatio,2));stage.append(renderer.domElement)
const ctl=new OrbitControls(cam,renderer.domElement)
ctl.enablePan=false;ctl.enableDamping=true;ctl.minDistance=.19;ctl.maxDistance=1.6;ctl.autoRotateSpeed=1.6
scene.add(new T.HemisphereLight(0xfff9ef,0xffede2,2.22))
let light=new T.DirectionalLight(0xfffaf1,1.75);light.position.set(-3,6,4);scene.add(light)
let fill=new T.DirectionalLight(0xffffff,.67);fill.position.set(3,-2,-1);scene.add(fill)
let lid,orig,scale
function resize(){
 cam.aspect=stage.clientWidth/stage.clientHeight;cam.updateProjectionMatrix();renderer.setSize(stage.clientWidth,stage.clientHeight);scale=Math.max(1,1/cam.aspect)
}
function pose(x,y,z){ctl.autoRotate=false;el('spin').textContent='자동 회전';cam.position.copy(new T.Vector3(x,y,z).normalize().multiplyScalar((.68+.0019*Number(el('lift').value))*scale).add(ctl.target));ctl.update()}
function lift(){let v=Number(el('lift').value)/100;lid.position.y=orig+.13*v;cam.position.y+=.075+.065*v-ctl.target.y;ctl.target.y=.075+.065*v;el('value').textContent=Math.round(v*100)+'%';cam.position.sub(ctl.target).setLength((.68+.19*v)*scale).add(ctl.target)}
resize();window.onresize=()=>{resize();if(lid)lift()}
const buffer=Uint8Array.from(atob(el('data').textContent),s=>s.charCodeAt(0)).buffer
new GLTFLoader().parse(buffer,'',g=>{
 scene.add(g.scene);lid=g.scene.getObjectByName('lid');orig=lid.position.y
 g.scene.traverse(o=>{if(o.material?.map)o.material.map.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy())})
 ctl.target.y=.075;pose(.54,.76,1);el('hint').textContent='드래그로 회전  ·  휠 또는 두 손가락으로 확대'
 el('lift').oninput=lift
 el('spin').onclick=()=>{ctl.autoRotate=!ctl.autoRotate;el('spin').textContent=ctl.autoRotate?'회전 정지':'자동 회전'}
 el('reset').onclick=()=>{el('lift').value=0;lift();pose(.54,.76,1)}
 el('front').onclick=()=>pose(0,0,1);el('top').onclick=()=>pose(0,1,.00001)
 el('bottom').onclick=()=>pose(0,-1,.00001)
 renderer.setAnimationLoop(()=>{ctl.update();renderer.render(scene,cam)})
},console.error)
