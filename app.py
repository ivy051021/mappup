import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="BLIND PATH // 8-BIT",
    page_icon="👾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Streamlit 기본 여백 및 UI 숨기기 (완전한 검은색 8-bit 몰입감 조성)
st.markdown("""
    <style>
        .stApp {
            background-color: #000000;
            color: #FFFFFF;
        }
        header, footer, #MainMenu {
            visibility: hidden;
        }
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 0rem;
            max-width: 720px;
        }
    </style>
""", unsafe_allow_html=True)

game_html = """
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

  * {
    box-sizing: border-box;
    user-select: none;
  }

  body {
    margin: 0;
    padding: 0;
    background-color: #000000;
    color: #ffffff;
    font-family: 'Press Start 2P', monospace;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }

  #hud {
    width: 560px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 4px;
    font-size: 13px;
    letter-spacing: 1px;
    border-bottom: 2px solid #ffffff;
    margin-bottom: 14px;
  }

  #game-container {
    position: relative;
    width: 560px;
    height: 560px;
    border: 4px solid #ffffff;
    background-color: #000000;
    box-shadow: 0 0 20px rgba(255, 255, 255, 0.15);
  }

  canvas {
    display: block;
    image-rendering: pixelated;
  }

  /* CRT 모니터 스캔라인 및 Stage 4 공포 비네팅 효과 */
  .scanlines {
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: linear-gradient(
      rgba(18, 16, 16, 0) 50%, 
      rgba(0, 0, 0, 0.35) 50%
    );
    background-size: 100% 4px;
    pointer-events: none;
    z-index: 5;
  }

  .horror-vignette {
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    box-shadow: inset 0 0 110px 45px #000000;
    pointer-events: none;
    z-index: 6;
    opacity: 0;
    transition: opacity 0.8s ease;
  }

  #overlay {
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.92);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    z-index: 10;
    padding: 20px;
  }

  h1 {
    font-size: 24px;
    margin-bottom: 20px;
    line-height: 1.5;
    text-shadow: 3px 3px 0px #444;
  }

  p {
    font-size: 11px;
    line-height: 1.9;
    color: #cccccc;
    margin-bottom: 28px;
  }

  button {
    background: #000000;
    color: #ffffff;
    border: 3px solid #ffffff;
    padding: 14px 24px;
    font-family: 'Press Start 2P', monospace;
    font-size: 13px;
    cursor: pointer;
    transition: all 0.1s;
  }

  button:hover {
    background: #ffffff;
    color: #000000;
  }

  #status-bar {
    width: 560px;
    margin-top: 12px;
    font-size: 11px;
    color: #aaaaaa;
    display: flex;
    justify-content: space-between;
  }

  /* 모바일/마우스 유저용 보조 십자키 */
  .dpad {
    margin-top: 14px;
    display: grid;
    grid-template-columns: repeat(3, 44px);
    grid-template-rows: repeat(2, 44px);
    gap: 6px;
  }
  .dpad button {
    padding: 0;
    font-size: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .dpad .up { grid-column: 2; grid-row: 1; }
  .dpad .left { grid-column: 1; grid-row: 2; }
  .dpad .down { grid-column: 2; grid-row: 2; }
  .dpad .right { grid-column: 3; grid-row: 2; }

  /* 강제 종료(크래시) 화면 */
  #crash-screen {
    display: none;
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: #000000;
    color: #ffffff;
    z-index: 9999;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-family: 'Press Start 2P', monospace;
    text-align: center;
  }
</style>
</head>
<body>

  <div id="hud">
    <span id="stage-display">STAGE 1/4</span>
    <span id="phase-display">READY</span>
    <span id="timer-display">TIME: --</span>
  </div>

  <div id="game-container">
    <canvas id="gameCanvas" width="560" height="560"></canvas>
    <div class="scanlines"></div>
    <div class="horror-vignette" id="vignette"></div>

    <div id="overlay">
      <h1 id="overlay-title">BLIND PATH<br>8-BIT</h1>
      <p id="overlay-desc">
        순차적으로 울리는 8-BIT 신호와<br>
        하얀 선의 경로를 기억하십시오.<br><br>
        화면이 암전되면 기억에 의존해<br>
        목적지까지 이동해야 합니다.<br><br>
        [조작: 방향키 / WASD]
      </p>
      <button id="start-btn" onclick="startGame()">INSERT COIN / START</button>
    </div>
  </div>

  <div id="status-bar">
    <span id="hint-text">STEP: 0 / 0</span>
    <span>ESC: RESET</span>
  </div>

  <div class="dpad">
    <button class="up" onclick="handleMove(0, -1)">▲</button>
    <button class="left" onclick="handleMove(-1, 0)">◀</button>
    <button class="down" onclick="handleMove(0, 1)">▼</button>
    <button class="right" onclick="handleMove(1, 0)">▶</button>
  </div>

  <div id="crash-screen">
    <p id="crash-msg" style="color:#ffffff; font-size:14px; line-height:2;">
      ERR_0x0000004F: SOUL_LOST_IN_DARKNESS<br><br>
      TIME EXCEEDED.<br>
      SYSTEM TERMINATED.
    </p>
  </div>

<script>
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const overlay = document.getElementById('overlay');
const overlayTitle = document.getElementById('overlay-title');
const overlayDesc = document.getElementById('overlay-desc');
const startBtn = document.getElementById('start-btn');
const stageDisplay = document.getElementById('stage-display');
const phaseDisplay = document.getElementById('phase-display');
const timerDisplay = document.getElementById('timer-display');
const hintText = document.getElementById('hint-text');
const vignette = document.getElementById('vignette');
const crashScreen = document.getElementById('crash-screen');

// 8-Bit Web Audio API 합성기
let audioCtx = null;
function initAudio() {
  if (!audioCtx) {
    audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  }
}

function playTone(freq, duration, type = 'square', vol = 0.12) {
  if (!audioCtx) return;
  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
  gain.gain.setValueAtTime(vol, audioCtx.currentTime);
  gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
  osc.connect(gain);
  gain.connect(audioCtx.destination);
  osc.start();
  osc.stop(audioCtx.currentTime + duration);
}

// 스테이지별 설정
// Stage 1: 기본 8x8 격자, 천천히 선 제시
// Stage 2: 10x10 격자, 길이가 길어지고 제시 속도 증가
// Stage 3: 12x12 격자, 페이크 갈림길(노이즈) 잠시 등장 + 빠른 제시
// Stage 4: 14x14 극악 난이도, 플레이어 위치 완전 투명화 + 기괴한 저음 + 18초 내 미클리어 시 강제 종료
const STAGE_CONFIG = {
  1: { grid: 8,  minSteps: 10, revealMs: 260, timeLimit: 30, hidePlayer: false, horror: false },
  2: { grid: 10, minSteps: 16, revealMs: 190, timeLimit: 30, hidePlayer: false, horror: false },
  3: { grid: 12, minSteps: 24, revealMs: 140, timeLimit: 25, hidePlayer: false, horror: false },
  4: { grid: 14, minSteps: 34, revealMs: 95,  timeLimit: 18, hidePlayer: true,  horror: true  }
};

let currentStage = 1;
let gameState = 'MENU'; // MENU, REVEAL, PLAY, TRANSITION, CRASH
let path = [];
let fakePaths = [];
let revealedCount = 0;
let playerPos = { x: 0, y: 0 };
let playerStepIndex = 0;
let timeLeft = 0;
let timerInterval = null;
let revealInterval = null;
let horrorDroneInterval = null;
let glitchTimer = 0;

// 무작위 비순환(Self-Avoiding) 경로 생성 알고리즘
function generateRandomPath(gridSize, targetLength) {
  for (let attempt = 0; attempt < 300; attempt++) {
    let startX = Math.floor(Math.random() * gridSize);
    let startY = Math.floor(Math.random() * gridSize);
    let visited = new Set([`${startX},${startY}`]);
    let currentPath = [{ x: startX, y: startY }];

    while (currentPath.length < targetLength) {
      let curr = currentPath[currentPath.length - 1];
      let dirs = [
        { dx: 0, dy: -1 }, { dx: 0, dy: 1 },
        { dx: -1, dy: 0 }, { dx: 1, dy: 0 }
      ].sort(() => Math.random() - 0.5);

      let moved = false;
      for (let d of dirs) {
        let nx = curr.x + d.dx;
        let ny = curr.y + d.dy;
        if (nx >= 0 && nx < gridSize && ny >= 0 && ny < gridSize && !visited.has(`${nx},${ny}`)) {
          visited.add(`${nx},${ny}`);
          currentPath.push({ x: nx, y: ny });
          moved = true;
          break;
        }
      }
      if (!moved) break;
    }

    if (currentPath.length >= targetLength) {
      return currentPath;
    }
  }
  // 폴백 직선/지그재그 경로
  return [{x:0, y:0}, {x:1, y:0}, {x:1, y:1}, {x:2, y:1}, {x:2, y:2}];
}

function startGame() {
  initAudio();
  currentStage = 1;
  overlay.style.display = 'none';
  setupStage(currentStage);
}

function setupStage(stage) {
  clearInterval(timerInterval);
  clearInterval(revealInterval);
  clearInterval(horrorDroneInterval);

  const cfg = STAGE_CONFIG[stage];
  stageDisplay.innerText = `STAGE ${stage}/4`;
  stageDisplay.style.color = cfg.horror ? '#888888' : '#ffffff';

  if (cfg.horror) {
    vignette.style.opacity = '1';
    document.getElementById('game-container').style.borderColor = '#444444';
    // 기괴한 8-bit 저주파 사운드 루프
    horrorDroneInterval = setInterval(() => {
      if (gameState === 'PLAY' || gameState === 'REVEAL') {
        playTone(42 + Math.random() * 18, 0.4, 'sawtooth', 0.08);
      }
    }, 650);
  } else {
    vignette.style.opacity = '0';
    document.getElementById('game-container').style.borderColor = '#ffffff';
  }

  path = generateRandomPath(cfg.grid, cfg.minSteps);
  playerPos = { ...path[0] };
  playerStepIndex = 0;
  revealedCount = 0;
  gameState = 'REVEAL';
  phaseDisplay.innerText = cfg.horror ? 'D O N T  B L I N K' : 'MEMORIZE!';
  hintText.innerText = `STEP: 0 / ${path.length - 1}`;
  timerDisplay.innerText = `TIME: ${cfg.timeLimit}s`;

  // Stage 3 & 4에서는 시각적 혼란을 주는 짧은 노이즈 선분 생성
  fakePaths = [];
  if (stage >= 3) {
    for (let i = 0; i < (stage === 4 ? 5 : 2); i++) {
      let branchFrom = path[Math.floor(Math.random() * (path.length - 2)) + 1];
      let fx = Math.min(cfg.grid - 1, Math.max(0, branchFrom.x + (Math.random() > 0.5 ? 1 : -1)));
      let fy = Math.min(cfg.grid - 1, Math.max(0, branchFrom.y + (Math.random() > 0.5 ? 1 : -1)));
      fakePaths.push([branchFrom, { x: fx, y: fy }]);
    }
  }

  // 순차적으로 "띵 띵 띵" 소리와 함께 경로 제시
  revealInterval = setInterval(() => {
    revealedCount++;
    // 음계가 조금씩 올라가는 8-bit 띵 소리
    const baseFreq = cfg.horror ? 180 : 440;
    const stepFreq = baseFreq + (revealedCount * (cfg.horror ? -3 : 22));
    playTone(Math.max(70, stepFreq), 0.11, cfg.horror ? 'sawtooth' : 'square', 0.14);

    if (revealedCount >= path.length) {
      clearInterval(revealInterval);
      setTimeout(() => {
        startPlayPhase(stage);
      }, cfg.horror ? 250 : 550);
    }
  }, cfg.revealMs);
}

function startPlayPhase(stage) {
  const cfg = STAGE_CONFIG[stage];
  gameState = 'PLAY';
  phaseDisplay.innerText = cfg.horror ? 'WHERE ARE YOU?' : 'GO!';
  timeLeft = cfg.timeLimit;

  // 암전 시작 효과음
  playTone(cfg.horror ? 65 : 220, 0.25, 'triangle', 0.15);

  timerInterval = setInterval(() => {
    timeLeft--;
    timerDisplay.innerText = `TIME: ${timeLeft}s`;

    // Stage 4 초읽기 심장박동 사운드
    if (cfg.horror && timeLeft <= 10 && timeLeft > 0) {
      playTone(55, 0.15, 'sawtooth', 0.18);
    }

    if (timeLeft <= 0) {
      clearInterval(timerInterval);
      if (stage === 4) {
        triggerSystemCrash();
      } else {
        handleFail('TIME OVER!');
      }
    }
  }, 1000);
}

function handleMove(dx, dy) {
  if (gameState !== 'PLAY') return;

  const cfg = STAGE_CONFIG[currentStage];
  const nextX = playerPos.x + dx;
  const nextY = playerPos.y + dy;

  // 격자 밖으로 나가면 실패
  if (nextX < 0 || nextX >= cfg.grid || nextY < 0 || nextY >= cfg.grid) {
    triggerPenalty();
    return;
  }

  const expectedNode = path[playerStepIndex + 1];

  if (expectedNode && nextX === expectedNode.x && nextY === expectedNode.y) {
    // 정답 경로 이동
    playerPos = { x: nextX, y: nextY };
    playerStepIndex++;
    hintText.innerText = `STEP: ${playerStepIndex} / ${path.length - 1}`;

    if (cfg.horror) {
      // Stage 4: 발소리조차 기괴하고 낮게 울림
      playTone(90 + Math.random() * 30, 0.08, 'sawtooth', 0.1);
    } else {
      playTone(520 + playerStepIndex * 18, 0.07, 'square', 0.1);
    }

    // 스테이지 클리어 체크
    if (playerStepIndex === path.length - 1) {
      clearInterval(timerInterval);
      clearInterval(horrorDroneInterval);
      playClearFanfare();

      if (currentStage < 4) {
        gameState = 'TRANSITION';
        phaseDisplay.innerText = 'CLEAR!';
        setTimeout(() => {
          currentStage++;
          setupStage(currentStage);
        }, 1200);
      } else {
        // Stage 4 극악 난이도 클리어
        gameState = 'MENU';
        vignette.style.opacity = '0';
        overlayTitle.innerText = 'YOU ESCAPED\nTHE ABYSS';
        overlayDesc.innerHTML = '어둠 속의 모든 경로를 돌파했습니다.<br>당신의 기억력은 인간을 초월했습니다.';
        startBtn.innerText = 'PLAY AGAIN';
        overlay.style.display = 'flex';
      }
    }
  } else {
    // 경로 이탈
    triggerPenalty();
  }
}

function triggerPenalty() {
  const cfg = STAGE_CONFIG[currentStage];
  playTone(110, 0.25, 'sawtooth', 0.2);

  if (currentStage === 4) {
    // Stage 4에서는 틀리면 시간도 3초 차감 + 시작점으로 강제 귀환
    timeLeft = Math.max(1, timeLeft - 3);
    timerDisplay.innerText = `TIME: ${timeLeft}s`;
    playerPos = { ...path[0] };
    playerStepIndex = 0;
    hintText.innerText = `STEP: ? / ${path.length - 1}`;
    glitchTimer = 12;
  } else {
    // 1~3 스테이지는 해당 스테이지 경로 재제시 또는 시작점 복귀
    handleFail('WRONG PATH!');
  }
}

function handleFail(reason) {
  clearInterval(timerInterval);
  clearInterval(revealInterval);
  gameState = 'TRANSITION';
  phaseDisplay.innerText = reason;
  setTimeout(() => {
    setupStage(currentStage);
  }, 1100);
}

// Stage 4 일정 시간 초과 시 게임이 그냥 꺼져버리는 연출
function triggerSystemCrash() {
  gameState = 'CRASH';
  clearInterval(timerInterval);
  clearInterval(revealInterval);
  clearInterval(horrorDroneInterval);

  // 기괴한 파열음 후 완전 암전 & 종료
  playTone(50, 0.8, 'sawtooth', 0.25);
  setTimeout(() => {
    crashScreen.style.display = 'flex';
    setTimeout(() => {
      document.getElementById('crash-msg').style.display = 'none';
      // 브라우저 탭 닫기 시도 (보안 정책상 막힐 경우 완전한 검은 화면으로 영구 정지)
      try { window.close(); } catch (e) {}
    }, 2200);
  }, 400);
}

function playClearFanfare() {
  const notes = [523.25, 659.25, 783.99, 1046.50];
  notes.forEach((freq, idx) => {
    setTimeout(() => playTone(freq, 0.14, 'square', 0.14), idx * 90);
  });
}

// 8-Bit 도트 핀(플레이어) 그리기
function drawPlayerPin(cx, cy, cellSize) {
  ctx.fillStyle = '#ffffff';
  const s = Math.max(3, Math.floor(cellSize / 7));
  // 8비트 위치 핀 픽셀 아트 형태
  ctx.fillRect(cx - s, cy - s * 2, s * 2, s);
  ctx.fillRect(cx - s * 2, cy - s, s * 4, s * 2);
  ctx.fillRect(cx - s, cy + s, s * 2, s);
  ctx.fillRect(cx - Math.floor(s/2), cy + s * 2, s, s);
  // 핀 중앙 검은 구멍
  ctx.fillStyle = '#000000';
  ctx.fillRect(cx - Math.floor(s/2), cy - Math.floor(s/2), s, s);
}

// 메인 렌더링 루프
function render() {
  ctx.fillStyle = '#000000';
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  if (gameState === 'MENU' || gameState === 'CRASH') {
    requestAnimationFrame(render);
    return;
  }

  const cfg = STAGE_CONFIG[currentStage];
  const cellSize = canvas.width / cfg.grid;

  // 희미한 8-bit 도트 격자 점 (Stage 4에서는 아예 안 보임)
  if (!cfg.horror) {
    ctx.fillStyle = '#222222';
    for (let x = 0; x < cfg.grid; x++) {
      for (let y = 0; y < cfg.grid; y++) {
        ctx.fillRect(x * cellSize + cellSize / 2 - 1, y * cellSize + cellSize / 2 - 1, 2, 2);
      }
    }
  }

  // Stage 4 노이즈 글리치 효과
  if (cfg.horror && (glitchTimer > 0 || Math.random() < 0.04)) {
    if (glitchTimer > 0) glitchTimer--;
    ctx.fillStyle = 'rgba(255, 255, 255, 0.08)';
    for (let i = 0; i < 6; i++) {
      ctx.fillRect(
        Math.random() * canvas.width,
        Math.random() * canvas.height,
        Math.random() * 80,
        2
      );
    }
  }

  // REVEAL 단계: 순차적으로 경로 선 그리기
  if (gameState === 'REVEAL' && revealedCount > 0) {
    ctx.strokeStyle = cfg.horror ? '#888888' : '#ffffff';
    ctx.lineWidth = cfg.horror ? 3 : 5;
    ctx.lineCap = 'square';
    ctx.beginPath();

    for (let i = 0; i < revealedCount; i++) {
      const px = path[i].x * cellSize + cellSize / 2;
      const py = path[i].y * cellSize + cellSize / 2;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.stroke();

    // Stage 3, 4 페이크 노이즈 선분
    if (fakePaths.length > 0 && revealedCount > Math.floor(path.length / 2)) {
      ctx.strokeStyle = '#444444';
      ctx.lineWidth = 2;
      fakePaths.forEach(fp => {
        ctx.beginPath();
        ctx.moveTo(fp[0].x * cellSize + cellSize / 2, fp[0].y * cellSize + cellSize / 2);
        ctx.lineTo(fp[1].x * cellSize + cellSize / 2, fp[1].y * cellSize + cellSize / 2);
        ctx.stroke();
      });
    }

    // 현재 제시되고 있는 끝점 깜빡임
    const tip = path[revealedCount - 1];
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(
      tip.x * cellSize + cellSize / 2 - 5,
      tip.y * cellSize + cellSize / 2 - 5,
      10, 10
    );

    // 목적지 도착 시 X 표시
    if (revealedCount === path.length) {
      const end = path[path.length - 1];
      const ex = end.x * cellSize + cellSize / 2;
      const ey = end.y * cellSize + cellSize / 2;
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(ex - 8, ey - 8); ctx.lineTo(ex + 8, ey + 8);
      ctx.moveTo(ex + 8, ey - 8); ctx.lineTo(ex - 8, ey + 8);
      ctx.stroke();
    }
  }

  // 플레이어 위치 핀 렌더링 (Stage 4에서는 플레이 중 완전히 보이지 않음!)
  const pCx = playerPos.x * cellSize + cellSize / 2;
  const pCy = playerPos.y * cellSize + cellSize / 2;

  if (gameState === 'REVEAL') {
    // 제시 단계에서는 시작 위치 핀 표시
    drawPlayerPin(pCx, pCy, cellSize);
  } else if (gameState === 'PLAY') {
    if (!cfg.hidePlayer) {
      drawPlayerPin(pCx, pCy, cellSize);
    } else {
      // Stage 4: 플레이어 핀이 완전히 투명함 (머릿속 좌표와 발소리만으로 이동)
    }
  } else if (gameState === 'TRANSITION') {
    // 실패/성공 시 정답 경로 잠깐 공개
    ctx.strokeStyle = '#555555';
    ctx.lineWidth = 3;
    ctx.beginPath();
    path.forEach((pt, idx) => {
      const x = pt.x * cellSize + cellSize / 2;
      const y = pt.y * cellSize + cellSize / 2;
      if (idx === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.stroke();
    drawPlayerPin(pCx, pCy, cellSize);
  }

  requestAnimationFrame(render);
}

// 키보드 이벤트 리스너
window.addEventListener('keydown', (e) => {
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', ' '].includes(e.key)) {
    e.preventDefault();
  }
  switch (e.key) {
    case 'ArrowUp': case 'w': case 'W': handleMove(0, -1); break;
    case 'ArrowDown': case 's': case 'S': handleMove(0, 1); break;
    case 'ArrowLeft': case 'a': case 'A': handleMove(-1, 0); break;
    case 'ArrowRight': case 'd': case 'D': handleMove(1, 0); break;
    case 'Escape':
      if (gameState !== 'MENU' && gameState !== 'CRASH') {
        setupStage(currentStage);
      }
      break;
  }
});

requestAnimationFrame(render);
</script>
</body>
</html>
"""

components.html(game_html, height=740)
