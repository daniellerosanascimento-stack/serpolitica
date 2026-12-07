exec(open('v6.py').read())
h=open('../public/ser-politica.html').read()
css="<style>.wrap{position:relative;touch-action:pan-y;padding-bottom:10px}#fx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:0}.wrap.live #fx{opacity:1}.wrap.live #brand{opacity:0}</style></head>"
js="""<script>(()=>{
if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const w=document.querySelector('.wrap'),t=document.querySelector('#brand'),c=document.createElement('canvas');c.id='fx';c.setAttribute('aria-hidden','true');w.append(c);
const gl=c.getContext('webgl',{premultipliedAlpha:true});if(!gl)return;
const VS='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const FS=`precision highp float;varying vec2 v;uniform sampler2D tx;uniform vec2 res,m;uniform float k,r,tilt,time;
float rnd(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 px=v*res,d=px-m;
vec2 e=vec2(d.x+d.y*tilt,d.y);
float f=exp(-dot(e/vec2(r*.62,r*1.15),e/vec2(r*.62,r*1.15)))*k;
vec2 s=px-d*vec2(.5,.16)*f;
float n=rnd(floor(px)+fract(time)),n2=rnd(floor(px)*1.7+fract(time*1.3));
float core=exp(-dot(e/vec2(r*.3,r*.8),e/vec2(r*.3,r*.8)))*k;
s+=vec2((n-.5)*r*.22,(n2-.5)*r*.34)*core;
vec4 col=texture2D(tx,s/res);
float gone=step(n2+.002,smoothstep(.18,1.05,core));
gl_FragColor=col*(1.-gone);}`;
const sh=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(s);return s};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const a=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());
[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(p=>gl.texParameteri(gl.TEXTURE_2D,p,gl.CLAMP_TO_EDGE));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
const U=n=>gl.getUniformLocation(pr,n),u={res:U('res'),m:U('m'),k:U('k'),r:U('r'),tilt:U('tilt'),time:U('time')};
const o=document.createElement('canvas'),x=o.getContext('2d');
let P=null,mx=0,my=0,k=0,tilt=0,run=false;
function paint(){const W=w.clientWidth,H=w.clientHeight,q=Math.min(devicePixelRatio||1,1.5);
if(o.width!==Math.round(W*q)||o.height!==Math.round(H*q)){o.width=c.width=Math.round(W*q);o.height=c.height=Math.round(H*q)}
const s=getComputedStyle(t),wr=w.getBoundingClientRect(),tr=t.getBoundingClientRect(),th=t.offsetHeight;
x.setTransform(q,0,0,q,0,0);x.clearRect(0,0,W,H);
x.translate((tr.left+tr.right)/2-wr.left,(tr.top+tr.bottom)/2-wr.top);x.transform(1,0,Math.tan(-12*Math.PI/180),1,0,0);
x.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;x.fillStyle=s.color;x.textBaseline='alphabetic';
const mt=x.measureText(t.textContent.toUpperCase()),as=mt.fontBoundingBoxAscent,de=mt.fontBoundingBoxDescent;
x.fillText(t.textContent.toUpperCase(),-t.offsetWidth/2+parseFloat(s.paddingLeft),-th/2+(th-as-de)/2+as);
return q}
function frame(now){const q=paint();let tx=mx,ty=my;
if(P){const dx=P.x-mx;tx=mx+dx*.16;ty=my+(P.y-my)*.16;tilt+=(Math.max(-.6,Math.min(.6,dx/160))-tilt)*.08}
mx=tx;my=ty;k+=((P?1:0)-k)*.09;
gl.viewport(0,0,c.width,c.height);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,o);
gl.uniform2f(u.res,c.width,c.height);gl.uniform2f(u.m,mx*q,my*q);gl.uniform1f(u.k,k);gl.uniform1f(u.r,t.offsetHeight*.3*q);gl.uniform1f(u.tilt,tilt);gl.uniform1f(u.time,now/1000);
gl.drawArrays(gl.TRIANGLES,0,3);w.classList.add('live');
if(P||k>.01)requestAnimationFrame(frame);else{run=false;w.classList.remove('live')}}
const go=e=>{const b=w.getBoundingClientRect(),n={x:e.clientX-b.left,y:e.clientY-b.top};if(!P&&k<.05){mx=n.x;my=n.y}P=n;if(!run){run=true;requestAnimationFrame(frame)}};
const stop=()=>P=null;
['pointermove','pointerdown'].forEach(n=>w.addEventListener(n,go));['pointerleave','pointercancel'].forEach(n=>w.addEventListener(n,stop));
w.addEventListener('pointerup',e=>{if(e.pointerType!=='mouse')stop()});addEventListener('scroll',()=>{if(P&&!w.matches(':hover'))stop()},{passive:true});
})()</script></body>"""
h=h.replace('</head>',css,1).replace('</body>',js,1)
open('../public/ser-politica.html','w').write(h)
