import * as T from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
// Погляди зсередини: [поверх, камера x, відстань від тильної стіни, висота, ціль x, d, z]
const IN={kitchen:['F1',3.35,6.9,1.6,3.9,2.4,1.2],living:['F1',2.3,3.75,1.6,4.2,6.4,1.0],bath1:['F1',1.35,1.95,1.6,.4,.6,1.0],kids:['F2',3.98,3.75,4.65,4.55,7.2,4.0],master:['F2',2.6,2.7,4.65,.8,5.6,4.0],bath2:['F2',1.35,1.95,4.65,.4,.6,4.05],lounge:['F3',4.9,2.8,7.7,1.2,5.8,7.0],gym:['F0',2.6,1.4,-.7,4.1,5.6,-1.5],shop:['F0',3.2,3.6,-.7,.6,5.9,-1.3],laundry:['F0',2.0,1.85,-.75,.75,.3,-1.45]};
window.startViewer=function(box,status,onPick){
 const w=()=>box.clientWidth,h=()=>box.clientHeight;
 let r;try{r=new T.WebGLRenderer({antialias:true})}catch(e){status('Браузер не підтримує 3D-графіку. Дивись рендери й креслення.');return null}
 r.setPixelRatio(Math.min(devicePixelRatio,2));r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.0;box.appendChild(r.domElement);
 r.domElement.tabIndex=0;r.domElement.setAttribute('aria-label','3D-модель котеджу');
 const s=new T.Scene();s.background=new T.Color(0xd9d5cc);
 const pm=new T.PMREMGenerator(r);s.environment=pm.fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=.75;
 const sun=new T.DirectionalLight(0xfff0dd,1.6);sun.position.set(6,14,18);s.add(sun);
 const cam=new T.PerspectiveCamera(42,1,.05,120),c=new OrbitControls(cam,r.domElement);c.enableDamping=true;c.maxDistance=45;
 let G={},floor='F1',ceil=false,door=false,dirty=60,sel=null;
 const draw=()=>{requestAnimationFrame(draw);if(c.update())dirty=2;if(dirty>0){r.render(s,cam);dirty--}};
 const size=()=>{r.setSize(w(),h());cam.aspect=w()/Math.max(1,h());cam.updateProjectionMatrix();dirty=3};
 const ro=new ResizeObserver(size);ro.observe(box);size();
 const Y={F0:-2.25,F1:0,F2:3.05,F3:6.1};
 function vis(){for(const k in G){const n=k.slice(-1);let v;
   if(floor==='ALL')v=true;else if(k==='EXT')v=false;else if(k[0]==='F')v=k===floor;else if(k[0]==='C')v=ceil&&'F'+n===floor;else v=floor==='F1';
   if(k==='DOORO')v=v&&door;if(k==='DOORC')v=v&&!door;G[k].visible=v}clear();dirty=3}
 function clear(){if(sel){sel.forEach(([m,o])=>m.material=o);sel=null}}
 const api={
  floor(f){floor=f;ceil=f==='ALL';vis();if(f==='ALL'){cam.position.set(9,7,24);c.target.set(2.8,3.2,5)}else{cam.position.set(2.9,Y[f]+11.5,11.5);c.target.set(2.8,Y[f]+.6,4.1)}cam.fov=42;cam.updateProjectionMatrix();dirty=5},
  inside(k){const v=IN[k];floor=v[0];ceil=true;vis();cam.position.set(v[1],v[3],v[2]);const p=new T.Vector3(v[4],v[6],v[5]).sub(cam.position).setLength(.6);c.target.copy(cam.position).add(p);cam.fov=68;cam.updateProjectionMatrix();dirty=5},
  door(){door=!door;vis();return door}};
 const ray=new T.Raycaster();let dn;
 r.domElement.addEventListener('pointerdown',e=>{dn=[e.clientX,e.clientY]});
 r.domElement.addEventListener('pointerup',e=>{if(!dn||Math.hypot(e.clientX-dn[0],e.clientY-dn[1])>6)return;
  const b=r.domElement.getBoundingClientRect();ray.setFromCamera(new T.Vector2((e.clientX-b.left)/b.width*2-1,1-(e.clientY-b.top)/b.height*2),cam);
  const vs=[];s.traverseVisible(o=>o.isMesh&&vs.push(o));const h=ray.intersectObjects(vs,false)[0];clear();dirty=3;if(!h){onPick('');return}
  let o=h.object;while(o&&!(o.userData&&o.userData.n))o=o.parent;if(!o){onPick('');return}
  sel=[];o.traverse(m=>{if(m.isMesh){sel.push([m,m.material]);m.material=m.material.clone();if(m.material.emissive){m.material.emissive=new T.Color(0xc46a3a);m.material.emissiveMap=null;m.material.emissiveIntensity=.45}}});
  onPick(o.userData.n)});
 const b=atob(window.COTTAGE_GLB),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);window.COTTAGE_GLB=null;
 const L=new GLTFLoader();L.setMeshoptDecoder(MeshoptDecoder);
 L.parse(u.buffer,'',g=>{s.add(g.scene);g.scene.traverse(o=>{if(/^(F\d|C\d|EXT|DOOR[CO])$/.test(o.name))G[o.name]=o;if(o.isMesh){o.material.side=T.DoubleSide;if(o.material.map)o.material.map.anisotropy=4;if(o.material.transparent||o.material.opacity<1){o.material.transparent=true;o.material.depthWrite=false}}});
  api.floor('F1');status('');draw();window.viewerReady=Object.keys(G)},e=>status('Модель не завантажилась: '+e.message));
 return api};
