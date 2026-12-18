
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="For My Beautiful Sister 🌷",
    page_icon="🌻",
    layout="wide"
)

html_code = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:wght@400;600;700&family=Cormorant+Garamond:wght@400;600;700&display=swap" rel="stylesheet">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: linear-gradient(135deg,#f9e9e8,#fff8ee,#e6eee4);
    color: #67534c;
    overflow-x: hidden;
}

.main {
    min-height: 100vh;
    text-align: center;
    padding: 25px 12px;
    position: relative;
    overflow: hidden;
}

h1 {
    font-family: 'Great Vibes', cursive;
    font-size: clamp(48px,8vw,85px);
    color: #a66e78;
    font-weight: normal;
    margin: 10px;
    text-shadow: 0 3px 15px #ffffff;
}

.subtitle {
    font-family: 'Cormorant Garamond',serif;
    font-size: 23px;
    letter-spacing: 3px;
    color: #8c7771;
}

#flowerScene {
    width: 100%;
    height: 470px;
    max-width: 850px;
    margin: auto;
    display: block;
}

.message {
    max-width: 760px;
    margin: 20px auto;
    padding: 30px 25px;
    background: rgba(255,255,255,.56);
    border: 1px solid rgba(255,255,255,.9);
    border-radius: 25px;
    box-shadow: 0 12px 40px rgba(130,100,90,.12);
    backdrop-filter: blur(12px);
}

.message h2 {
    font-family: 'Great Vibes', cursive;
    font-size: 48px;
    color: #aa7580;
    font-weight: normal;
}

.message p {
    font-family: 'Cormorant Garamond',serif;
    font-size: 22px;
    line-height: 1.8;
    color: #66514c;
}

.highlight {
    font-weight: 700;
    color: #a45f73;
}

button {
    border: none;
    border-radius: 30px;
    padding: 15px 30px;
    margin: 20px;
    background: linear-gradient(120deg,#d99aa6,#bd8290);
    color: white;
    font-family: 'Cormorant Garamond',serif;
    font-size: 20px;
    cursor: pointer;
    box-shadow: 0 5px 20px #c99ba766;
    transition: .3s;
}

button:hover {
    transform: translateY(-4px) scale(1.04);
}

#secret {
    display: none;
    font-family: 'Great Vibes',cursive;
    font-size: 42px;
    color: #a45f73;
    padding: 20px;
}

.footer {
    font-family: 'Great Vibes',cursive;
    font-size: 35px;
    color: #a66e78;
    padding: 25px;
}

.petal {
    position: fixed;
    pointer-events: none;
    z-index: 5;
    animation: float 9s linear infinite;
    opacity: .65;
}

@keyframes float {
    0% { transform: translateY(105vh) rotate(0deg); }
    100% { transform: translateY(-10vh) rotate(360deg); }
}
</style>
</head>

<body>

<div class="main">

<h1>For My Dearest Sister 🌷</h1>

<div class="subtitle">
A LITTLE GARDEN OF LOVE, JUST FOR YOU ♡
</div>

<div id="flowerScene"></div>

<div class="message">

<h2>To My Forever Person 💌</h2>

<p>
Some people come into our lives and make everything
beautiful, but <b class="highlight">you are the person who makes
my life feel beautiful even on its hardest days.</b> 🥹🤍
<br><br>

Thank you for being there in my toughest times,
for listening to all my endless talks, understanding
my silence, guiding me when I feel lost, and standing
beside me when it feels like nobody else is there.
You are not just my sister, you are my teacher,
my guide, my biggest supporter, my best friend
and my forever safe place. 🫂🌷
<br><br>

You have believed in me even when I doubted myself.
You have supported my dreams, celebrated my little
achievements and reminded me that I am capable of
so much more. I might not say it every day, but
<b class="highlight">your presence is one of the biggest blessings
of my life.</b> 💗
<br><br>

