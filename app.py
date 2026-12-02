import streamlit as st
import streamlit.components.v1 as components
import base64
import os

st.set_page_config(
    page_title="Map-Pup's Quest!",
    page_icon="🐾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

def get_base64_image(file_paths):
    for path in file_paths:
        if os.path.exists(path):
            with open(path, "rb") as f:
                return base64.b64encode(f.read()).decode()
    return ""

logo_b64 = get_base64_image([
    "Gemini_Generated_Image_b4j4jnb4j4jnb4j4-Photoroom.jpg",
    "Gemini_Generated_Image_b4j4jnb4j4jnb4j4-Photoroom.png",
    "logo.png"
])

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
            max-width: 680px !important;
        }
        iframe {
            border: none !important;
            width: 100% !important;
        }
    </style>
""", unsafe_allow_html=True)

game_html = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Fredoka+One&family=Press+Start+2P&display=swap');

  *, *::before, *::after {{
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
  }}

  html, body {{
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
  }}

  #wrapper {{
    width: 560px;
    max-width: 96vw;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}

  #hud {{
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 4px;
    font-size: 11px;
    letter-spacing: 1px;
    border-bottom: 3px solid #ffffff;
    margin-bottom: 12px;
  }}

  #game-container {{
    position: relative;
    width: 560px;
    height: 460px;
    border: 4px solid #ffffff;
    background-color: #000000;
    overflow: hidden;
  }}

  canvas {{
    display: block;
    width: 100%;
    height: 100%;
    image-rendering: pixelated;
  }}

  .scanlines {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: linear-gradient(
      rgba(18, 16, 16, 0) 50%, 
      rgba(0, 0, 0, 0.35) 50%
    );
    background-size: 100% 4px;
    pointer-events: none;
    z-index: 5;
  }}

  .horror-vignette {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    box-shadow: inset 0 0 135px 55px #000000;
    pointer-events: none;
    z-index: 6;
    opacity: 0;
    transition: opacity 0.6s ease;
  }}

  /* =========================================================
     1. 발랄한 플래시 게임풍 타이틀 화면 (잘림 방지 레이아웃)
     ========================================================= */
  #title-screen {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: linear-gradient(180deg, #fff5b8 0%, #ffd6e0 48%, #ff8fab 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    padding: 20px 28px 24px 28px;
    z-index: 30;
    overflow: hidden;
  }}

  .sparkle {{
    position: absolute;
    width: 18px;
    height: 18px;
    background: radial-gradient(circle, #ffffff 10%, rgba(255,255,255,0) 70%);
    pointer-events: none;
    animation: twinkle 1.8s infinite ease-in-out;
  }}
  .sparkle::before, .sparkle::after {{
    content: '';
    position: absolute;
    background: #ffffff;
    border-radius: 50%;
  }}
  .sparkle::before {{ top: 8px; left: 0; width: 18px; height: 2px; }}
  .sparkle::after {{ top: 0; left: 8px; width: 2px; height: 18px; }}

  @keyframes twinkle {{
    0%, 100% {{ transform: scale(0.4) rotate(0deg); opacity: 0.3; }}
    50% {{ transform: scale(1.25) rotate(45deg); opacity: 1; }}
  }}

  @keyframes floatLogo {{
    0%, 100% {{ transform: translateY(0px) rotate(-1.5deg); }}
    50% {{ transform: translateY(-5px) rotate(1.5deg); }}
  }}

  .logo-area {{
    align-self: flex-start;
    margin-top: 2px;
    animation: floatLogo 2.6s infinite ease-in-out;
    filter: drop-shadow(0 6px 10px rgba(180, 60, 100, 0.25));
  }}

  .logo-img {{
    width: 265px;
    max-height: 220px;
    object-fit: contain;
    mix-blend-mode: screen;
    border-radius: 16px;
  }}

  .flash-vector-logo {{
    font-family: 'Fredoka One', cursive, sans-serif;
    text-align: left;
    line-height: 0.95;
  }}
  .flash-vector-logo .top-line {{
    font-size: 44px;
    background: linear-gradient(180deg, #fff380 0%, #ff7eb3 65%, #ff4d88 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}
  .flash-vector-logo .sub-line {{
    font-size: 40px;
    margin-left: 68px;
    background: linear-gradient(180deg, #80f5ff 0%, #3b82f6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}

  .menu-buttons {{
    align-self: flex-end;
    display: flex;
    flex-direction: column;
    gap: 12px;
    margin-bottom: 4px;
  }}

  .flash-btn {{
    position: relative;
    width: 190px;
    height: 50px;
    border-radius: 26px;
    border: 3.5px solid #2b2d6e;
    font-family: 'Fredoka One', cursive, sans-serif;
    font-size: 21px;
    letter-spacing: 1px;
    cursor: pointer;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    box-shadow: 0 5px 0 #2b2d6e, inset 0 4px 6px rgba(255,255,255,0.85);
    transition: transform 0.12s, box-shadow 0.12s;
  }}

  .flash-btn:hover {{
    transform: scale(1.05);
  }}
  .flash-btn:active {{
    transform: translateY(3px);
    box-shadow: 0 2px 0 #2b2d6e;
  }}

  .flash-btn::after {{
    content: '';
    position: absolute;
    top: -50%;
    left: -60%;
    width: 40%;
    height: 200%;
    background: rgba(255, 255, 255, 0.55);
    transform: rotate(25deg);
    animation: sheen 3.2s infinite;
  }}

  @keyframes sheen {{
    0%, 70% {{ left: -60%; }}
    100% {{ left: 140%; }}
  }}

  .btn-start-style {{
    background: linear-gradient(180deg, #fff58c 0%, #ff9ebb 52%, #ff5c93 100%);
    color: #fff68f;
    text-shadow: -2px -2px 0 #2b2d6e, 2px -2px 0 #2b2d6e, -2px 2px 0 #2b2d6e, 2px 2px 0 #2b2d6e;
  }}

  .btn-quit-style {{
    background: linear-gradient(180deg, #99f6ff 0%, #38bdf8 55%, #2563eb 100%);
    color: #ff85b3;
    text-shadow: -2px -2px 0 #2b2d6e, 2px -2px 0 #2b2d6e, -2px 2px 0 #2b2d6e, 2px 2px 0 #2b2d6e;
  }}

  /* =========================================================
     2. 찾을 수 있는 종이 균열 이스터에그 (신경 안 쓰면 실금, 찾으면 보임)
     ========================================================= */
  #reality-tear-zone {{
    position: absolute;
    width: 84px;
    height: 54px;
    cursor: pointer;
    z-index: 18;
    display: flex;
    align-items: center;
    justify-content: center;
  }}

  #reality-tear {{
    width: 66px;
    height: 36px;
    transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1);
    /* 평소 상태: 어두운 화면 속 종이가 살짝 찢어져 미세하게 빛이 새는 듯한 희미한 회색 실금 */
    clip-path: polygon(
      2% 48%, 22% 38%, 40% 45%, 58% 34%, 78% 42%, 98% 32%,
      94% 52%, 75% 58%, 55% 50%, 36% 60%, 18% 52%
    );
    background: linear-gradient(90deg, #2a2a2a 0%, #555555 50%, #2a2a2a 100%);
    box-shadow: 0 0 4px rgba(255, 255, 255, 0.25);
    opacity: 0.45;
  }}

  /* 마우스를 갖다 대면 종이 틈이 크게 찢어져 벌어지면서 현실 도시 풍경이 드러남 */
  #reality-tear-zone:hover #reality-tear {{
    width: 82px;
    height: 50px;
    opacity: 1;
    transform: rotate(-4deg);
    clip-path: polygon(
      0% 35%, 16% 18%, 34% 28%, 52% 10%, 72% 24%, 88% 8%, 100% 28%,
      94% 68%, 76% 84%, 56% 95%, 36% 80%, 18% 90%, 4% 70%
    );
    /* 찢어진 종이 단면의 하얀 테두리 느낌 + 내부 현실 도시 야경/노을 풍경 */
    background:
      /* 창문 불빛 점들 */
      radial-gradient(circle, #fef08a 1px, transparent 1.5px) 22% 72% / 8px 8px repeat,
      radial-gradient(circle, #ffffff 1px, transparent 1.5px) 68% 65% / 7px 9px repeat,
      /* 도시 빌딩 스카이라인 */
      linear-gradient(0deg, #0f172a 0%, #1e293b 100%) 10% 100% / 16% 52% no-repeat,
      linear-gradient(0deg, #1e293b 0%, #334155 100%) 28% 100% / 20% 72% no-repeat,
      linear-gradient(0deg, #0f172a 0%, #1e293b 100%) 50% 100% / 16% 58% no-repeat,
      linear-gradient(0deg, #1e293b 0%, #334155 100%) 68% 100% / 22% 76% no-repeat,
      linear-gradient(0deg, #0f172a 0%, #1e293b 100%) 90% 100% / 14% 48% no-repeat,
      /* 현실 하늘 (푸른 하늘 + 따뜻한 노을) */
      linear-gradient(180deg, #2563eb 0%, #60a5fa 48%, #fcd34d 82%, #fb7185 100%);
    filter: drop-shadow(0 0 6px #ffffff);
  }}

  /* =========================================================
     3. 스테이지 클리어 배너 & 화이트아웃 엔딩
     ========================================================= */
  #clear-banner {{
    display: none;
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.9);
    z-index: 25;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 20px;
  }}

  #clear-banner h2 {{
    font-size: 16px;
    color: #ffffff;
    margin-bottom: 14px;
    line-height: 1.6;
  }}

  #clear-banner p {{
    font-size: 11px;
    color: #cccccc;
    letter-spacing: 1px;
  }}

  #whiteout-ending {{
    display: none;
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: #ffffff;
    color: #111111;
    z-index: 9998;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    opacity: 0;
    transition: opacity 1.1s ease-in-out;
  }}

  #crash-screen {{
    display: none;
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: #000000;
    color: #888888;
    z-index: 9999;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: left;
    padding: 32px;
  }}

  #crash-text {{
    font-family: 'Courier New', monospace;
    font-size: 13px;
    line-height: 1.9;
    color: #999999;
    max-width: 460px;
  }}

  #status-bar {{
    width: 100%;
    margin-top: 10px;
    font-size: 10px;
    color: #aaaaaa;
    display: flex;
    justify-content: space-between;
  }}

  .dpad {{
    margin-top: 10px;
    display: grid;
    grid-template-columns: repeat(3, 44px);
    grid-template-rows: repeat(2, 44px);
    gap: 6px;
  }}
  .dpad button {{
    background: #000000;
    color: #ffffff;
    border: 2px solid #ffffff;
    font-size: 13px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .dpad button:active {{
    background: #ffffff;
    color: #000000;
  }}
  .dpad .up {{ grid-column: 2; grid-row: 1; }}
  .dpad .left {{ grid-column: 1; grid-row: 2; }}
  .dpad .down {{ grid-column: 2; grid-row: 2; }}
  .dpad .right {{ grid-column: 3; grid-row: 2; }}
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
      <canvas id="gameCanvas" width="552" height="452"></canvas>
      <div class="scanlines"></div>
      <div class="horror-vignette" id="vignette"></div>

      <!-- 숨겨진 종이 균열 이스터에그 -->
      <div id="reality-tear-zone">
        <div id="reality-tear"></div>
      </div>

      <!-- 스테이지 통과 축하 배너 -->
      <div id="clear-banner">
        <h2 id="clear-title">STAGE CLEAR!<br>CONGRATULATIONS!</h2>
        <p id="clear-sub">&gt;&gt; NEXT STAGE</p>
      </div>

      <!-- 발랄한 플래시 게임풍 타이틀 화면 -->
      <div id="title-screen">
        <div class="sparkle" style="top: 14%; left: 58%; animation-delay: 0s;"></div>
        <div class="sparkle" style="top: 26%; left: 82%; animation-delay: 0.5s;"></div>
        <div class="sparkle" style="top: 62%; left: 18%; animation-delay: 0.9s;"></div>
        <div class="sparkle" style="top: 75%; left: 42%; animation-delay: 1.3s;"></div>
        <div class="sparkle" style="top: 44%; left: 48%; animation-delay: 0.3s;"></div>

        <div class="logo-area">
          <div class="flash-vector-logo">
            <div class="top-line">♪Map-Pup's</div>
            <div class="sub-line">♥Quest!</div>
          </div>
        </div>

        <div class="menu-buttons">
          <button type="button" class="flash-btn btn-start-style" id="start-btn">
            <span>★</span> START
          </button>
          <button type="button" class="flash-btn btn-quit-style" id="quit-btn">
            QUIT <span>♥</span>
          </button>
        </div>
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

  <!-- 엔딩 화이트아웃 화면 -->
  <div id="whiteout-ending">
    <h1 style="font-family:'Fredoka One', sans-serif; font-size:32px; color:#ff5c93; margin-bottom:14px;">
      ★ CONGRATULATIONS! ★
    </h1>
    <p style="font-family:'Press Start 2P', monospace; font-size:11px; color:#333333; line-height:2;">
      YOU FOUND THE EXIT BEYOND THE DARK.<br>
      RETURNING TO TITLE...
    </p>
  </div>

  <!-- Stage 4 시간 초과 시 건조한 오류 종료 화면 -->
  <div id="crash-screen">
    <div id="crash-text">
      ERR_0x00000000 : LOCATION_NOT_FOUND<br><br>
      no signal.<br>
      no map.<br>
      you have been wandering in the dark for too long.<br>
      nobody is coming to find you.<br><br>
      process terminated.
    </div>
  </div>

<script>
(function() {{
  const canvas = document.getElementById('gameCanvas');
  const ctx = canvas.getContext('2d');
  const titleScreen = document.getElementById('title-screen');
  const startBtn = document.getElementById('start-btn');
  const quitBtn = document.getElementById('quit-btn');
  const stageDisplay = document.getElementById('stage-display');
  const phaseDisplay = document.getElementById('phase-display');
  const timerDisplay = document.getElementById('timer-display');
  const hintText = document.getElementById('hint-text');
  const vignette = document.getElementById('vignette');
  const crashScreen = document.getElementById('crash-screen');
  const gameContainer = document.getElementById('game-container');
  const realityTearZone = document.getElementById('reality-tear-zone');
  const realityTear = document.getElementById('reality-tear');
  const clearBanner = document.getElementById('clear-banner');
  const clearTitle = document.getElementById('clear-title');
  const clearSub = document.getElementById('clear-sub');
  const whiteoutEnding = document.getElementById('whiteout-ending');

  const logoB64 = "{logo_b64}";
  if (logoB64) {{
    const logoArea = document.querySelector('.logo-area');
    logoArea.innerHTML = `<img src="data:image/jpeg;base64,${{logoB64}}" class="logo-img" alt="Map-Pup's Quest">`;
  }}

  let audioCtx = null;
  let horrorBgmNodes = [];

  function initAudio() {{
    try {{
      const AudioContextClass = window.AudioContext || window.webkitAudioContext;
      if (AudioContextClass) {{
        if (!audioCtx) audioCtx = new AudioContextClass();
        if (audioCtx.state === 'suspended') audioCtx.resume();
      }}
    }} catch (e) {{}}
  }}

  function playTone(freq, duration, type = 'square', vol = 0.12) {{
    try {{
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
    }} catch (e) {{}}
  }}

  function startDryHorrorBGM() {{
    stopDryHorrorBGM();
    try {{
      if (!audioCtx) return;
      const freqs = [46.25, 49.00, 65.41];
      freqs.forEach((f, idx) => {{
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = idx === 0 ? 'sawtooth' : 'sine';
        osc.frequency.setValueAtTime(f, audioCtx.currentTime);

        const lfo = audioCtx.createOscillator();
        const lfoGain = audioCtx.createGain();
        lfo.frequency.setValueAtTime(0.15 + idx * 0.07, audioCtx.currentTime);
        lfoGain.gain.setValueAtTime(1.2, audioCtx.currentTime);
        lfo.connect(lfoGain);
        lfoGain.connect(osc.frequency);
        lfo.start();

        gain.gain.setValueAtTime(idx === 0 ? 0.035 : 0.055, audioCtx.currentTime);
        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start();

        horrorBgmNodes.push({{ osc, lfo, gain }});
      }});
    }} catch (e) {{}}
  }}

  function stopDryHorrorBGM() {{
    horrorBgmNodes.forEach(node => {{
      try {{
        node.osc.stop();
        node.lfo.stop();
        node.osc.disconnect();
      }} catch (e) {{}}
    }});
    horrorBgmNodes = [];
  }}

  const STAGE_CONFIG = {{
    1: {{ grid: 5,  minSteps: 6,  revealMs: 360, timeLimit: 45, hidePlayer: false, extreme: false }},
    2: {{ grid: 6,  minSteps: 9,  revealMs: 300, timeLimit: 45, hidePlayer: false, extreme: false }},
    3: {{ grid: 7,  minSteps: 12, revealMs: 250, timeLimit: 40, hidePlayer: false, extreme: false }},
    4: {{ grid: 15, minSteps: 42, revealMs: 75,  timeLimit: 18, hidePlayer: true,  extreme: true  }}
  }};

  // 스테이지별 균열 위치 (구석 가장자리에 자연스럽게 배치)
  const TEAR_POSITIONS = {{
    1: {{ top: '12px', right: '14px', left: 'auto', bottom: 'auto' }},
    2: {{ bottom: '12px', left: '14px', top: 'auto', right: 'auto' }},
    3: {{ top: '14px', left: '14px', right: 'auto', bottom: 'auto' }},
    4: {{ bottom: '14px', right: '14px', top: 'auto', left: 'auto' }}
  }};

  let currentStage = 1;
  let gameState = 'MENU';
  let path = [];
  let fakePaths = [];
  let revealedCount = 0;
  let playerPos = {{ x: 0, y: 0 }};
  let playerStepIndex = 0;
  let timeLeft = 0;
  let timerInterval = null;
  let revealInterval = null;
  let bumpFlashTimer = 0;
  let wrongWayTimeout = null;

  function generateRandomPath(gridSize, targetLength) {{
    for (let attempt = 0; attempt < 600; attempt++) {{
      let startX = Math.floor(Math.random() * gridSize);
      let startY = Math.floor(Math.random() * gridSize);
      let visited = new Set([startX + ',' + startY]);
      let currentPath = [{{ x: startX, y: startY }}];

      while (currentPath.length < targetLength) {{
        let curr = currentPath[currentPath.length - 1];
        let dirs = [
          {{ dx: 0, dy: -1 }}, {{ dx: 0, dy: 1 }},
          {{ dx: -1, dy: 0 }}, {{ dx: 1, dy: 0 }}
        ].sort(() => Math.random() - 0.5);

        let moved = false;
        for (let d of dirs) {{
          let nx = curr.x + d.dx;
          let ny = curr.y + d.dy;
          if (nx >= 0 && nx < gridSize && ny >= 0 && ny < gridSize && !visited.has(nx + ',' + ny)) {{
            visited.add(nx + ',' + ny);
            currentPath.push({{ x: nx, y: ny }});
            moved = true;
            break;
          }}
        }}
        if (!moved) break;
      }}

      if (currentPath.length >= targetLength) {{
        return currentPath;
      }}
    }}
    return [{{x:0, y:0}}, {{x:1, y:0}}, {{x:1, y:1}}, {{x:2, y:1}}, {{x:2, y:2}}];
  }}

  function startGame() {{
    initAudio();
    playTone(523.25, 0.08, 'triangle', 0.15);
    setTimeout(() => playTone(659.25, 0.08, 'triangle', 0.15), 70);
    setTimeout(() => playTone(783.99, 0.14, 'triangle', 0.15), 140);

    window.focus();
    document.body.focus();
    currentStage = 1;
    titleScreen.style.display = 'none';
    clearBanner.style.display = 'none';
    setupStage(currentStage);
  }}

  function positionRealityTear(stage) {{
    const pos = TEAR_POSITIONS[stage] || TEAR_POSITIONS[1];
    realityTearZone.style.top = pos.top;
    realityTearZone.style.bottom = pos.bottom;
    realityTearZone.style.left = pos.left;
    realityTearZone.style.right = pos.right;
    // Stage 4에서는 비네팅 어둠 속에 더 은은하게 숨겨짐 (찾으려면 보임)
    realityTear.style.opacity = stage === 4 ? '0.32' : '0.48';
  }}

  function setupStage(stage) {{
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    clearTimeout(wrongWayTimeout);
    clearBanner.style.display = 'none';

    const cfg = STAGE_CONFIG[stage];
    stageDisplay.innerText = 'STAGE ' + stage + '/4';
    stageDisplay.style.color = cfg.extreme ? '#666666' : '#ffffff';

    positionRealityTear(stage);
    realityTearZone.style.display = 'flex';

    if (cfg.extreme) {{
      vignette.style.opacity = '1';
      gameContainer.style.borderColor = '#333333';
      startDryHorrorBGM();
    }} else {{
      vignette.style.opacity = '0';
      gameContainer.style.borderColor = '#ffffff';
      stopDryHorrorBGM();
    }}

    path = generateRandomPath(cfg.grid, cfg.minSteps);
    playerPos = {{ x: path[0].x, y: path[0].y }};
    playerStepIndex = 0;
    revealedCount = 0;
    gameState = 'REVEAL';
    phaseDisplay.innerText = cfg.extreme ? '...' : 'MEMORIZE!';
    phaseDisplay.style.color = cfg.extreme ? '#777777' : '#ffffff';
    hintText.innerText = cfg.extreme ? 'STEP: ?? / ??' : 'STEP: 0 / ' + (path.length - 1);
    timerDisplay.innerText = 'TIME: ' + cfg.timeLimit + 's';

    fakePaths = [];
    if (cfg.extreme) {{
      for (let i = 0; i < 8; i++) {{
        let branchFrom = path[Math.floor(Math.random() * (path.length - 2)) + 1];
        let fx = Math.min(cfg.grid - 1, Math.max(0, branchFrom.x + (Math.random() > 0.5 ? 2 : -2)));
        let fy = Math.min(cfg.grid - 1, Math.max(0, branchFrom.y + (Math.random() > 0.5 ? 2 : -2)));
        fakePaths.push([branchFrom, {{ x: fx, y: fy }}]);
      }}
    }}

    revealInterval = setInterval(() => {{
      revealedCount++;
      if (!cfg.extreme) {{
        const stepFreq = 440 + (revealedCount * 28);
        playTone(stepFreq, 0.12, 'square', 0.14);
      }} else {{
        playTone(115, 0.04, 'triangle', 0.06);
      }}

      if (revealedCount >= path.length) {{
        clearInterval(revealInterval);
        setTimeout(() => {{
          startPlayPhase(stage);
        }}, cfg.extreme ? 150 : 750);
      }}
    }}, cfg.revealMs);
  }}

  function startPlayPhase(stage) {{
    const cfg = STAGE_CONFIG[stage];
    gameState = 'PLAY';
    phaseDisplay.innerText = cfg.extreme ? 'where is the way?' : 'GO!';
    phaseDisplay.style.color = cfg.extreme ? '#777777' : '#ffffff';
    timeLeft = cfg.timeLimit;

    if (!cfg.extreme) {{
      playTone(260, 0.22, 'triangle', 0.14);
    }}

    timerInterval = setInterval(() => {{
      timeLeft--;
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';

      if (timeLeft <= 0) {{
        clearInterval(timerInterval);
        if (stage === 4) {{
          cutOffGame();
        }} else {{
          handleFail('TIME OVER!');
        }}
      }}
    }}, 1000);
  }}

  function completeCurrentStage(viaEasterEgg = false) {{
    if (gameState === 'TRANSITION' || gameState === 'OFF' || gameState === 'MENU') return;

    clearInterval(timerInterval);
    clearInterval(revealInterval);
    stopDryHorrorBGM();
    realityTearZone.style.display = 'none';

    if (viaEasterEgg) {{
      playTone(880, 0.1, 'sine', 0.16);
      setTimeout(() => playTone(1174.66, 0.18, 'sine', 0.16), 80);
    }} else {{
      playClearFanfare();
    }}

    gameState = 'TRANSITION';

    if (currentStage < 4) {{
      clearTitle.innerHTML = `STAGE ${{currentStage}} CLEAR!<br>CONGRATULATIONS!`;
      clearSub.innerHTML = `&gt;&gt; NEXT STAGE`;
      clearBanner.style.display = 'flex';

      setTimeout(() => {{
        clearBanner.style.display = 'none';
        currentStage++;
        setupStage(currentStage);
      }}, 1500);
    }} else {{
      clearTitle.innerHTML = `ALL STAGES CLEAR!<br>CONGRATULATIONS!`;
      clearSub.innerHTML = `&gt;&gt; ENDING`;
      clearBanner.style.display = 'flex';

      setTimeout(() => {{
        triggerWhiteoutEnding();
      }}, 1200);
    }}
  }}

  function triggerWhiteoutEnding() {{
    whiteoutEnding.style.display = 'flex';
    void whiteoutEnding.offsetWidth;
    whiteoutEnding.style.opacity = '1';

    setTimeout(() => {{
      clearBanner.style.display = 'none';
      vignette.style.opacity = '0';
      gameContainer.style.borderColor = '#ffffff';
      stageDisplay.innerText = 'STAGE 1/4';
      stageDisplay.style.color = '#ffffff';
      phaseDisplay.innerText = 'READY';
      phaseDisplay.style.color = '#ffffff';
      timerDisplay.innerText = 'TIME: --';
      hintText.innerText = 'STEP: 0 / 0';
      currentStage = 1;
      gameState = 'MENU';
      titleScreen.style.display = 'flex';

      whiteoutEnding.style.opacity = '0';
      setTimeout(() => {{
        whiteoutEnding.style.display = 'none';
      }}, 1100);
    }}, 2200);
  }}

  function handleMove(dx, dy) {{
    if (gameState !== 'PLAY') return;

    const cfg = STAGE_CONFIG[currentStage];
    const nextX = playerPos.x + dx;
    const nextY = playerPos.y + dy;

    if (nextX < 0 || nextX >= cfg.grid || nextY < 0 || nextY >= cfg.grid) {{
      triggerPenalty();
      return;
    }}

    const expectedNode = path[playerStepIndex + 1];

    if (expectedNode && nextX === expectedNode.x && nextY === expectedNode.y) {{
      playerPos = {{ x: nextX, y: nextY }};
      playerStepIndex++;

      if (!cfg.extreme) {{
        hintText.innerText = 'STEP: ' + playerStepIndex + ' / ' + (path.length - 1);
        playTone(520 + playerStepIndex * 22, 0.08, 'square', 0.1);
      }} else {{
        phaseDisplay.innerText = 'where is the way?';
        phaseDisplay.style.color = '#777777';
      }}

      if (playerStepIndex === path.length - 1) {{
        completeCurrentStage(false);
      }}
    }} else {{
      triggerPenalty();
    }}
  }}

  function triggerPenalty() {{
    if (currentStage === 4) {{
      playerPos = {{ x: path[0].x, y: path[0].y }};
      playerStepIndex = 0;
      phaseDisplay.innerText = 'wrong way.';
      phaseDisplay.style.color = '#aaaaaa';

      clearTimeout(wrongWayTimeout);
      wrongWayTimeout = setTimeout(() => {{
        if (gameState === 'PLAY' && currentStage === 4) {{
          phaseDisplay.innerText = 'where is the way?';
          phaseDisplay.style.color = '#777777';
        }}
      }}, 900);
    }} else {{
      playTone(180, 0.12, 'triangle', 0.15);
      bumpFlashTimer = 8;
      phaseDisplay.innerText = 'TRY AGAIN!';
      setTimeout(() => {{
        if (gameState === 'PLAY') phaseDisplay.innerText = 'GO!';
      }}, 450);
    }}
  }}

  function handleFail(reason) {{
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    gameState = 'TRANSITION';
    phaseDisplay.innerText = reason;
    setTimeout(() => {{
      setupStage(currentStage);
    }}, 1100);
  }}

  function cutOffGame() {{
    gameState = 'OFF';
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    stopDryHorrorBGM();
    realityTearZone.style.display = 'none';

    playTone(55, 0.15, 'sawtooth', 0.12);
    setTimeout(() => {{
      if (audioCtx) {{
        try {{ audioCtx.close(); }} catch (e) {{}}
      }}
    }}, 180);

    crashScreen.style.display = 'flex';

    setTimeout(() => {{
      document.getElementById('crash-text').style.display = 'none';
      try {{ window.close(); }} catch (e) {{}}
    }}, 3500);
  }}

  function playClearFanfare() {{
    const notes = [523.25, 659.25, 783.99, 1046.50];
    notes.forEach((freq, idx) => {{
      setTimeout(() => playTone(freq, 0.14, 'square', 0.14), idx * 90);
    }});
  }}

  function drawMapPin(cx, cy, cellSize) {{
    ctx.fillStyle = bumpFlashTimer > 0 ? '#666666' : '#ffffff';
    if (bumpFlashTimer > 0) bumpFlashTimer--;

    const s = Math.max(3, Math.floor(cellSize / 8));
    ctx.fillRect(cx - s, cy - s * 2, s * 2, s);
    ctx.fillRect(cx - s * 2, cy - s, s * 4, s * 2);
    ctx.fillRect(cx - s, cy + s, s * 2, s);
    ctx.fillRect(cx - Math.floor(s / 2), cy + s * 2, s, s);

    ctx.fillStyle = '#000000';
    ctx.fillRect(cx - Math.floor(s / 2), cy - Math.floor(s / 2), s, s);
  }}

  function render() {{
    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    if (gameState === 'MENU' || gameState === 'OFF') {{
      requestAnimationFrame(render);
      return;
    }}

    const cfg = STAGE_CONFIG[currentStage];
    const cellW = canvas.width / cfg.grid;
    const cellH = canvas.height / cfg.grid;
    const cellSize = Math.min(cellW, cellH);

    if (!cfg.extreme) {{
      ctx.fillStyle = '#333333';
      for (let x = 0; x < cfg.grid; x++) {{
        for (let y = 0; y < cfg.grid; y++) {{
          ctx.fillRect(x * cellW + cellW / 2 - 2, y * cellH + cellH / 2 - 2, 4, 4);
        }}
      }}
    }}

    if (gameState === 'REVEAL' && revealedCount > 0) {{
      ctx.strokeStyle = cfg.extreme ? '#777777' : '#ffffff';
      ctx.lineWidth = cfg.extreme ? 2 : 5;
      ctx.lineCap = 'square';
      ctx.beginPath();

      for (let i = 0; i < revealedCount; i++) {{
        const px = path[i].x * cellW + cellW / 2;
        const py = path[i].y * cellH + cellH / 2;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }}
      ctx.stroke();

      if (cfg.extreme && fakePaths.length > 0 && revealedCount > 5) {{
        ctx.strokeStyle = '#333333';
        ctx.lineWidth = 2;
        fakePaths.forEach(fp => {{
          ctx.beginPath();
          ctx.moveTo(fp[0].x * cellW + cellW / 2, fp[0].y * cellH + cellH / 2);
          ctx.lineTo(fp[1].x * cellW + cellW / 2, fp[1].y * cellH + cellH / 2);
          ctx.stroke();
        }});
      }}

      const tip = path[revealedCount - 1];
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(
        tip.x * cellW + cellW / 2 - 5,
        tip.y * cellH + cellH / 2 - 5,
        10, 10
      );

      if (revealedCount === path.length && !cfg.extreme) {{
        const end = path[path.length - 1];
        const ex = end.x * cellW + cellW / 2;
        const ey = end.y * cellH + cellH / 2;
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(ex - 8, ey - 8); ctx.lineTo(ex + 8, ey + 8);
        ctx.moveTo(ex + 8, ey - 8); ctx.lineTo(ex - 8, ey + 8);
        ctx.stroke();
      }}
    }}

    const pCx = playerPos.x * cellW + cellW / 2;
    const pCy = playerPos.y * cellH + cellH / 2;

    if (gameState === 'REVEAL') {{
      drawMapPin(pCx, pCy, cellSize);
    }} else if (gameState === 'PLAY') {{
      if (!cfg.hidePlayer) {{
        if (playerStepIndex > 0) {{
          ctx.strokeStyle = '#444444';
          ctx.lineWidth = 3;
          ctx.beginPath();
          for (let i = 0; i <= playerStepIndex; i++) {{
            const tx = path[i].x * cellW + cellW / 2;
            const ty = path[i].y * cellH + cellH / 2;
            if (i === 0) ctx.moveTo(tx, ty);
            else ctx.lineTo(tx, ty);
          }}
          ctx.stroke();
        }}
        drawMapPin(pCx, pCy, cellSize);
      }}
    }} else if (gameState === 'TRANSITION') {{
      ctx.strokeStyle = '#666666';
      ctx.lineWidth = 4;
      ctx.beginPath();
      path.forEach((pt, idx) => {{
        const x = pt.x * cellW + cellW / 2;
        const y = pt.y * cellH + cellH / 2;
        if (idx === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }});
      ctx.stroke();
      drawMapPin(pCx, pCy, cellSize);
    }}

    requestAnimationFrame(render);
  }}

  startBtn.addEventListener('click', startGame);
  quitBtn.addEventListener('click', () => {{
    playTone(300, 0.1, 'triangle', 0.12);
    cutOffGame();
  }});

  realityTearZone.addEventListener('click', (e) => {{
    e.stopPropagation();
    if (gameState === 'REVEAL' || gameState === 'PLAY') {{
      completeCurrentStage(true);
    }}
  }});

  document.getElementById('btn-up').addEventListener('click', () => handleMove(0, -1));
  document.getElementById('btn-down').addEventListener('click', () => handleMove(0, 1));
  document.getElementById('btn-left').addEventListener('click', () => handleMove(-1, 0));
  document.getElementById('btn-right').addEventListener('click', () => handleMove(1, 0));

  document.body.addEventListener('click', () => {{
    window.focus();
  }});

  window.addEventListener('keydown', (e) => {{
    if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', ' '].includes(e.key)) {{
      e.preventDefault();
    }}
    if (gameState === 'MENU' && (e.key === 'Enter' || e.key === ' ')) {{
      startGame();
      return;
    }}
    switch (e.key) {{
      case 'ArrowUp': case 'w': case 'W': handleMove(0, -1); break;
      case 'ArrowDown': case 's': case 'S': handleMove(0, 1); break;
      case 'ArrowLeft': case 'a': case 'A': handleMove(-1, 0); break;
      case 'ArrowRight': case 'd': case 'D': handleMove(1, 0); break;
      case 'Escape':
        if (gameState !== 'MENU' && gameState !== 'OFF') {{
          setupStage(currentStage);
        }}
        break;
    }}
  }});

  requestAnimationFrame(render);
}})();
</script>
</body>
</html>
"""

components.html(game_html, height=660, scrolling=False)
