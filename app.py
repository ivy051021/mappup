import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Map-Pup's Quest // 8-BIT",
    page_icon="🐶",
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
            max-width: 600px !important;
        }
        iframe {
            border: none !important;
            width: 100% !important;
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

  *, *::before, *::after {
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

  #wrapper {
    width: 480px;
    max-width: 96vw;
    display: flex;
    flex-direction: column;
    align-items: center;
  }

  #hud {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 4px;
    font-size: 11px;
    letter-spacing: 1px;
    border-bottom: 3px solid #ffffff;
    margin-bottom: 12px;
  }

  #game-container {
    position: relative;
    width: 480px;
    height: 480px;
    border: 4px solid #ffffff;
    background-color: #000000;
    overflow: hidden;
  }

  canvas {
    display: block;
    width: 100%;
    height: 100%;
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
    box-shadow: inset 0 0 130px 55px #000000;
    pointer-events: none;
    z-index: 6;
    opacity: 0;
    transition: opacity 0.5s ease;
  }

  #overlay {
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.95);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    z-index: 20;
    padding: 16px;
  }

  .pup-logo {
    margin-bottom: 14px;
  }

  h1 {
    font-size: 20px;
    margin: 0 0 16px 0;
    line-height: 1.5;
    letter-spacing: 1px;
  }

  p {
    font-size: 10px;
    line-height: 1.85;
    color: #cccccc;
    margin: 0 0 22px 0;
  }

  #start-btn {
    background: #000000;
    color: #ffffff;
    border: 3px solid #ffffff;
    padding: 13px 20px;
    font-family: 'Press Start 2P', 'Courier New', monospace;
    font-size: 11px;
    cursor: pointer;
    z-index: 30;
  }

  #start-btn:hover, #start-btn:active {
    background: #ffffff;
    color: #000000;
  }

  #status-bar {
    width: 100%;
    margin-top: 10px;
    font-size: 10px;
    color: #aaaaaa;
    display: flex;
    justify-content: space-between;
  }

  .dpad {
    margin-top: 10px;
    display: grid;
    grid-template-columns: repeat(3, 44px);
    grid-template-rows: repeat(2, 44px);
    gap: 6px;
  }
  .dpad button {
    background: #000000;
    color: #ffffff;
    border: 2px solid #ffffff;
    font-size: 13px;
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

  /* 아무 연출 없이 뚝 끊기는 완전 암전 레이어 */
  #blackout-screen {
    display: none;
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: #000000;
    z-index: 9999;
  }
