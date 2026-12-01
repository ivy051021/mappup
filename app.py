import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="BLIND PATH // 8-BIT",
    page_icon="👾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Streamlit 기본 UI 숨김 및 완전한 블랙 배경 적용
st.markdown("""
    <style>
        .stApp {
            background-color: #000000;
            color: #FFFFFF;
        }
        header, footer, #MainMenu, .stDeployButton {
            display: none !important;
        }
        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 0rem !important;
            max-width: 720px;
        }
        iframe {
            border: none !important;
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
    -webkit-user-select: none;
  }

  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    background-color: #000000;
    color: #ffffff;
    font-family: 'Press Start 2P', 'Courier New', monospace;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    overflow: hidden;
  }

  #hud {
    width: 520px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 4px;
    font-size: 12px;
    letter-spacing: 1px;
    border-bottom: 2px solid #ffffff;
    margin-bottom: 12px;
  }

  #game-container {
    position: relative;
    width: 520px;
    height: 520px;
    border: 4px solid #ffffff;
    background-color: #000000;
  }

  canvas {
    display: block;
    image-rendering: pixelated;
  }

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
    box-shadow: inset 0 0 100px 40px #000000;
    pointer-events: none;
    z-index: 6;
    opacity: 0;
    transition: opacity 0.8s ease;
  }

  #overlay {
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.94);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    z-index: 20;
    padding: 20px;
  }

  h1 {
    font-size: 22px;
    margin-bottom: 18px;
    line-height: 1.5;
  }

  p {
    font-size: 11px;
    line-height: 1.8;
    color: #cccccc;
    margin-bottom: 24px;
  }

  #start-btn {
    background: #000000;
    color: #ffffff;
    border: 3px solid #ffffff;
    padding: 14px 22px;
    font-family: 'Press Start 2P', 'Courier New', monospace;
    font-size: 12px;
    cursor: pointer;
    z-index: 30;
  }

  #start-btn:hover, #start-btn:active {
    background: #ffffff;
    color: #000000;
  }

  #status-bar {
    width: 520px;
    margin-top: 10px;
    font-size: 10px;
    color: #aaaaaa;
    display: flex;
    justify-content: space-between;
  }

  .dpad {
    margin-top: 12px;
    display: grid;
    grid-template-columns: repeat(3, 46px);
    grid-template-rows: repeat(2, 46px);
    gap: 6px;
  }
  .dpad button {
    background: #000000;
    color: #ffffff;
    border: 2px solid #ffffff;
    font-size: 14px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .dpad button:active {
    background: #ffffff;
    color: #000000;
  }
  .dpad .up { grid-column: 2; grid-row: 1; }
  .dpad .left { grid-column: 1; grid-row: 2; }
  .dpad .down { grid-column: 2; grid-row: 2; }
  .dpad .right { grid-column: 3; grid-row: 2; }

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
    text-align: center;
  }
</style>
</head>
<body tabindex="0">

  <div id="hud">
    <span id="stage-display">STAGE 1/4</span>
    <span id="phase-display">READY</span>
    <span id="timer-display">TIME: --</span>
  </div>

  <div id="game-container">
    <canvas id="gameCanvas" width="520" height="520"></canvas>
    <div class="scanlines"></div>
    <div class="horror-vignette" id="vignette"></div>

    <div id="overlay">
      <h1 id="overlay-title">BLIND PATH<br>8-BIT</h1>
      <p id="overlay-desc">
        순차적으로 울리는 8-BIT 신호와<br>
        하얀 선의 경로를 기억하십시오.<br><br>
        화면이 암전되면 기억에 의존해<br>
        목적지까지 이동해야 합니다.<br><br>
        [조작: 방향키 / WASD / 하단 버튼]
      </p>
      <button type="button" id="start-btn">INSERT COIN / START</button>
    </div>
  </div>

  <div id="status-bar">
    <span id="hint-text">STEP: 0 / 0</span>
    <span>ESC: RESET</span>
  </div>

  <div class="dpad">
    <button type="button" class="up" id="btn-up">▲</button>
    <button type="button" class="left" id="btn-left">◀</button>
    <button type="button" class="down" id="btn-down">▼</button>
    <button type="button" class="right" id="btn-right">▶</button>
  </div>

  <div id="crash-screen">
    <p id="crash-msg" style="color:#ffffff; font-size:13px; line-height:2;">
      ERR_0x0000004F: SOUL_LOST_IN_DARKNESS<br><br>
      TIME EXCEEDED.<br>
      SYSTEM TERMINATED.
    </p>
  </div>

<script>
(function() {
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

  // 오디오 초기화 (Streamlit iframe 보안 정책 예외 처리 포함)
  let audioCtx = null;
  function initAudio() {
    try {
      const AudioContextClass = window.AudioContext || window.webkitAudioContext;
      if (AudioContextClass) {
        if (!audioCtx) {
          audioCtx = new AudioContextClass();
        }
        if (audioCtx.state === 'suspended') {
          audioCtx.resume();
        }
      }
    } catch (e) {
      console.warn("Audio blocked by sandbox:", e);
    }
  }

  function playTone(freq, duration, type = 'square', vol = 0.12) {
    try {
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
    } catch (e) {}
  }

  const STAGE_CONFIG = {
    1: { grid: 8,  minSteps: 10, revealMs: 260, timeLimit: 30, hidePlayer: false, horror: false },
    2: { grid: 10, minSteps: 16, revealMs: 190, timeLimit: 30, hidePlayer: false, horror: false },
    3: { grid: 12, minSteps: 24, revealMs: 140, timeLimit: 25, hidePlayer: false, horror: false },
    4: { grid: 14, minSteps: 34, revealMs: 95,  timeLimit: 18, hidePlayer: true,  horror: true  }
  };

  let currentStage = 1;
  let gameState = 'MENU';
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

  function generateRandomPath(gridSize, targetLength) {
    for (let attempt = 0; attempt < 300; attempt++) {
      let startX = Math.floor(Math.random() * gridSize);
      let startY = Math.floor(Math.random() * gridSize);
      let visited = new Set([startX + ',' + startY]);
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
          if (nx >= 0 && nx < gridSize && ny >= 0 && ny < gridSize && !visited.has(nx + ',' + ny)) {
            visited.add(nx + ',' + ny);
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
    return [{x:0, y:0}, {x:1, y:0}, {x:1, y:1}, {x:2, y:1}, {x:2, y:2}];
  }

  function startGame() {
    initAudio();
    window.focus();
    document.body.focus();
    currentStage = 1;
    overlay.style.display = 'none';
    setupStage(currentStage);
  }

  function setupStage(stage) {
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    clearInterval(horrorDroneInterval);

    const cfg = STAGE_CONFIG[stage];
    stageDisplay.innerText = 'STAGE ' + stage + '/4';
    stageDisplay.style.color = cfg.horror ? '#888888' : '#ffffff';

    if (cfg.horror) {
      vignette.style.opacity = '1';
      document.getElementById('game-container').style.borderColor = '#444444';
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
    playerPos = { x: path[0].x, y: path[0].y };
    playerStepIndex = 0;
    revealedCount = 0;
    gameState = 'REVEAL';
    phaseDisplay.innerText = cfg.horror ? 'D O N T  B L I N K' : 'MEMORIZE!';
    hintText.innerText = 'STEP: 0 / ' + (path.length - 1);
    timerDisplay.innerText = 'TIME: ' + cfg.timeLimit + 's';

    fakePaths = [];
    if (stage >= 3) {
      const count = stage === 4 ? 5 : 2;
      for (let i = 0; i < count; i++) {
        let branchFrom = path[Math.floor(Math.random() * (path.length - 2)) + 1];
        let fx = Math.min(cfg.grid - 1, Math.max(0, branchFrom.x + (Math.random() > 0.5 ? 1 : -1)));
        let fy = Math.min(cfg.grid - 1, Math.max(0, branchFrom.y + (Math.random() > 0.5 ? 1 : -1)));
        fakePaths.push([branchFrom, { x: fx, y: fy }]);
      }
    }

    revealInterval = setInterval(() => {
      revealedCount++;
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

    playTone(cfg.horror ? 65 : 220, 0.25, 'triangle', 0.15);

    timerInterval = setInterval(() => {
      timeLeft--;
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';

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

    if (nextX < 0 || nextX >= cfg.grid || nextY < 0 || nextY >= cfg.grid) {
      triggerPenalty();
      return;
    }

    const expectedNode = path[playerStepIndex + 1];

    if (expectedNode && nextX === expectedNode.x && nextY === expectedNode.y) {
      playerPos = { x: nextX, y: nextY };
      playerStepIndex++;
      hintText.innerText = 'STEP: ' + playerStepIndex + ' / ' + (path.length - 1);

      if (cfg.horror) {
        playTone(90 + Math.random() * 30, 0.08, 'sawtooth', 0.1);
      } else {
        playTone(520 + playerStepIndex * 18, 0.07, 'square', 0.1);
      }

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
          gameState = 'MENU';
          vignette.style.opacity = '0';
          overlayTitle.innerHTML = 'YOU ESCAPED<br>THE ABYSS';
          overlayDesc.innerHTML = '어둠 속의 모든 경로를 돌파했습니다.<br>당신의 기억력은 인간을 초월했습니다.';
          startBtn.innerText = 'PLAY AGAIN';
          overlay.style.display = 'flex';
        }
      }
    } else {
      triggerPenalty();
    }
  }

  function triggerPenalty() {
    playTone(110, 0.25, 'sawtooth', 0.2);

    if (currentStage === 4) {
      timeLeft = Math.max(1, timeLeft - 3);
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';
      playerPos = { x: path[0].x, y: path[0].y };
      playerStepIndex = 0;
      hintText.innerText = 'STEP: ? / ' + (path.length - 1);
      glitchTimer = 12;
    } else {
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

  function triggerSystemCrash() {
    gameState = 'CRASH';
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    clearInterval(horrorDroneInterval);

    playTone(50, 0.8, 'sawtooth', 0.25);
    setTimeout(() => {
      crashScreen.style.display = 'flex';
      setTimeout(() => {
        document.getElementById('crash-msg').style.display = 'none';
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

  function drawPlayerPin(cx, cy, cellSize) {
    ctx.fillStyle = '#ffffff';
    const s = Math.max(3, Math.floor(cellSize / 7));
    ctx.fillRect(cx - s, cy - s * 2, s * 2, s);
    ctx.fillRect(cx - s * 2, cy - s, s * 4, s * 2);
    ctx.fillRect(cx - s, cy + s, s * 2, s);
    ctx.fillRect(cx - Math.floor(s/2), cy + s * 2, s, s);
    ctx.fillStyle = '#000000';
    ctx.fillRect(cx - Math.floor(s/2), cy - Math.floor(s/2), s, s);
  }

  function render() {
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    if (gameState === 'MENU' || gameState === 'CRASH') {
      requestAnimationFrame(render);
      return;
    }

    const cfg = STAGE_CONFIG[currentStage];
    const cellSize = canvas.width / cfg.grid;

    if (!cfg.horror) {
      ctx.fillStyle = '#222222';
      for (let x = 0; x < cfg.grid; x++) {
        for (let y = 0; y < cfg.grid; y++) {
          ctx.fillRect(x * cellSize + cellSize / 2 - 1, y * cellSize + cellSize / 2 - 1, 2, 2);
        }
      }
    }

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

      const tip = path[revealedCount - 1];
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(
        tip.x * cellSize + cellSize / 2 - 5,
        tip.y * cellSize + cellSize / 2 - 5,
        10, 10
      );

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

    const pCx = playerPos.x * cellSize + cellSize / 2;
    const pCy = playerPos.y * cellSize + cellSize / 2;

    if (gameState === 'REVEAL') {
      drawPlayerPin(pCx, pCy, cellSize);
    } else if (gameState === 'PLAY') {
      if (!cfg.hidePlayer) {
        drawPlayerPin(pCx, pCy, cellSize);
      }
    } else if (gameState === 'TRANSITION') {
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

  // 이벤트 바인딩 (클릭 + 터치 동시 지원)
  startBtn.addEventListener('click', startGame);
  document.getElementById('btn-up').addEventListener('click', () => handleMove(0, -1));
  document.getElementById('btn-down').addEventListener('click', () => handleMove(0, 1));
  document.getElementById('btn-left').addEventListener('click', () => handleMove(-1, 0));
  document.getElementById('btn-right').addEventListener('click', () => handleMove(1, 0));

  // 게임 화면 아무 곳이나 클릭하면 키보드 포커스 확보
  document.body.addEventListener('click', () => {
    window.focus();
  });

  window.addEventListener('keydown', (e) => {
    if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', ' '].includes(e.key)) {
      e.preventDefault();
    }
    if (gameState === 'MENU' && (e.key === 'Enter' || e.key === ' ')) {
      startGame();
      return;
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
})();
</script>
</body>
</html>
"""

components.html(game_html, height=700, scrolling=False)
