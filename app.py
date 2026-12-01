import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="BLIND PATH // 8-BIT",
    page_icon="👾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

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
    box-shadow: inset 0 0 110px 45px #000000;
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
        STAGE 1~3은 워밍업 구간입니다.<br>
        하지만 STAGE 4는 다릅니다...<br><br>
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

  let audioCtx = null;
  function initAudio() {
    try {
      const AudioContextClass = window.AudioContext || window.webkitAudioContext;
      if (AudioContextClass) {
        if (!audioCtx) audioCtx = new AudioContextClass();
        if (audioCtx.state === 'suspended') audioCtx.resume();
      }
    } catch (e) {}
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

  // Stage 1~3은 직관적이고 쉽게, Stage 4는 극악 공포 난이도로 설정
  const STAGE_CONFIG = {
    1: { grid: 5,  minSteps: 6,  revealMs: 360, timeLimit: 45, hidePlayer: false, horror: false },
    2: { grid: 6,  minSteps: 9,  revealMs: 300, timeLimit: 45, hidePlayer: false, horror: false },
    3: { grid: 7,  minSteps: 12, revealMs: 250, timeLimit: 40, hidePlayer: false, horror: false },
    4: { grid: 12, minSteps: 26, revealMs: 110, timeLimit: 20, hidePlayer: true,  horror: true  }
  };

  let currentStage = 1;
  let gameState = 'MENU';
  let path = [];
  let revealedCount = 0;
  let playerPos = { x: 0, y: 0 };
  let playerStepIndex = 0;
  let timeLeft = 0;
  let timerInterval = null;
  let revealInterval = null;
  let horrorDroneInterval = null;
  let glitchTimer = 0;
  let bumpFlashTimer = 0;

  function generateRandomPath(gridSize, targetLength) {
    for (let attempt = 0; attempt < 400; attempt++) {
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

    revealInterval = setInterval(() => {
      revealedCount++;
      const baseFreq = cfg.horror ? 180 : 440;
      const stepFreq = baseFreq + (revealedCount * (cfg.horror ? -3 : 28));
      playTone(Math.max(70, stepFreq), 0.12, cfg.horror ? 'sawtooth' : 'square', 0.14);

      if (revealedCount >= path.length) {
        clearInterval(revealInterval);
        setTimeout(() => {
          startPlayPhase(stage);
        }, cfg.horror ? 300 : 750);
      }
    }, cfg.revealMs);
  }

  function startPlayPhase(stage) {
    const cfg = STAGE_CONFIG[stage];
    gameState = 'PLAY';
    phaseDisplay.innerText = cfg.horror ? 'WHERE ARE YOU?' : 'GO!';
    timeLeft = cfg.timeLimit;

    playTone(cfg.horror ? 65 : 260, 0.22, 'triangle', 0.14);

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
        playTone(520 + playerStepIndex * 22, 0.08, 'square', 0.1);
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
          }, 1100);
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
    if (currentStage === 4) {
      // Stage 4: 가차 없이 3초 차감 + 시작점 강제 귀환
      playTone(95, 0.28, 'sawtooth', 0.22);
      timeLeft = Math.max(1, timeLeft - 3);
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';
      playerPos = { x: path[0].x, y: path[0].y };
      playerStepIndex = 0;
      hintText.innerText = 'STEP: ? / ' + (path.length - 1);
      glitchTimer = 14;
    } else {
      // Stage 1~3: 처음부터 다시 시작하지 않고 제자리에서 부드럽게 경고만 줌!
      playTone(180, 0.12, 'triangle', 0.15);
      bumpFlashTimer = 8;
      phaseDisplay.innerText = 'TRY AGAIN!';
      setTimeout(() => {
        if (gameState === 'PLAY') phaseDisplay.innerText = 'GO!';
      }, 450);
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
    ctx.fillStyle = bumpFlashTimer > 0 ? '#777777' : '#ffffff';
    if (bumpFlashTimer > 0) bumpFlashTimer--;
    const s = Math.max(4, Math.floor(cellSize / 8));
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

    // Stage 1~3은 격자 점이 뚜렷하게 보여 위치 파악이 쉬움
    if (!cfg.horror) {
      ctx.fillStyle = '#3a3a3a';
      for (let x = 0; x < cfg.grid; x++) {
        for (let y = 0; y < cfg.grid; y++) {
          ctx.fillRect(x * cellSize + cellSize / 2 - 2, y * cellSize + cellSize / 2 - 2, 4, 4);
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
      ctx.lineWidth = cfg.horror ? 3 : 6;
      ctx.lineCap = 'square';
      ctx.beginPath();

      for (let i = 0; i < revealedCount; i++) {
        const px = path[i].x * cellSize + cellSize / 2;
        const py = path[i].y * cellSize + cellSize / 2;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();

      const tip = path[revealedCount - 1];
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(
        tip.x * cellSize + cellSize / 2 - 6,
        tip.y * cellSize + cellSize / 2 - 6,
        12, 12
      );

      if (revealedCount === path.length) {
        const end = path[path.length - 1];
        const ex = end.x * cellSize + cellSize / 2;
        const ey = end.y * cellSize + cellSize / 2;
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(ex - 9, ey - 9); ctx.lineTo(ex + 9, ey + 9);
        ctx.moveTo(ex + 9, ey - 9); ctx.lineTo(ex - 9, ey + 9);
        ctx.stroke();
      }
    }

    const pCx = playerPos.x * cellSize + cellSize / 2;
    const pCy = playerPos.y * cellSize + cellSize / 2;

    if (gameState === 'REVEAL') {
      drawPlayerPin(pCx, pCy, cellSize);
    } else if (gameState === 'PLAY') {
      if (!cfg.hidePlayer) {
        // Stage 1~3에서는 이미 지나온 발자취도 희미한 점선으로 남겨주어 직관성 극대화
        if (playerStepIndex > 0) {
          ctx.strokeStyle = '#444444';
          ctx.lineWidth = 3;
          ctx.beginPath();
          for (let i = 0; i <= playerStepIndex; i++) {
            const tx = path[i].x * cellSize + cellSize / 2;
            const ty = path[i].y * cellSize + cellSize / 2;
            if (i === 0) ctx.moveTo(tx, ty);
            else ctx.lineTo(tx, ty);
          }
          ctx.stroke();
        }
        drawPlayerPin(pCx, pCy, cellSize);
      }
    } else if (gameState === 'TRANSITION') {
      ctx.strokeStyle = '#666666';
      ctx.lineWidth = 4;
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

  startBtn.addEventListener('click', startGame);
  document.getElementById('btn-up').addEventListener('click', () => handleMove(0, -1));
  document.getElementById('btn-down').addEventListener('click', () => handleMove(0, 1));
  document.getElementById('btn-left').addEventListener('click', () => handleMove(-1, 0));
  document.getElementById('btn-right').addEventListener('click', () => handleMove(1, 0));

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
