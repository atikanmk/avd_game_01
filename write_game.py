html = """<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no"/>
<title>หนุ่มแว่นหนีคนป่า Multiplayer</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
body{background:#1a3a0a;color:#fff;font-family:'Segoe UI',sans-serif;height:100vh;overflow:hidden;}
#app{position:absolute;width:780px;height:630px;transform-origin:top left;display:flex;flex-direction:column;align-items:center;justify-content:center;}
.screen{display:none;flex-direction:column;align-items:center;justify-content:center;width:100%;max-width:500px;padding:12px;}
.screen.active{display:flex;}
.card{background:rgba(0,0,0,0.65);border-radius:16px;padding:30px 34px;width:100%;text-align:center;}
h1{font-size:30px;margin-bottom:10px;}
h2{font-size:24px;margin-bottom:16px;}
p{font-size:16px;opacity:.8;margin-bottom:14px;line-height:1.6;}
input[type=text]{width:100%;padding:12px 16px;border-radius:8px;border:2px solid rgba(255,255,255,.3);background:rgba(255,255,255,.1);color:#fff;font-size:19px;margin-bottom:9px;text-align:center;outline:none;letter-spacing:2px;}
input[type=text]:focus{border-color:#ffdd00;}
.btn{padding:13px 30px;font-size:18px;border:none;border-radius:24px;cursor:pointer;transition:transform .1s;margin:4px;font-weight:bold;}
.btn:hover{transform:scale(1.04);}
.btn:disabled{opacity:.35;cursor:not-allowed;}
.btn-green{background:#27ae60;color:#fff;}
.btn-blue{background:#2471a3;color:#fff;}
.btn-gray{background:#555;color:#fff;}
.room-code{font-size:48px;font-weight:bold;letter-spacing:10px;color:#ffdd00;background:rgba(255,220,0,.1);border-radius:12px;padding:12px 24px;margin:10px 0;cursor:pointer;}
.player-list{width:100%;margin:8px 0;}
.pl-item{display:flex;align-items:center;gap:8px;padding:8px 14px;background:rgba(255,255,255,.08);border-radius:8px;margin-bottom:5px;font-size:15px;}
.badge{font-size:10px;padding:2px 7px;border-radius:10px;font-weight:bold;}
.b-nerd{background:#c0392b;}.b-hunter{background:#2471a3;}.b-wait{background:#555;}
#err{color:#ff6b6b;font-size:13px;min-height:18px;margin-top:4px;}
#hud-bar{display:flex;gap:16px;flex-wrap:wrap;justify-content:center;padding:3px 14px;background:rgba(0,0,0,.5);border-radius:16px;margin-bottom:4px;font-size:14px;font-weight:bold;}
#prog-wrap{width:720px;max-width:calc(100vw - 8px);height:15px;background:rgba(0,0,0,.4);border-radius:8px;margin-bottom:3px;overflow:hidden;position:relative;}
#prog-bar{height:100%;background:linear-gradient(90deg,#f00,#ff0,#0f0);border-radius:8px;width:0%;}
#prog-lbl{position:absolute;top:0;left:50%;transform:translateX(-50%);font-size:10px;font-weight:bold;color:#fff;line-height:15px;white-space:nowrap;}
#role-tag{padding:3px 12px;border-radius:12px;font-size:13px;font-weight:bold;margin-bottom:3px;}
.rt-nerd{background:#a93226;}.rt-hunter{background:#1a5276;}
#vcontrols{position:absolute;bottom:0;left:0;right:0;height:155px;pointer-events:none;z-index:5;display:none;}
#joy-zone{position:absolute;left:18px;bottom:14px;width:115px;height:115px;pointer-events:all;}
#joy-base{width:115px;height:115px;border-radius:50%;background:rgba(255,255,255,.12);border:3px solid rgba(255,255,255,.32);position:absolute;}
#joy-stick{width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.5);border:2px solid rgba(255,255,255,.8);position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);}
#shoot-btn{position:absolute;right:18px;bottom:18px;width:88px;height:88px;border-radius:50%;background:rgba(255,80,0,.72);border:3px solid rgba(255,180,0,.8);color:#fff;font-size:26px;line-height:88px;text-align:center;pointer-events:all;user-select:none;display:none;}
#shoot-btn.pressing{background:rgba(255,120,0,.95);transform:scale(.88);}
</style>
</head>
<body>
<div id="app">
<div id="s-room" class="screen active">
  <div class="card">
    <h1>🏃 หนุ่มแว่นหนีคนป่า</h1>
    <p>Multiplayer — สุ่ม 1 คนเป็น <strong>หนุ่มแว่น</strong> วิ่งหนี<br>ที่เหลือเป็น <strong>นายพราน</strong> คอยยิงช่วย!</p>
    <input id="name-in" type="text" placeholder="ชื่อของคุณ" maxlength="12"/>
    <button class="btn btn-green" onclick="doCreate()">🏠 สร้างห้อง</button>
    <hr style="border-color:rgba(255,255,255,.15);margin:12px 0"/>
    <input id="code-in" type="text" placeholder="รหัสห้อง 6 ตัว" maxlength="6"/>
    <button class="btn btn-blue" onclick="doJoin()">🚪 เข้าร่วมห้อง</button>
    <div id="err"></div>
    <p style="font-size:11px;margin-top:6px;opacity:.45">ใช้ PeerJS WebRTC | ต้องการอินเทอร์เน็ต</p>
  </div>
</div>
<div id="s-lobby" class="screen">
  <div class="card">
    <h2>🎮 ห้องรอ</h2>
    <p>แชร์รหัสให้เพื่อน (กดเพื่อคัดลอก)</p>
    <div class="room-code" id="lobby-code" onclick="copyCode()">------</div>
    <p style="font-size:12px"><span id="l-cnt">1</span> คนในห้อง | 2–6 คน</p>
    <div class="player-list" id="l-list"></div>
    <button class="btn btn-green" id="start-btn" style="display:none;margin-top:8px" onclick="hostStart()">▶ เริ่มเกม!</button>
    <p id="l-wait" style="font-size:12px;opacity:.6">รอเจ้าของห้องเริ่มเกม...</p>
    <button class="btn btn-gray" style="margin-top:6px" onclick="leaveAll()">← ออก</button>
  </div>
</div>
<div id="s-game" class="screen" style="gap:2px">
  <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:center">
    <div id="role-tag" class="rt-nerd">🤓 หนุ่มแว่น</div>
    <div id="hud-bar">
      <span>❤️ <span id="h-lives">3</span></span>
      <span>💀 <span id="h-kills">0</span></span>
      <span>⏱ <span id="h-time">0</span>s</span>
      <span>🗺️ ด่าน <span id="h-level">1</span></span>
      <span>👥 <span id="h-players">1</span></span>
    </div>
  </div>
  <div id="prog-wrap"><div id="prog-bar"></div><div id="prog-lbl">🏃 วิ่ง!</div></div>
  <canvas id="gc" width="720" height="430" style="border:3px solid #2d5a1b;border-radius:10px;max-width:100%;cursor:crosshair;"></canvas>
</div>
<div id="s-result" class="screen">
  <div class="card">
    <h1 id="r-title">🎉</h1>
    <p id="r-desc"></p>
    <div class="player-list" id="r-scores"></div>
    <button class="btn btn-green" style="margin-top:10px" onclick="backLobby()">🔄 กลับห้องรอ</button>
    <button class="btn btn-gray" onclick="leaveAll()">🏠 เมนูหลัก</button>
  </div>
</div>
<div id="vcontrols">
  <div id="joy-zone"><div id="joy-base"></div><div id="joy-stick"></div></div>
  <div id="shoot-btn">🎯</div>
</div>
</div><!-- #app -->
<script src="https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js"></script>
<script>
const W=720,H=430,WORLD_W=4200,EXIT_X=WORLD_W-160,PFX='KGAME';
const STATE_HZ=20,INP_HZ=25;
let peer=null,isHost=false,myId=null,myName='',roomCode='';
let hostConn=null,clientConns={},lobbyPlayers=[],myRole=null;
let gs=null,gameRunning=false,cameraX=0;
let lastStateT=0,lastInpT=0,lastLoopT=0;
let TREES=[],BUSHES=[];
let stageObstacles=[];
const keys={};
const joy={active:false,id:null,dx:0,dy:0,bx:0,by:0};
let aimW={x:W/2,y:H/2},isShooting=false;
let bullId=0,wildId=0;
const playerInputs={};
const canvas=document.getElementById('gc');
const ctx=canvas.getContext('2d');

function showScreen(id){
  document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));
  document.getElementById('s-'+id).classList.add('active');
  document.getElementById('vcontrols').style.display=(id==='game'?'block':'none');
}
function setErr(m){const e=document.getElementById('err');e.textContent=m;if(m)setTimeout(()=>e.textContent='',5000);}
function copyCode(){try{navigator.clipboard.writeText(roomCode).then(()=>alert('คัดลอกแล้ว: '+roomCode));}catch(e){alert('รหัส: '+roomCode);}}
function genCode(){return Math.random().toString(36).slice(2,8).toUpperCase();}

function doCreate(){
  myName=document.getElementById('name-in').value.trim()||'ไม่มีชื่อ';
  roomCode=genCode();
  peer=new Peer(PFX+roomCode);
  peer.on('error',e=>{if(e.type==='unavailable-id'){roomCode=genCode();peer=new Peer(PFX+roomCode);}else setErr('ผิดพลาด: '+e.message);});
  peer.on('open',id=>{myId=id;isHost=true;lobbyPlayers=[{id:myId,name:myName,host:true}];showLobby();});
  peer.on('connection',conn=>{
    conn.on('open',()=>{
      clientConns[conn.peer]=conn;
      conn.on('data',d=>onClientMsg(conn.peer,d));
      conn.on('close',()=>{
        delete clientConns[conn.peer];
        lobbyPlayers=lobbyPlayers.filter(p=>p.id!==conn.peer);
        if(gameRunning)onDisconnect(conn.peer);
        else{bcast({type:'lobby',players:lobbyPlayers});renderLobby();}
      });
    });
  });
}

function doJoin(){
  myName=document.getElementById('name-in').value.trim()||'ไม่มีชื่อ';
  const code=document.getElementById('code-in').value.trim().toUpperCase().slice(0,6);
  if(code.length!==6){setErr('รหัสต้องมี 6 ตัวอักษร');return;}
  roomCode=code;peer=new Peer();
  peer.on('error',e=>setErr('ผิดพลาด: '+e.message));
  peer.on('open',id=>{
    myId=id;
    hostConn=peer.connect(PFX+code,{reliable:true});
    hostConn.on('error',()=>setErr('ไม่พบห้อง: '+code));
    hostConn.on('open',()=>hostConn.send({type:'join',name:myName}));
    hostConn.on('data',d=>onHostMsg(d));
    hostConn.on('close',()=>setErr('หลุดจากห้อง'));
  });
}

function leaveAll(){
  gameRunning=false;gs=null;
  if(peer){peer.destroy();peer=null;}
  lobbyPlayers=[];clientConns={};hostConn=null;isHost=false;
  showScreen('room');
}

function bcast(msg){Object.values(clientConns).forEach(c=>{try{c.send(msg);}catch(e){}});}
function send2host(msg){if(hostConn)try{hostConn.send(msg);}catch(e){};}

function onClientMsg(fromId,d){
  if(d.type==='join'){
    if(gameRunning||gs?.phase==='playing'){
      clientConns[fromId]?.send({type:'join_rejected',message:'เกมกำลังเริ่มอยู่ ไม่สามารถเข้าร่วมห้องได้'});
      return;
    }
    lobbyPlayers.push({id:fromId,name:d.name,host:false});
    bcast({type:'lobby',players:lobbyPlayers});
    clientConns[fromId].send({type:'lobby',players:lobbyPlayers,yourId:fromId});
    renderLobby();return;
  }
  if(d.type==='input'&&gameRunning&&gs){playerInputs[fromId]=d;return;}
}

function onHostMsg(d){
  if(d.type==='join_rejected'){leaveAll();setErr(d.message);return;}
  if(d.type==='lobby'){lobbyPlayers=d.players;if(d.yourId)myId=d.yourId;showScreen('lobby');document.getElementById('lobby-code').textContent=roomCode;renderLobby();return;}
  if(d.type==='start'){myRole=d.yourRole;lobbyPlayers=d.players;gs={level:d.level||1};buildDecor(d.decorSeed||42);startClientGame();return;}
  if(d.type==='stage'){myRole=d.yourRole;lobbyPlayers=d.players;gs={level:d.level};buildDecor(d.decorSeed||42);setupUI();return;}
  if(d.type==='state'){gs=d.gs;cameraX=gs.cameraX||0;updateHUD();renderGame();return;}
  if(d.type==='end'){gameRunning=false;showResult(d);return;}
  if(d.type==='back_lobby'){gameRunning=false;gs=null;showScreen('lobby');return;}
}

function showLobby(){
  showScreen('lobby');
  document.getElementById('lobby-code').textContent=roomCode;
  document.getElementById('start-btn').style.display=isHost?'inline-block':'none';
  document.getElementById('l-wait').style.display=isHost?'none':'block';
  renderLobby();
}
function renderLobby(){
  const ps=lobbyPlayers;
  document.getElementById('l-cnt').textContent=ps.length;
  document.getElementById('l-list').innerHTML=ps.map(p=>'<div class="pl-item"><span>'+(p.host?'👑':'👤')+'</span><span style="flex:1">'+p.name+(p.host?' <small style="color:#ffdd00">[Host]</small>':'')+'</span><span class="badge '+(p.role==='nerd'?'b-nerd':p.role==='hunter'?'b-hunter':'b-wait')+'">'+(p.role==='nerd'?'🤓 หนุ่มแว่น':p.role==='hunter'?'🪖 นายพราน':'⏳ รอ')+'</span></div>').join('');
  if(isHost)document.getElementById('start-btn').disabled=ps.length<1;
}

function hostStart(){
  const sh=[...lobbyPlayers].sort(()=>Math.random()-.5);
  sh[0].role='nerd';for(let i=1;i<sh.length;i++)sh[i].role='hunter';
  lobbyPlayers=sh;
  startStage(1);
}

function startStage(level){
  gs=buildState(lobbyPlayers,level);buildDecor(42+level);stageObstacles=gs.obstacles;
  lobbyPlayers.forEach(p=>{if(p.id===myId)return;const c=clientConns[p.id];if(c)c.send({type:level===1?'start':'stage',players:lobbyPlayers,yourRole:p.role,level,decorSeed:42+level});});
  myRole=lobbyPlayers.find(p=>p.id===myId)?.role||'nerd';
  if(level===1)startHostGame();else setupUI();
}

function buildState(players,level=1){
  const s={phase:'playing',level,time:0,timeLimit:level===2?90:0,progress:0,cameraX:0,wildTimer:level===3?1.8:level===2?2.4:3.5,wildInterval:level===3?1.8:level===2?2.4:3.5,players:{},wildmen:[],bullets:[],floats:[],obstacles:level===2?[{x:850,y:30,w:64,h:H-60,hp:3,maxHp:3},{x:2200,y:30,w:64,h:H-60,hp:3,maxHp:3},{x:3350,y:30,w:64,h:H-60,hp:3,maxHp:3}]:[],rocket:level===3?{x:2100,y:H/2+26,align:0,climb:0,ready:false,launched:false,launchT:0}:null};
  players.forEach((p,i)=>{
    const nd=p.role==='nerd';
    s.players[p.id]={id:p.id,name:p.name,role:p.role,x:nd?120:70+(i*28),y:H/2+(i-players.length/2)*44,vx:0,vy:0,dir:1,frame:0,frameTimer:0,lives:nd?3:0,kills:0,invincible:0,shootCD:0};
  });return s;
}

function buildDecor(seed){
  let r=seed;
  function rnd(){r=(r*1664525+1013904223)&0xFFFFFFFF;return(r>>>0)/0xFFFFFFFF;}
  TREES=[];BUSHES=[];
  for(let i=0;i<110;i++)TREES.push({x:rnd()*WORLD_W,y:rnd()<.5?10+rnd()*65:H-80-rnd()*65,s:.8+rnd()*.5});
  for(let i=0;i<85;i++)BUSHES.push({x:rnd()*WORLD_W,y:70+rnd()*(H-140),r:7+rnd()*14});
}

function startHostGame(){setupUI();gameRunning=true;lastLoopT=performance.now();lastStateT=performance.now();requestAnimationFrame(hostLoop);}
function hostLoop(ts){
  if(!gameRunning)return;
  const dt=Math.min((ts-(lastLoopT||ts))/1000,.05);lastLoopT=ts;
  hostUpdate(dt);
  if(ts-lastStateT>1000/STATE_HZ){lastStateT=ts;bcast({type:'state',gs:serGs()});}
  renderGame();requestAnimationFrame(hostLoop);
}

function serGs(){
  return{phase:gs.phase,level:gs.level,timeLimit:gs.timeLimit,time:gs.time,progress:gs.progress,cameraX:gs.cameraX,obstacles:gs.obstacles.map(o=>({...o})),rocket:gs.rocket?{...gs.rocket}:null,
    players:Object.fromEntries(Object.entries(gs.players).map(([id,p])=>[id,{id:p.id,name:p.name,role:p.role,x:p.x,y:p.y,dir:p.dir,frame:p.frame,lives:p.lives,kills:p.kills,invincible:p.invincible,shootCD:p.shootCD}])),
    wildmen:gs.wildmen.map(w=>({...w})),bullets:gs.bullets.map(b=>({...b})),floats:gs.floats.map(f=>({...f}))};
}

function hostUpdate(dt){
  if(!gs||gs.phase!=='playing')return;
  gs.time+=dt;gs.wildInterval=Math.max(1.2,3.5-gs.time/30);
  if(gs.timeLimit&&gs.time>=gs.timeLimit){gs.phase='lose';endGame('lose');return;}
  Object.values(gs.players).forEach(p=>{
    const inp=p.id===myId?getMyInp():(playerInputs[p.id]||{dx:0,dy:0,shoot:false,action:false,ax:0,ay:0});
    const spd=p.role==='nerd'?162:158;
    let mx=+(inp.dx||0),my=+(inp.dy||0);
    const l=Math.sqrt(mx*mx+my*my)||1;
    if(Math.abs(mx)>.05||Math.abs(my)>.05){mx/=l;my/=l;p.vx=mx*spd;p.vy=my*spd;if(mx!==0)p.dir=mx>0?1:-1;p.frameTimer+=dt;if(p.frameTimer>.11){p.frameTimer=0;p.frame=(p.frame+1)%4;}}
    else{p.vx*=.5;p.vy*=.5;p.frame=0;}
    const nx=Math.max(8,Math.min(WORLD_W-8,p.x+p.vx*dt)),ny=Math.max(30,Math.min(H-30,p.y+p.vy*dt));
    const blocked=p.role==='nerd'&&gs.obstacles.some(o=>o.hp>0&&nx>o.x-12&&nx<o.x+o.w+12&&ny>o.y-12&&ny<o.y+o.h+12);
    if(!blocked){p.x=nx;p.y=ny;}
    if(p.invincible>0)p.invincible-=dt;
    if((p.role==='hunter'||p.role==='nerd')&&inp.shoot&&p.shootCD<=0){
      const ax=inp.ax||p.x+p.dir*180,ay=inp.ay||p.y;
      const dx=ax-p.x,dy=ay-p.y,d=Math.sqrt(dx*dx+dy*dy)||1;
      const cannon=p.role==='nerd';
      gs.bullets.push({id:bullId++,x:p.x,y:p.y,vx:dx/d*(cannon?380:440),vy:dy/d*(cannon?380:440),life:1.6,owner:p.id,power:cannon?3:1,cannon});
      p.shootCD=cannon ? .72 : .48;sfxShoot();
    }
    if(p.shootCD>0)p.shootCD-=dt;
  });
  const nerd=Object.values(gs.players).find(p=>p.role==='nerd');
  if(nerd){
    if(gs.level===3){updateRocketStage(dt,nerd);}
    cameraX=Math.max(0,Math.min(WORLD_W-W,nerd.x-W*.33));gs.cameraX=cameraX;
    gs.progress=gs.level===3?(gs.rocket.launched?100:gs.rocket.align*70+gs.rocket.climb*25):(Math.min(100,((nerd.x-120)/(EXIT_X-140))*100));
    if(gs.level<3&&nerd.x>=EXIT_X-40&&gs.phase==='playing'){
      if(gs.level===1)startStage(2);
      else startStage(3);
      return;
    }
  }
  gs.wildTimer-=dt;if(gs.wildTimer<=0){spawnWild();gs.wildTimer=gs.wildInterval;}
  for(let i=gs.wildmen.length-1;i>=0;i--){
    const wm=gs.wildmen[i];
    if(wm.dead){wm.dT+=dt;if(wm.dT>2.2)gs.wildmen.splice(i,1);continue;}
    if(wm.hf>0)wm.hf-=dt;if(wm.st>0){wm.st-=dt;continue;}
    const nd=Object.values(gs.players).find(p=>p.role==='nerd');if(!nd)continue;
    const dx=nd.x-wm.x,dy=nd.y-wm.y,d=Math.sqrt(dx*dx+dy*dy)||1;
    wm.x+=dx/d*wm.spd*dt;wm.y+=dy/d*wm.spd*dt;wm.y=Math.max(30,Math.min(H-30,wm.y));
    wm.dir=dx>0?1:-1;wm.fT+=dt;if(wm.fT>.12){wm.fT=0;wm.frame=(wm.frame+1)%4;}
    if(d<26&&nd.invincible<=0){nd.lives--;nd.invincible=2.5;wm.st=1.5;gs.floats.push({x:nd.x,y:nd.y-55,text:'💀 โดนเกเร!!',life:1.8});sfxCaught();if(nd.lives<=0&&gs.phase==='playing'){gs.phase='lose';endGame('lose');}}
  }
  for(let i=gs.bullets.length-1;i>=0;i--){
    const b=gs.bullets[i];b.x+=b.vx*dt;b.y+=b.vy*dt;b.life-=dt;
    if(b.life<=0){gs.bullets.splice(i,1);continue;}
    const obstacle=gs.obstacles.find(o=>o.hp>0&&b.x>o.x&&b.x<o.x+o.w&&b.y>o.y&&b.y<o.y+o.h);
    if(obstacle){obstacle.hp-=b.power||1;gs.floats.push({x:obstacle.x+obstacle.w/2,y:b.y,text:obstacle.hp>0?'🪨 '+obstacle.hp:'✅ ทางเปิด!',life:1.2});gs.bullets.splice(i,1);continue;}
    for(let j=gs.wildmen.length-1;j>=0;j--){
      const wm=gs.wildmen[j];if(wm.dead)continue;
      if(Math.abs(b.x-wm.x)<22&&Math.abs(b.y-wm.y)<22){
        wm.hp-=b.power||1;wm.hf=.15;sfxHit();
        if(wm.hp<=0){wm.dead=true;const sh=gs.players[b.owner];if(sh){sh.kills++;gs.floats.push({x:wm.x,y:wm.y-32,text:'+1 💀',life:1});}}
        gs.bullets.splice(i,1);break;
      }
    }
  }
  gs.floats.forEach(f=>{f.y-=30*dt;f.life-=dt;});gs.floats=gs.floats.filter(f=>f.life>0);
  updateHUD();
}

function spawnWild(){
  const nd=Object.values(gs.players).find(p=>p.role==='nerd');if(!nd)return;
  const muscle=gs.level>=2,runner=muscle&&Math.random()<.55;
  gs.wildmen.push({id:wildId++,x:nd.x+W*.45+60+Math.random()*320,y:55+Math.random()*(H-110),dir:-1,frame:0,fT:0,hf:0,st:0,hp:muscle?(runner?2:5):3,maxHp:muscle?(runner?2:5):3,runner,dead:false,dT:0,spd:muscle?(runner?140+Math.random()*20:68+Math.random()*22):78+Math.random()*52});
}

function updateRocketStage(dt,nerd){
  const r=gs.rocket;if(r.launched){r.launchT+=dt;if(r.launchT>2.2){gs.phase='win';endGame('win');}return;}
  const pushing=Object.values(gs.players).filter(p=>Math.abs(p.x-r.x)<110&&Math.abs(p.y-r.y)<120&&(p.id===myId?getMyInp():playerInputs[p.id]||{}).action).length;
  if(r.align<1&&pushing){r.align=Math.min(1,r.align+pushing*dt/60);gs.floats.push({x:r.x,y:r.y-185,text:'💪 '+pushing+' คนดัน',life:.45});}
  if(r.align>=1){
    if(!r.ready&&Math.abs(nerd.x-r.x)<75&&(r.climb>0||Math.abs(nerd.y-r.y)<110)){r.climb=Math.min(1,r.climb+dt/3);nerd.y=r.y-r.climb*185;if(r.climb>=1){r.ready=true;gs.floats.push({x:r.x+42,y:r.y-235,text:'🔴 กด E ปล่อยจรวด!',life:3});}}
    if(r.ready&&(nerd.id===myId?getMyInp():playerInputs[nerd.id]||{}).action){r.launched=true;gs.floats.push({x:r.x,y:r.y-260,text:'🚀 Neo Armstrong ยิงขึ้นแล้ว!',life:2});}
  }
}

function onDisconnect(pid){
  if(!gs||!gs.players[pid])return;delete gs.players[pid];
  if(!Object.values(gs.players).some(p=>p.role==='nerd')&&gs.phase==='playing'){gs.phase='lose';endGame('lose');}
}

function endGame(result){
  gameRunning=false;
  const nd=Object.values(gs.players).find(p=>p.role==='nerd');
  const hunters=Object.values(gs.players).filter(p=>p.role==='hunter').sort((a,b)=>b.kills-a.kills);
  const d={type:'end',result,nerdName:nd?.name||'?',nerdLives:nd?.lives||0,hunters:hunters.map(h=>({name:h.name,kills:h.kills})),time:Math.floor(gs.time)};
  bcast(d);showResult(d);
}

function backLobby(){
  gameRunning=false;gs=null;
  if(isHost){bcast({type:'back_lobby'});lobbyPlayers.forEach(p=>delete p.role);}
  showLobby();
}

function startClientGame(){setupUI();gameRunning=true;lastInpT=performance.now();requestAnimationFrame(clientLoop);}
function clientLoop(ts){
  if(!gameRunning)return;
  if(ts-lastInpT>1000/INP_HZ){lastInpT=ts;send2host({type:'input',...getMyInp()});}
  if(gs)renderGame();requestAnimationFrame(clientLoop);
}

function getMyInp(){
  let dx=0,dy=0;
  if(keys['ArrowLeft']||keys['KeyA'])dx-=1;if(keys['ArrowRight']||keys['KeyD'])dx+=1;
  if(keys['ArrowUp']||keys['KeyW'])dy-=1;if(keys['ArrowDown']||keys['KeyS'])dy+=1;
  if(joy.active&&(Math.abs(joy.dx)>.08||Math.abs(joy.dy)>.08)){dx+=joy.dx;dy+=joy.dy;}
  return{dx,dy,shoot:isShooting,action:!!keys['KeyE'],ax:aimW.x,ay:aimW.y};
}

function setupUI(){
  showScreen('game');
  const rt=document.getElementById('role-tag'),sb=document.getElementById('shoot-btn');
  const stageText=gs?.level===3?'ด่าน 3: ฐานปล่อยจรวด':gs?.level===2?'ด่าน 2: หุบเขา':'ด่าน 1: หนีออกจากป่า';
  if(myRole==='nerd'){rt.textContent='🤓 '+stageText+(gs?.level===3?' — ดันจรวด/กด E ปล่อย!':' — ปืนใหญ่ x3!');rt.className='rt-nerd';sb.style.display='block';sb.textContent='💥';}
  else{rt.textContent='🪖 '+stageText+(gs?.level===3?' — กด E ดันจรวด และป้องกัน!':' — ยิงคนป่าและเปิดทาง!');rt.className='rt-hunter';sb.style.display='block';sb.textContent='🎯';}
  setupControls();
}

function setupControls(){
  window.addEventListener('keydown',e=>{
    keys[e.code]=true;
    if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Space'].includes(e.code))e.preventDefault();
    if(e.code==='Space'&&(myRole==='hunter'||myRole==='nerd')){isShooting=true;setTimeout(()=>isShooting=false,80);}
  });
  window.addEventListener('keyup',e=>{keys[e.code]=false;if(e.code==='Space')isShooting=false;});
  canvas.addEventListener('mousemove',e=>{if(myRole!=='hunter'&&myRole!=='nerd')return;const r=canvas.getBoundingClientRect();aimW.x=(e.clientX-r.left)*(canvas.width/r.width)+cameraX;aimW.y=(e.clientY-r.top)*(canvas.height/r.height);});
  canvas.addEventListener('click',e=>{if(myRole!=='hunter'&&myRole!=='nerd')return;isShooting=true;setTimeout(()=>isShooting=false,80);});
  const jz=document.getElementById('joy-zone'),js=document.getElementById('joy-stick'),JR=57;
  function jUI(){const m=JR-24;js.style.transform='translate(calc(-50% + '+joy.dx*m+'px),calc(-50% + '+joy.dy*m+'px))';}
  function jC(){const r=jz.getBoundingClientRect();return{cx:r.left+r.width/2,cy:r.top+r.height/2};}
  jz.addEventListener('touchstart',e=>{e.preventDefault();if(joy.active)return;const t=e.changedTouches[0];joy.active=true;joy.id=t.identifier;const{cx,cy}=jC();joy.bx=cx;joy.by=cy;joy.dx=0;joy.dy=0;jUI();},{passive:false});
  jz.addEventListener('touchmove',e=>{e.preventDefault();for(const t of e.changedTouches){if(t.identifier!==joy.id)continue;let dx=t.clientX-joy.bx,dy=t.clientY-joy.by;const d=Math.sqrt(dx*dx+dy*dy)||1;if(d>JR){dx=dx/d*JR;dy=dy/d*JR;}joy.dx=dx/JR;joy.dy=dy/JR;jUI();}},{passive:false});
  function jEnd(e){e.preventDefault();for(const t of e.changedTouches)if(t.identifier===joy.id){joy.active=false;joy.dx=0;joy.dy=0;jUI();}}
  jz.addEventListener('touchend',jEnd,{passive:false});jz.addEventListener('touchcancel',jEnd,{passive:false});
  jz.addEventListener('mousedown',()=>{joy.active=true;joy.id='m';const{cx,cy}=jC();joy.bx=cx;joy.by=cy;joy.dx=0;joy.dy=0;jUI();});
  window.addEventListener('mousemove',e=>{if(!joy.active||joy.id!=='m')return;let dx=e.clientX-joy.bx,dy=e.clientY-joy.by;const d=Math.sqrt(dx*dx+dy*dy)||1;if(d>JR){dx=dx/d*JR;dy=dy/d*JR;}joy.dx=dx/JR;joy.dy=dy/JR;jUI();});
  window.addEventListener('mouseup',()=>{if(joy.id==='m'){joy.active=false;joy.dx=0;joy.dy=0;joy.id=null;}});
  const sb=document.getElementById('shoot-btn');
  sb.addEventListener('touchstart',e=>{e.preventDefault();isShooting=true;sb.classList.add('pressing');},{passive:false});
  sb.addEventListener('touchend',e=>{e.preventDefault();isShooting=false;sb.classList.remove('pressing');},{passive:false});
  canvas.addEventListener('touchmove',e=>{if(myRole!=='hunter'&&myRole!=='nerd')return;e.preventDefault();const t=e.touches[0];const r=canvas.getBoundingClientRect();aimW.x=(t.clientX-r.left)*(canvas.width/r.width)+cameraX;aimW.y=(t.clientY-r.top)*(canvas.height/r.height);},{passive:false});
  canvas.addEventListener('touchstart',e=>{if(myRole!=='hunter'&&myRole!=='nerd')return;isShooting=true;setTimeout(()=>isShooting=false,80);},{passive:false});
}

function updateHUD(){
  if(!gs)return;
  const nd=Object.values(gs.players).find(p=>p.role==='nerd'),me=gs.players[myId];
  document.getElementById('h-lives').textContent=nd?.lives??'-';
  document.getElementById('h-kills').textContent=me?.kills??0;
  document.getElementById('h-time').textContent=Math.floor(gs.time||0);
  document.getElementById('h-level').textContent=gs.level||1;
  document.getElementById('h-players').textContent=Object.keys(gs.players).length;
  document.getElementById('prog-bar').style.width=(gs.progress||0)+'%';
  const dist=Math.floor((EXIT_X-(nd?.x||0))/40);
  document.getElementById('prog-lbl').textContent=gs.level===3?(gs.rocket?.launched?'🚀 จรวดกำลังบิน!':gs.rocket?.ready?'🔴 หนุ่มแว่นกด E ที่ปุ่มแดง!':gs.rocket?.align>=1?'🧗 หนุ่มแว่นกำลังปีนจรวด...':'💪 ดันจรวด: '+Math.floor((gs.rocket?.align||0)*100)+'% | กด E ค้าง'):(gs.timeLimit?'🏜️ เหลือ '+Math.max(0,Math.ceil(gs.timeLimit-gs.time))+'s | '+(dist>5?'~'+dist+'m':'🚪 ใกล้แล้ว!!'):(dist>5?'🏃 เหลือ ~'+dist+'m':'🚪 ใกล้แล้ว!!'));
}

function renderGame(){
  if(!gs)return;
  const cam=cameraX;
  if(gs.level===3)drawRocketBase(cam);
  else if(gs.level===2)drawCanyon(cam);
  else{
    ctx.fillStyle='#3d7a1a';ctx.fillRect(0,0,W,H);
    ctx.fillStyle='#9B7A2A';ctx.fillRect(0,H/2-62,W,124);
    ctx.fillStyle='#7a5c10';for(let px=(-cam%70+70)%70;px<W;px+=70)ctx.fillRect(px,H/2-5,48,10);
    BUSHES.forEach(b=>{const sx=b.x-cam;if(sx<-30||sx>W+30)return;ctx.fillStyle='#2a6010';ctx.beginPath();ctx.arc(sx,b.y,b.r,0,Math.PI*2);ctx.fill();ctx.fillStyle='#3a8020';ctx.beginPath();ctx.arc(sx-b.r*.3,b.y-b.r*.3,b.r*.7,0,Math.PI*2);ctx.fill();});
    TREES.forEach(t=>{const sx=t.x-cam;if(sx<-44||sx>W+44)return;drawTree(sx,t.y,t.s);});
  }
  const ex=EXIT_X-cam;if(ex>-100&&ex<W+100)drawExit(ex,H/2);
  (gs.obstacles||[]).forEach(o=>drawBarrier(o,o.x-cam));
  if(gs.rocket)drawRocket(gs.rocket,gs.rocket.x-cam);
  gs.wildmen.forEach(wm=>gs.level>=2?drawMuscleMan(wm,wm.x-cam,wm.y):drawWildman(wm,wm.x-cam,wm.y));
  Object.values(gs.players).forEach(p=>{
    const sx=p.x-cam;
    if(p.role==='nerd')drawNerd(sx,p.y,p.dir,p.frame,p.invincible>0);else drawHunter(p,sx,p.y);
    ctx.save();ctx.translate(sx,p.y-52);ctx.fillStyle='rgba(0,0,0,.55)';ctx.beginPath();ctx.roundRect(-24,-14,48,16,4);ctx.fill();
    ctx.fillStyle=p.id===myId?'#ffdd00':'#fff';ctx.font='10px sans-serif';ctx.textAlign='center';ctx.fillText((p.name||'').slice(0,12),0,0);ctx.restore();
  });
  gs.bullets.forEach(b=>{const sx=b.x-cam;ctx.beginPath();ctx.arc(sx,b.y,b.cannon?8:4,0,Math.PI*2);ctx.fillStyle=b.cannon?'#ff542e':'#ffee00';ctx.fill();ctx.beginPath();ctx.arc(sx-b.vx*.016,b.y-b.vy*.016,b.cannon?5:2.5,0,Math.PI*2);ctx.fillStyle=b.cannon?'rgba(255,90,20,.5)':'rgba(255,160,0,.5)';ctx.fill();});
  if(myRole==='hunter'||myRole==='nerd'){const ax=aimW.x-cam,ay=aimW.y;ctx.strokeStyle=myRole==='nerd'?'rgba(255,84,46,.9)':'rgba(255,80,0,.9)';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(ax-14,ay);ctx.lineTo(ax+14,ay);ctx.stroke();ctx.beginPath();ctx.moveTo(ax,ay-14);ctx.lineTo(ax,ay+14);ctx.stroke();ctx.beginPath();ctx.arc(ax,ay,9,0,Math.PI*2);ctx.stroke();}
  gs.floats.forEach(f=>{const sx=f.x-cam;ctx.globalAlpha=Math.max(0,f.life>1?1:f.life);ctx.font='bold 15px sans-serif';ctx.textAlign='center';ctx.strokeStyle='#000';ctx.lineWidth=3;ctx.strokeText(f.text,sx,f.y);ctx.fillStyle='#fff';ctx.fillText(f.text,sx,f.y);ctx.globalAlpha=1;ctx.textAlign='left';});
}

function drawCanyon(cam){
  const sky=ctx.createLinearGradient(0,0,0,H);sky.addColorStop(0,'#70b7dc');sky.addColorStop(.5,'#dce3c3');sky.addColorStop(1,'#d28b4a');ctx.fillStyle=sky;ctx.fillRect(0,0,W,H);
  ctx.fillStyle='#b86435';ctx.beginPath();ctx.moveTo(0,110);ctx.lineTo(100,45);ctx.lineTo(190,130);ctx.lineTo(285,66);ctx.lineTo(390,142);ctx.lineTo(500,48);ctx.lineTo(610,134);ctx.lineTo(720,62);ctx.lineTo(720,210);ctx.lineTo(0,210);ctx.closePath();ctx.fill();
  ctx.fillStyle='#8a3e26';ctx.beginPath();ctx.moveTo(0,175);ctx.lineTo(95,105);ctx.lineTo(180,185);ctx.lineTo(265,112);ctx.lineTo(350,192);ctx.lineTo(450,105);ctx.lineTo(560,185);ctx.lineTo(650,116);ctx.lineTo(720,170);ctx.lineTo(720,260);ctx.lineTo(0,260);ctx.closePath();ctx.fill();
  ctx.fillStyle='#d48a42';ctx.fillRect(0,H/2-62,W,124);ctx.fillStyle='#bd6e32';for(let px=(-cam%72+72)%72;px<W;px+=72){ctx.beginPath();ctx.ellipse(px,H/2+8,38,7,0,0,Math.PI*2);ctx.fill();}
  ctx.fillStyle='#6f351f';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(82,0);ctx.lineTo(45,135);ctx.lineTo(0,180);ctx.closePath();ctx.fill();ctx.beginPath();ctx.moveTo(W,0);ctx.lineTo(W-82,0);ctx.lineTo(W-45,135);ctx.lineTo(W,180);ctx.closePath();ctx.fill();
}

function drawRocketBase(cam){
  const sky=ctx.createLinearGradient(0,0,0,H);sky.addColorStop(0,'#081a3c');sky.addColorStop(.7,'#21385d');sky.addColorStop(1,'#4d5a63');ctx.fillStyle=sky;ctx.fillRect(0,0,W,H);
  ctx.fillStyle='#17232e';ctx.fillRect(0,H/2-62,W,124);ctx.fillStyle='#344653';for(let x=(-cam%80+80)%80;x<W;x+=80)ctx.fillRect(x,H/2-60,3,120);for(let y=H/2-45;y<H/2+60;y+=28)ctx.fillRect(0,y,W,2);
  ctx.fillStyle='#627888';for(let i=0;i<26;i++){const x=(i*137-cam*.15)%W;ctx.fillRect(x<0?x+W:x,35+(i*47)%120,2,2);}
}

function drawRocket(r,x){
  ctx.save();ctx.translate(x,r.y);if(r.launched)ctx.translate(0,-r.launchT*180);ctx.rotate((1-r.align)*Math.PI/4);ctx.translate(0,-112);
  ctx.fillStyle='#aab9c5';ctx.beginPath();ctx.roundRect(-20,-130,40,190,18);ctx.fill();ctx.fillStyle='#e33b35';ctx.beginPath();ctx.moveTo(-20,-112);ctx.lineTo(0,-156);ctx.lineTo(20,-112);ctx.closePath();ctx.fill();
  ctx.fillStyle='#334a62';ctx.fillRect(-13,-65,26,52);ctx.fillStyle='#233244';ctx.beginPath();ctx.moveTo(-20,55);ctx.lineTo(-45,78);ctx.lineTo(-20,70);ctx.closePath();ctx.fill();ctx.beginPath();ctx.moveTo(20,55);ctx.lineTo(45,78);ctx.lineTo(20,70);ctx.closePath();ctx.fill();
  ctx.fillStyle='#17212a';ctx.font='bold 9px sans-serif';ctx.textAlign='center';ctx.fillText('# Neo Armstrong',0,-42);ctx.restore();
  if(r.align>=1&&!r.launched){ctx.fillStyle='#8b2020';ctx.fillRect(x+28,r.y-244,30,18);ctx.fillStyle='#ff2525';ctx.beginPath();ctx.arc(x+43,r.y-235,7,0,Math.PI*2);ctx.fill();ctx.fillStyle='#fff';ctx.font='10px sans-serif';ctx.textAlign='center';ctx.fillText('ปล่อย',x+43,r.y-252);}
  ctx.textAlign='left';
}

function drawBarrier(o,x){
  if(o.hp<=0)return;
  ctx.fillStyle='#4c4039';ctx.beginPath();ctx.moveTo(x+o.w/2,o.y);ctx.lineTo(x+o.w+16,o.y+26);ctx.lineTo(x+o.w+7,o.y+o.h-22);ctx.lineTo(x+o.w/2,o.y+o.h);ctx.lineTo(x-9,o.y+o.h-28);ctx.lineTo(x-13,o.y+30);ctx.closePath();ctx.fill();
  ctx.strokeStyle='#27211f';ctx.lineWidth=3;ctx.stroke();ctx.strokeStyle='#85756a';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x+o.w/2,o.y+15);ctx.lineTo(x+o.w/2-8,o.y+o.h-18);ctx.moveTo(x-2,o.y+o.h*.35);ctx.lineTo(x+o.w+4,o.y+o.h*.5);ctx.stroke();
  ctx.fillStyle='rgba(0,0,0,.65)';ctx.fillRect(x-8,8,o.w+16,12);ctx.fillStyle='#ff9060';ctx.fillRect(x-8,8,(o.w+16)*o.hp/o.maxHp,12);
}

function drawMuscleMan(wm,sx,sy){
  const{dir,frame,dead,dT,hf,st,hp,maxHp,runner}=wm;
  ctx.save();if(hf>0)ctx.globalAlpha=.4+Math.sin(Date.now()/25)*.4;
  ctx.translate(sx,sy);if(dead){ctx.globalAlpha=Math.max(0,1-dT/2.2);ctx.rotate(Math.PI/2*Math.min(1,dT*2.5));}ctx.scale(dir,1);
  const step=dead?0:Math.sin(frame*Math.PI/2)*6;
  ctx.fillStyle='rgba(0,0,0,.2)';ctx.beginPath();ctx.ellipse(0,29,19,5,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#274b72';ctx.beginPath();ctx.roundRect(-14,8,11,21+step,4);ctx.fill();ctx.beginPath();ctx.roundRect(3,8,11,21-step,4);ctx.fill();
  ctx.fillStyle='#d69a68';ctx.beginPath();ctx.roundRect(-15,-9,30,25,8);ctx.fill();ctx.fillStyle='#b9784f';ctx.beginPath();ctx.arc(-17,0,7,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(17,0,7,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#e0a271';ctx.beginPath();ctx.roundRect(-22,-7,8,22,4);ctx.fill();ctx.beginPath();ctx.roundRect(14,-7,8,22,4);ctx.fill();
  ctx.fillStyle='#d69a68';ctx.beginPath();ctx.arc(0,-23,14,0,Math.PI*2);ctx.fill();ctx.fillStyle='#38200f';ctx.beginPath();ctx.arc(0,-31,14,Math.PI,0);ctx.fill();
  ctx.fillStyle='#222';ctx.beginPath();ctx.arc(-5,-23,2,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(5,-23,2,0,Math.PI*2);ctx.fill();ctx.strokeStyle='#7b321f';ctx.lineWidth=2;ctx.beginPath();ctx.arc(0,-16,5,.15,Math.PI-.15);ctx.stroke();
  if(!dead&&hp<maxHp){ctx.fillStyle='rgba(0,0,0,.65)';ctx.fillRect(-18,-48,36,6);ctx.fillStyle=runner?'#ffb000':'#ff6040';ctx.fillRect(-18,-48,36*hp/maxHp,6);}
  if(runner&&!dead){ctx.fillStyle='#ffd33d';ctx.font='12px sans-serif';ctx.fillText('⚡',-6,-53);}
  if(st>0&&!dead){ctx.font='16px serif';ctx.fillText('😵',-10,-56);}
  ctx.restore();
}

function drawNerd(x,y,dir,frame,inv){
  if(inv&&Math.floor(Date.now()/80)%2===0)return;
  ctx.save();ctx.translate(x,y);ctx.scale(dir,1);
  ctx.beginPath();ctx.ellipse(0,24,14,4,0,0,Math.PI*2);ctx.fillStyle='rgba(0,0,0,.18)';ctx.fill();
  const lb=Math.sin(frame*Math.PI/2)*5;
  ctx.fillStyle='#3a4a8a';ctx.beginPath();ctx.roundRect(-9,10,8,17+lb,3);ctx.fill();ctx.beginPath();ctx.roundRect(2,10,8,17-lb,3);ctx.fill();
  ctx.fillStyle='#1a1a1a';ctx.beginPath();ctx.ellipse(-6,28+lb,7,4,.1,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(5,28-lb,7,4,.1,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#f0f0ff';ctx.beginPath();ctx.roundRect(-11,-8,22,20,4);ctx.fill();
  ctx.strokeStyle='#ccc';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(0,-8);ctx.lineTo(0,10);ctx.stroke();
  ctx.fillStyle='#dde';ctx.beginPath();ctx.roundRect(-9,-5,8,7,2);ctx.fill();
  const as=Math.sin(frame*Math.PI/2)*10;
  ctx.fillStyle='#f0f0ff';
  ctx.save();ctx.translate(-11,-3);ctx.rotate(as*Math.PI/180);ctx.beginPath();ctx.roundRect(-3,0,7,15,3);ctx.fill();ctx.fillStyle='#ffddb0';ctx.beginPath();ctx.ellipse(0,16,4,4,0,0,Math.PI*2);ctx.fill();ctx.restore();
  ctx.save();ctx.translate(11,-3);ctx.rotate(-as*Math.PI/180);ctx.fillStyle='#f0f0ff';ctx.beginPath();ctx.roundRect(-4,0,7,15,3);ctx.fill();ctx.fillStyle='#ffddb0';ctx.beginPath();ctx.ellipse(1,16,4,4,0,0,Math.PI*2);ctx.fill();ctx.restore();
  ctx.fillStyle='#ffddb0';ctx.beginPath();ctx.arc(0,-17,12,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#1a1a1a';ctx.beginPath();ctx.arc(0,-25,12,Math.PI,0);ctx.fill();ctx.beginPath();ctx.ellipse(-4,-25,5,4,.5,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(5,-24,4,3,-.4,0,Math.PI*2);ctx.fill();
  ctx.strokeStyle='#1a1a1a';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(8,-28);ctx.bezierCurveTo(14,-32,18,-28,16,-24);ctx.stroke();
  ctx.strokeStyle='#1a1a1a';ctx.lineWidth=2.2;
  ctx.beginPath();ctx.roundRect(-10,-21,9,8,3);ctx.stroke();ctx.fillStyle='rgba(120,200,255,.28)';ctx.fill();
  ctx.beginPath();ctx.roundRect(1,-21,9,8,3);ctx.stroke();ctx.fillStyle='rgba(120,200,255,.28)';ctx.fill();
  ctx.beginPath();ctx.moveTo(-1,-18);ctx.lineTo(1,-18);ctx.stroke();ctx.beginPath();ctx.moveTo(-10,-18);ctx.lineTo(-14,-16);ctx.stroke();ctx.beginPath();ctx.moveTo(10,-18);ctx.lineTo(14,-16);ctx.stroke();
  ctx.fillStyle='#222';ctx.beginPath();ctx.arc(-6,-17.5,1.8,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(5.5,-17.5,1.8,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='rgba(255,255,255,.6)';ctx.beginPath();ctx.arc(-8,-20,1.5,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(3,-20,1.5,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#c0392b';ctx.beginPath();ctx.arc(0,-12,3,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='rgba(80,180,255,.85)';ctx.beginPath();ctx.arc(13,-22,3.5,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(15,-15,2.5,0,Math.PI*2);ctx.fill();
  ctx.restore();
}

function drawHunter(p,x,y){
  const{dir,frame,shootCD}=p;
  ctx.save();ctx.translate(x,y);ctx.scale(dir,1);
  ctx.beginPath();ctx.ellipse(0,22,13,4,0,0,Math.PI*2);ctx.fillStyle='rgba(0,0,0,.18)';ctx.fill();
  const lb=Math.sin(frame*Math.PI/2)*5;
  ctx.fillStyle='#4a2e10';ctx.beginPath();ctx.roundRect(-9,10,8,17+lb,3);ctx.fill();ctx.beginPath();ctx.roundRect(2,10,8,17-lb,3);ctx.fill();
  ctx.fillStyle='#3a1a08';ctx.beginPath();ctx.ellipse(-6,28+lb,7,4,.1,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(5,28-lb,7,4,.1,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#6b5a2a';ctx.beginPath();ctx.roundRect(-11,-8,22,20,4);ctx.fill();ctx.fillStyle='#5a4a1a';ctx.beginPath();ctx.roundRect(-2,-8,4,20,1);ctx.fill();
  ctx.fillStyle='#7a6030';ctx.beginPath();ctx.roundRect(-10,-3,7,8,2);ctx.fill();ctx.beginPath();ctx.roundRect(3,-3,7,8,2);ctx.fill();
  ctx.fillStyle='#c8a070';ctx.save();ctx.translate(-11,-3);ctx.beginPath();ctx.roundRect(-3,0,7,15,3);ctx.fill();ctx.restore();
  ctx.save();ctx.translate(13,-2);ctx.rotate(-.25);ctx.fillStyle='#c8a070';ctx.beginPath();ctx.roundRect(-3,0,7,16,3);ctx.fill();
  ctx.save();ctx.translate(0,14);ctx.rotate(.1);
  ctx.fillStyle='#5C3310';ctx.beginPath();ctx.roundRect(-3,0,7,18,2);ctx.fill();ctx.fillStyle='#3a3a3a';ctx.beginPath();ctx.roundRect(-2,-22,4,24,1);ctx.fill();ctx.fillStyle='#444';ctx.beginPath();ctx.roundRect(-4,-8,9,10,2);ctx.fill();ctx.fillStyle='#222';ctx.beginPath();ctx.roundRect(-1,-24,2,4,1);ctx.fill();
  if(shootCD>0.3){ctx.fillStyle='rgba(255,200,0,.9)';ctx.beginPath();ctx.arc(0,-23,6,0,Math.PI*2);ctx.fill();}
  ctx.restore();ctx.restore();
  ctx.strokeStyle='#8B4513';ctx.lineWidth=1.8;ctx.beginPath();ctx.moveTo(11,-5);ctx.bezierCurveTo(-2,-14,-12,-4,-11,8);ctx.stroke();
  ctx.fillStyle='#c8a070';ctx.beginPath();ctx.arc(0,-16,12,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#4a3000';ctx.beginPath();ctx.roundRect(-10,-35,20,13,3);ctx.fill();ctx.fillStyle='#5a3800';ctx.beginPath();ctx.ellipse(0,-27,14,5,0,0,Math.PI*2);ctx.fill();ctx.fillStyle='#8B6000';ctx.beginPath();ctx.roundRect(-9,-34,18,3,1);ctx.fill();
  ctx.fillStyle='#222';ctx.beginPath();ctx.arc(-5,-17,2,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(5,-17,2,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#b07850';ctx.beginPath();ctx.ellipse(0,-13,2.5,2,0,0,Math.PI*2);ctx.fill();
  ctx.strokeStyle='#3a1800';ctx.lineWidth=1.8;ctx.beginPath();ctx.moveTo(-6,-10);ctx.lineTo(-1,-9);ctx.stroke();ctx.beginPath();ctx.moveTo(6,-10);ctx.lineTo(1,-9);ctx.stroke();
  ctx.beginPath();ctx.arc(0,-8,4,.2,Math.PI-.2);ctx.stroke();
  ctx.restore();
}

function drawWildman(wm,sx,sy){
  const{dir,frame,dead,dT,hf,st,hp}=wm;
  ctx.save();if(hf>0)ctx.globalAlpha=.4+Math.sin(Date.now()/25)*.4;
  if(dead){ctx.globalAlpha=Math.max(0,1-dT/2.2);ctx.translate(sx,sy);ctx.rotate(Math.PI/2*Math.min(1,dT*2.5));ctx.scale(dir,1);_wb(frame,false,true);ctx.restore();return;}
  ctx.translate(sx,sy-28);ctx.scale(dir,1);_wb(frame,st>0,false);
  if(hp<3){ctx.fillStyle='rgba(0,0,0,.5)';ctx.beginPath();ctx.roundRect(-16,-44,32,7,3);ctx.fill();ctx.fillStyle=hp===2?'#ff0':'#f00';ctx.beginPath();ctx.roundRect(-16,-44,hp/3*32,7,3);ctx.fill();}
  ctx.restore();
}
function _wb(frame,stun,dead){
  const sk='#c68642',lb=dead?0:Math.sin(frame*Math.PI/2)*5;
  if(!dead){ctx.beginPath();ctx.ellipse(0,62,18,5,0,0,Math.PI*2);ctx.fillStyle='rgba(0,0,0,.15)';ctx.fill();}
  ctx.fillStyle=sk;ctx.beginPath();ctx.roundRect(-11,32,10,18+lb,4);ctx.fill();ctx.beginPath();ctx.roundRect(2,32,10,18-lb,4);ctx.fill();
  ctx.fillStyle='#a0522d';ctx.beginPath();ctx.ellipse(-7,50+lb,8,4,.2,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(6,50-lb,8,4,.2,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#8B4513';ctx.beginPath();ctx.moveTo(-15,22);ctx.lineTo(15,22);ctx.lineTo(12,38);ctx.lineTo(-12,38);ctx.closePath();ctx.fill();
  ctx.strokeStyle='#5C2D0A';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-15,22);ctx.lineTo(15,22);ctx.stroke();
  ctx.fillStyle=sk;ctx.beginPath();ctx.roundRect(-13,-2,26,26,5);ctx.fill();
  ctx.strokeStyle='#b07030';ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(-5,8,7,.3,Math.PI-.3);ctx.stroke();ctx.beginPath();ctx.arc(5,8,7,.3,Math.PI-.3);ctx.stroke();
  const as=dead?0:Math.sin(frame*Math.PI/2)*8;
  ctx.fillStyle=sk;ctx.save();ctx.translate(-13,2);ctx.rotate(-.4+as*.04);ctx.beginPath();ctx.roundRect(-4,0,8,22,4);ctx.fill();ctx.restore();
  ctx.save();ctx.translate(13,2);ctx.rotate(.4-as*.04);ctx.beginPath();ctx.roundRect(-4,0,8,22,4);ctx.fill();ctx.fillStyle='#5C3317';ctx.beginPath();ctx.roundRect(-2,18,6,26,3);ctx.fill();ctx.fillStyle='#7a4520';ctx.beginPath();ctx.ellipse(1,18,9,7,.2,0,Math.PI*2);ctx.fill();ctx.restore();
  ctx.fillStyle=sk;ctx.beginPath();ctx.arc(0,-14,14,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#2c1400';ctx.beginPath();ctx.arc(0,-22,14,Math.PI,0);ctx.fill();ctx.beginPath();ctx.ellipse(-14,-14,5,11,-.3,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(14,-14,5,11,.3,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(0,-4,9,6,0,0,Math.PI*2);ctx.fill();
  if(dead){
    ctx.strokeStyle='#333';ctx.lineWidth=2;[[-5,-15],[5,-15]].forEach(([ex,ey])=>{ctx.beginPath();ctx.moveTo(ex-3,ey-3);ctx.lineTo(ex+3,ey+3);ctx.stroke();ctx.beginPath();ctx.moveTo(ex+3,ey-3);ctx.lineTo(ex-3,ey+3);ctx.stroke();});
    ctx.fillStyle='#ff69b4';ctx.beginPath();ctx.ellipse(0,-6,3,5,0,0,Math.PI*2);ctx.fill();
  }else{
    ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(-5,-15,4,3.5,0,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.ellipse(5,-15,4,3.5,0,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='#111';ctx.beginPath();ctx.arc(-5,-15,2.2,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(5,-15,2.2,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='#2c1400';ctx.lineWidth=2.2;ctx.beginPath();ctx.moveTo(-9,-20);ctx.lineTo(-2,-18);ctx.stroke();ctx.beginPath();ctx.moveTo(9,-20);ctx.lineTo(2,-18);ctx.stroke();
    ctx.fillStyle='#b07030';ctx.beginPath();ctx.ellipse(0,-11,4,3,0,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='#7a0000';ctx.beginPath();ctx.arc(0,-6,5,.1,Math.PI-.1);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(-3,-7,2,0,Math.PI*2);ctx.fill();ctx.beginPath();ctx.arc(3,-7,2,0,Math.PI*2);ctx.fill();
  }
  if(stun){ctx.font='16px serif';ctx.fillStyle='#fff';ctx.fillText('😵',-10,-38);}
}

function drawTree(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#5C3317';ctx.beginPath();ctx.roundRect(-5,0,10,38,3);ctx.fill();ctx.fillStyle='#1a5c08';ctx.beginPath();ctx.arc(0,-2,27,0,Math.PI*2);ctx.fill();ctx.fillStyle='#267a10';ctx.beginPath();ctx.arc(-7,3,19,0,Math.PI*2);ctx.fill();ctx.fillStyle='#32a016';ctx.beginPath();ctx.arc(5,-5,15,0,Math.PI*2);ctx.fill();ctx.restore();}
function drawExit(x,y){const g=ctx.createRadialGradient(x+30,y,8,x+30,y,90);g.addColorStop(0,'rgba(255,255,80,.22)');g.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(x+30,y,90,0,Math.PI*2);ctx.fill();ctx.fillStyle='#8B6914';ctx.beginPath();ctx.roundRect(x-6,y-86,13,86,3);ctx.fill();ctx.beginPath();ctx.roundRect(x+57,y-86,13,86,3);ctx.fill();ctx.fillStyle='#a07820';ctx.beginPath();ctx.roundRect(x-10,y-91,80,15,5);ctx.fill();ctx.fillStyle='#ffe000';ctx.beginPath();ctx.roundRect(x+2,y-82,56,30,6);ctx.fill();ctx.fillStyle='#c00000';ctx.font='bold 11px sans-serif';ctx.fillText('ทางออก',x+5,y-63);ctx.font='18px serif';ctx.fillText('🚪',x+18,y-46);}

function showResult(d){
  showScreen('result');const win=d.result==='win';
  document.getElementById('r-title').textContent=win?'🎉 รอดแล้ว!':'💀 โดนเกเร!';
  document.getElementById('r-desc').textContent=win?d.nerdName+' วิ่งรอดใน '+d.time+' วินาที!':d.nerdName+' โดนคนป่าเกเร... RIP 😱 ('+d.time+'s)';
  document.getElementById('r-scores').innerHTML='<p style="font-size:13px;margin-bottom:6px">🏆 สรุปนายพราน:</p>'+(d.hunters||[]).map((h,i)=>'<div class="pl-item"><span>'+(['🥇','🥈','🥉'][i]||'▫️')+'</span><span style="flex:1">'+h.name+'</span><span>ยิงได้ '+h.kills+' คน</span></div>').join('');
}

let aC=null;
function gAC(){if(!aC)aC=new(window.AudioContext||window.webkitAudioContext)();return aC;}
function sfxShoot(){const ac=gAC();const o=ac.createOscillator();const g=ac.createGain();o.connect(g);g.connect(ac.destination);o.type='square';o.frequency.setValueAtTime(900,ac.currentTime);o.frequency.exponentialRampToValueAtTime(200,ac.currentTime+.07);g.gain.setValueAtTime(.1,ac.currentTime);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+.09);o.start(ac.currentTime);o.stop(ac.currentTime+.1);}
function sfxHit(){const ac=gAC();const o=ac.createOscillator();const g=ac.createGain();o.connect(g);g.connect(ac.destination);o.type='sawtooth';o.frequency.setValueAtTime(260,ac.currentTime);o.frequency.exponentialRampToValueAtTime(60,ac.currentTime+.14);g.gain.setValueAtTime(.25,ac.currentTime);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+.16);o.start(ac.currentTime);o.stop(ac.currentTime+.18);}
function sfxCaught(){const ac=gAC();const o=ac.createOscillator();const g=ac.createGain();o.connect(g);g.connect(ac.destination);o.type='sawtooth';o.frequency.setValueAtTime(400,ac.currentTime);o.frequency.exponentialRampToValueAtTime(80,ac.currentTime+.45);g.gain.setValueAtTime(.45,ac.currentTime);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+.5);o.start(ac.currentTime);o.stop(ac.currentTime+.55);}

document.getElementById('name-in').value='ผู้เล่น'+Math.floor(Math.random()*99+1);
document.getElementById('code-in').addEventListener('keydown',e=>{if(e.key==='Enter')doJoin();});

function resizeApp(){
  const app=document.getElementById('app');
  const dw=780,dh=630;
  const scale=Math.min(window.innerWidth/dw,window.innerHeight/dh);
  app.style.transform='scale('+scale+')';
  app.style.left=((window.innerWidth-dw*scale)/2)+'px';
  app.style.top=((window.innerHeight-dh*scale)/2)+'px';
}
resizeApp();
window.addEventListener('resize',resizeApp);
</script>
</body>
</html>"""

with open('index.html','w',encoding='utf-8') as f:
    f.write(html)
print('Done!')