If life gives me a thousand chances to choose my family,
I would choose you in every single lifetime.
I hope I can give you even a little of the happiness,
love and comfort that you have always given me.
May all your dreams bloom like these beautiful flowers. 🌻🦋
<br><br>

<b class="highlight">
Thank you for being my strength, my sunshine,
my teacher, my guide and my forever person.
I LOVE YOU SO MUCH, SISTER! ♾️💗
</b>
</p>

<button onclick="showSecret()">
A little more love for you 💌
</button>

<div id="secret">
No matter where life takes us,<br>
you will always have me. ♡<br>
Forever your little one. 🧸
</div>

</div>

<div class="footer">
Made with endless love, just for you ♡
<br>🌻 🌷 🦋
</div>

</div>

<script>
function showSecret() {
    document.getElementById("secret").style.display = "block";
}

// Floating flowers
const symbols = ["🌸","🌷","✨","🤍","🦋"];
for(let i=0;i<18;i++){
    let p=document.createElement("div");
    p.className="petal";
    p.innerText=symbols[Math.floor(Math.random()*symbols.length)];
    p.style.left=Math.random()*100+"%";
    p.style.animationDelay=Math.random()*10+"s";
    p.style.fontSize=(15+Math.random()*17)+"px";
    document.body.appendChild(p);
}
</script>

<script type="module">
import * as THREE from
'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

const container=document.getElementById('flowerScene');

const scene=new THREE.Scene();
scene.background=null;

const camera=new THREE.PerspectiveCamera(
    40,container.clientWidth/container.clientHeight,0.1,100
);
camera.position.set(0,2.1,10);
camera.lookAt(0,1.2,0);

const renderer=new THREE.WebGLRenderer({
    antialias:true,alpha:true
});
renderer.setSize(container.clientWidth,container.clientHeight);
renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
renderer.shadowMap.enabled=true;
renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.2;
container.appendChild(renderer.domElement);

scene.add(new THREE.AmbientLight(0xffffff,2));

const light=new THREE.DirectionalLight(0xffffff,3);
light.position.set(3,7,5);
scene.add(light);

const pinkLight=new THREE.PointLight(0xffc5d6,30,12);
pinkLight.position.set(-3,3,3);
scene.add(pinkLight);

const bouquet=new THREE.Group();
scene.add(bouquet);

const animated=[];

const stemMaterial=new THREE.MeshStandardMaterial({
    color:0x557b51,roughness:0.65
});

const goldMaterial=new THREE.MeshStandardMaterial({
    color:0xc58d35,roughness:0.45
});

const flowerPositions=[
    [-2.0,2.7,0,'sun'],
    [-0.8,3.5,0,'lily'],
    [0.65,3.3,0,'sun'],
    [1.8,2.7,0,'lily'],
    [0,2.35,0.1,'lily']
];