</style>
</head>
<body tabindex="0">

  <div id="wrapper">
    <div id="hud">
      <span id="stage-display">STAGE 1/4</span>
      <span id="phase-display">READY</span>
      <span id="timer-display">TIME: --</span>
    </div>

    <div id="game-container">
      <canvas id="gameCanvas" width="472" height="472"></canvas>
      <div class="scanlines"></div>
      <div class="horror-vignette" id="vignette"></div>

      <div id="overlay">
        <!-- 8-Bit 강아지 픽셀 아이콘 -->
        <svg class="pup-logo" width="64" height="56" viewBox="0 0 16 14" shape-rendering="crispEdges">
          <rect x="2" y="1" width="3" height="4" fill="#ffffff"/>
          <rect x="11" y="1" width="3" height="4" fill="#ffffff"/>
          <rect x="4" y="2" width="8" height="9" fill="#ffffff"/>
          <rect x="3" y="4" width="10" height="6" fill="#ffffff"/>
          <rect x="5" y="5" width="2" height="2" fill="#000000"/>
          <rect x="9" y="5" width="2" height="2" fill="#000000"/>
          <rect x="7" y="7" width="2" height="1" fill="#000000"/>
          <rect x="6" y="9" width="1" height="1" fill="#000000"/>
          <rect x="9" y="9" width="1" height="1" fill="#000000"/>
          <rect x="7" y="10" width="2" height="1" fill="#000000"/>
        </svg>

        <h1 id="overlay-title">MAP-PUP'S<br>QUEST</h1>
        <p id="overlay-desc">
          울려 퍼지는 8-BIT 신호와<br>
          하얀 발자국 경로를 기억하세요.<br><br>
          STAGE 1~3은 길 찾기 연습입니다.<br>
          STAGE 4는 매우 어둡고 가혹합니다.<br><br>
          [조작: 방향키 / WASD / 하단 버튼]
        </p>
        <button type="button" id="start-btn">START QUEST</button>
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
  </div>

  <div id="blackout-screen"></div>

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
  const blackoutScreen = document.getElementById('blackout-screen');
  const gameContainer = document.getElementById('game-container');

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

  // Stage 1~3은 쉽게, Stage 4는 극악 난이도 (15x15 격자, 42칸 경로, 75ms 점멸, 15초 제한)
  const STAGE_CONFIG = {
    1: { grid: 5,  minSteps: 6,  revealMs: 360, timeLimit: 45, hidePlayer: false, extreme: false },
    2: { grid: 6,  minSteps: 9,  revealMs: 300, timeLimit: 45, hidePlayer: false, extreme: false },
    3: { grid: 7,  minSteps: 12, revealMs: 250, timeLimit: 40, hidePlayer: false, extreme: false },
    4: { grid: 15, minSteps: 42, revealMs: 75,  timeLimit: 15, hidePlayer: true,  extreme: true  }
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
  let droneInterval = null;
  let bumpFlashTimer = 0;

  function generateRandomPath(gridSize, targetLength) {
    for (let attempt = 0; attempt < 600; attempt++) {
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
    clearInterval(droneInterval);

    const cfg = STAGE_CONFIG[stage];
    stageDisplay.innerText = 'STAGE ' + stage + '/4';
    stageDisplay.style.color = cfg.extreme ? '#666666' : '#ffffff';

    if (cfg.extreme) {
      vignette.style.opacity = '1';
      gameContainer.style.borderColor = '#333333';
      // 낮고 불길한 8-bit 저음 배경음
      droneInterval = setInterval(() => {
        if (gameState === 'PLAY' || gameState === 'REVEAL') {
          playTone(38, 0.5, 'sawtooth', 0.06);
        }
      }, 700);
    } else {
      vignette.style.opacity = '0';
      gameContainer.style.borderColor = '#ffffff';
    }

    path = generateRandomPath(cfg.grid, cfg.minSteps);
    playerPos = { x: path[0].x, y: path[0].y };
    playerStepIndex = 0;
    revealedCount = 0;
    gameState = 'REVEAL';
    phaseDisplay.innerText = cfg.extreme ? '...' : 'MEMORIZE!';
    hintText.innerText = cfg.extreme ? 'STEP: ?? / ??' : 'STEP: 0 / ' + (path.length - 1);
    timerDisplay.innerText = 'TIME: ' + cfg.timeLimit + 's';

    // Stage 4에서만 시선을 교란하는 가짜 선분 8개 생성
    fakePaths = [];
    if (cfg.extreme) {
      for (let i = 0; i < 8; i++) {
        let branchFrom = path[Math.floor(Math.random() * (path.length - 2)) + 1];
        let fx = Math.min(cfg.grid - 1, Math.max(0, branchFrom.x + (Math.random() > 0.5 ? 2 : -2)));
        let fy = Math.min(cfg.grid - 1, Math.max(0, branchFrom.y + (Math.random() > 0.5 ? 2 : -2)));
        fakePaths.push([branchFrom, { x: fx, y: fy }]);
      }
    }

    revealInterval = setInterval(() => {
      revealedCount++;
      if (!cfg.extreme) {
        const stepFreq = 440 + (revealedCount * 28);
        playTone(stepFreq, 0.12, 'square', 0.14);
      } else {
        // Stage 4는 낮고 미세한 틱 소리만 남
        playTone(130, 0.05, 'triangle', 0.08);
      }

      if (revealedCount >= path.length) {
        clearInterval(revealInterval);
        setTimeout(() => {
          startPlayPhase(stage);
        }, cfg.extreme ? 150 : 750);
      }
    }, cfg.revealMs);
  }

  function startPlayPhase(stage) {
    const cfg = STAGE_CONFIG[stage];
    gameState = 'PLAY';
    phaseDisplay.innerText = cfg.extreme ? 'FIND THE WAY' : 'GO!';
    timeLeft = cfg.timeLimit;

    if (!cfg.extreme) {
      playTone(260, 0.22, 'triangle', 0.14);
    }

    timerInterval = setInterval(() => {
      timeLeft--;
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';

      if (timeLeft <= 0) {
        clearInterval(timerInterval);
        if (stage === 4) {
          // 아무 경고나 점프스케어 없이 즉시 건조하게 뚝 꺼짐
          cutOffGame();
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

      if (!cfg.extreme) {
        hintText.innerText = 'STEP: ' + playerStepIndex + ' / ' + (path.length - 1);
        playTone(520 + playerStepIndex * 22, 0.08, 'square', 0.1);
      }
      // Stage 4에서는 발소리도, 스텝 카운터 갱신도 일절 없음 (완전한 무음 암흑)

      if (playerStepIndex === path.length - 1) {
        clearInterval(timerInterval);
        clearInterval(droneInterval);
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
          overlayTitle.innerHTML = 'QUEST<br>COMPLETE';
          overlayDesc.innerHTML = '어둠 속 42칸의 길을 모두 찾아냈습니다.';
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
      // Stage 4: 아무 알림도 없이 조용히 시작점으로 되돌려보냄
      playerPos = { x: path[0].x, y: path[0].y };
      playerStepIndex = 0;
    } else {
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

  // 아무 연출 없이 모든 것을 뚝 끊어버리는 종료 함수
  function cutOffGame() {
    gameState = 'OFF';
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    clearInterval(droneInterval);
    if (audioCtx) {
      try { audioCtx.close(); } catch (e) {}
    }
    blackoutScreen.style.display = 'block';
    try { window.close(); } catch (e) {}
  }

  function playClearFanfare() {
    const notes = [523.25, 659.25, 783.99, 1046.50];
    notes.forEach((freq, idx) => {
      setTimeout(() => playTone(freq, 0.14, 'square', 0.14), idx * 90);
    });
  }

  // 8-Bit 강아지 픽셀 캐릭터 그리기
  function drawPupCharacter(cx, cy, cellSize) {
    const p = Math.max(2, Math.floor(cellSize / 12));
    const ox = Math.floor(cx - p * 4);
    const oy = Math.floor(cy - p * 3.5);

    ctx.fillStyle = bumpFlashTimer > 0 ? '#666666' : '#ffffff';
    if (bumpFlashTimer > 0) bumpFlashTimer--;

    // 귀
    ctx.fillRect(ox, oy, p * 2, p * 3);
    ctx.fillRect(ox + p * 6, oy, p * 2, p * 3);
    // 얼굴
    ctx.fillRect(ox + p * 1, oy + p * 1, p * 6, p * 5);
    // 눈 & 코 (검정 픽셀)
    ctx.fillStyle = '#000000';
    ctx.fillRect(ox + p * 2, oy + p * 2, p, p);
    ctx.fillRect(ox + p * 5, oy + p * 2, p, p);
    ctx.fillRect(ox + p * 3, oy + p * 4, p * 2, p);
  }

  function render() {
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    if (gameState === 'MENU' || gameState === 'OFF') {
      requestAnimationFrame(render);
      return;
    }

    const cfg = STAGE_CONFIG[currentStage];
    const cellSize = canvas.width / cfg.grid;

    if (!cfg.extreme) {
      ctx.fillStyle = '#333333';
      for (let x = 0; x < cfg.grid; x++) {
        for (let y = 0; y < cfg.grid; y++) {
          ctx.fillRect(x * cellSize + cellSize / 2 - 2, y * cellSize + cellSize / 2 - 2, 4, 4);
        }
      }
    }

    if (gameState === 'REVEAL' && revealedCount > 0) {
      ctx.strokeStyle = cfg.extreme ? '#777777' : '#ffffff';
      ctx.lineWidth = cfg.extreme ? 2 : 5;
      ctx.lineCap = 'square';
      ctx.beginPath();

      for (let i = 0; i < revealedCount; i++) {
        const px = path[i].x * cellSize + cellSize / 2;
        const py = path[i].y * cellSize + cellSize / 2;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();

      // Stage 4 페이크 갈림길 노이즈
      if (cfg.extreme && fakePaths.length > 0 && revealedCount > 5) {
        ctx.strokeStyle = '#333333';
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

      if (revealedCount === path.length && !cfg.extreme) {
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
      drawPupCharacter(pCx, pCy, cellSize);
    } else if (gameState === 'PLAY') {
      if (!cfg.hidePlayer) {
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
        drawPupCharacter(pCx, pCy, cellSize);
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
      drawPupCharacter(pCx, pCy, cellSize);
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
        if (gameState !== 'MENU' && gameState !== 'OFF') {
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

components.html(game_html, height=680, scrolling=False)