function createFlower(x,y,z,type,index){

    const flower=new THREE.Group();
    flower.position.set(x,y,z);
    bouquet.add(flower);

    // Individual petals
    const count=type==='sun'?18:6;
    const petalColor=type==='sun'?0xffc52e:0xffd9df;

    for(let i=0;i<count;i++){

        const angle=i*Math.PI*2/count;

        const petal=new THREE.Mesh(
            new THREE.SphereGeometry(0.5,24,20),
            new THREE.MeshStandardMaterial({
                color:petalColor,
                roughness:0.3,
                metalness:0.04,
                emissive:petalColor,
                emissiveIntensity:0.04
            })
        );

        petal.scale.set(
            type==='sun'?0.29:0.36,
            type==='sun'?0.58:0.72,
            0.11
        );

        petal.position.set(
            Math.cos(angle)*0.48,
            Math.sin(angle)*0.48,
            0
        );

        petal.rotation.z=angle-Math.PI/2;
        flower.add(petal);

        animated.push({
            object:petal,
            phase:i*.5+index,
            type:'petal'
        });
    }

    // Flower centre
    const center=new THREE.Mesh(
        new THREE.SphereGeometry(
            type==='sun'?0.34:0.24,32,32
        ),
        new THREE.MeshStandardMaterial({
            color:type==='sun'?0x69421e:0xd89b50,
            roughness:0.7
        })
    );
    flower.add(center);

    // Lily centre glow
    if(type==='lily'){
        const inner=new THREE.Mesh(
            new THREE.SphereGeometry(.12,20,20),
            goldMaterial
        );
        inner.position.z=.12;
        flower.add(inner);
    }

    animated.push({
        object:flower,
        phase:index,
        type:'flower'
    });

    // Stem
    const stem=new THREE.Mesh(
        new THREE.CylinderGeometry(.045,.065,2.6,12),
        stemMaterial
    );
    stem.position.set(x,y-1.6,z);
    stem.rotation.z=(x*.12);
    bouquet.add(stem);

    // Leaves
    for(let j=0;j<2;j++){
        const leaf=new THREE.Mesh(
            new THREE.SphereGeometry(.5,20,16),
            new THREE.MeshStandardMaterial({
                color:0x769b67,
                roughness:.6
            })
        );
        leaf.scale.set(.2,.65,.09);
        leaf.position.set(
            x+(j===0?-.35:.35),
            y-1.3-j*.35,z
        );
        leaf.rotation.z=j===0?-.8:.8;
        bouquet.add(leaf);

        animated.push({
            object:leaf,
            phase:index+j,
            type:'leaf'
        });
    }
}

// Create bouquet
flowerPositions.forEach((p,i)=>{
    createFlower(p[0],p[1],p[2],p[3],i);
});

// Bouquet wrapping
const wrap=new THREE.Mesh(
    new THREE.ConeGeometry(1.8,2.4,6,1,true),
    new THREE.MeshStandardMaterial({
        color:0xe9c8c1,
        side:THREE.DoubleSide,
        roughness:.7
    })
);
wrap.position.set(0,.3,0);
wrap.rotation.x=Math.PI;
bouquet.add(wrap);

// Ribbon
const ribbon=new THREE.Mesh(
    new THREE.TorusGeometry(.55,.075,12,40),
    new THREE.MeshStandardMaterial({
        color:0xb77c87,
        metalness:.2,
        roughness:.4
    })
);
ribbon.position.set(0,-.55,.6);
bouquet.add(ribbon);

// Sparkling particles
const particles=[];
for(let i=0;i<180;i++){
    const dot=new THREE.Mesh(
        new THREE.SphereGeometry(.018,8,8),
        new THREE.MeshBasicMaterial({
            color:i%2?0xffe4a6:0xffffff
        })
    );

    dot.position.set(
        (Math.random()-.5)*7,
        Math.random()*5,
        (Math.random()-.5)*2
    );

    scene.add(dot);
    particles.push(dot);
}

let clock=new THREE.Clock();

function animate(){
    requestAnimationFrame(animate);

    const t=clock.getElapsedTime();

    bouquet.rotation.y=Math.sin(t*.35)*.12;
    bouquet.position.y=Math.sin(t*.8)*.07;

    animated.forEach(item=>{
        const o=item.object;

        if(item.type==='petal'){
            o.rotation.z+=Math.sin(t*1.2+item.phase)*.0009;
        }

        if(item.type==='flower'){
            o.rotation.z=Math.sin(t*.7+item.phase)*.035;
        }

        if(item.type==='leaf'){
            o.rotation.z+=Math.sin(t+item.phase)*.0008;
        }
    });

    particles.forEach((p,i)=>{
        p.position.y+=.004+Math.sin(t+i)*.0005;
        p.position.x+=Math.sin(t*.5+i)*.0008;

        if(p.position.y>5.5)p.position.y=-.5;
    });

    renderer.render(scene,camera);
}

animate();

window.addEventListener('resize',()=>{
    camera.aspect=container.clientWidth/container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(
        container.clientWidth,container.clientHeight
    );
});
</script>

</body>
</html>
"""

components.html(html_code, height=1550, scrolling=True)
