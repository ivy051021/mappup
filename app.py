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

title_bg_b64 = get_base64_image([
    "타이틀배경.png",
    "타이틀배경.jpg",
    "title_bg.png"
])

logo_b64 = get_base64_image([
    "Gemini_Generated_Image_b4j4jnb4j4jnb4j4-Photoroom.jpg",
    "Gemini_Generated_Image_b4j4jnb4j4jnb4j4-Photoroom.png",
    "logo.png"
])

tear_b64 = get_base64_image([
    "찢ㅇ겨진거.jpg",
    "찢겨진거.jpg",
    "tear.jpg",
    "tear.png"
])

st.markdown("""
    <style>
        .stApp {
            background-color: #FFFFFF;
            color: #111111;
            transition: background-color 0.6s ease, color 0.6s ease;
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
<!-- 실제 지도 앱(한국 위성지도 + 도로/지명 라벨) 렌더링을 위한 Leaflet 라이브러리 -->
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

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
    background-color: #ffffff;
    color: #222222;
    font-family: 'Press Start 2P', 'Courier New', monospace;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    overflow: hidden;
    transition: background-color 0.45s ease, color 0.45s ease;
  }}

  body.dark-mode {{
    background-color: #000000;
    color: #ffffff;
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
    border-bottom: 3px solid #222222;
    margin-bottom: 12px;
    transition: border-color 0.45s ease, color 0.45s ease;
  }}

  body.dark-mode #hud {{
    border-bottom-color: #ffffff;
  }}

  #game-container {{
    position: relative;
    width: 560px;
    height: 460px;
    border: 4px solid #222222;
    background-color: #ffffff;
    overflow: hidden;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.12);
    transition: border-color 0.45s ease, background-color 0.45s ease, box-shadow 0.45s ease;
  }}

  body.dark-mode #game-container {{
    border-color: #ffffff;
    background-color: #000000;
    box-shadow: none;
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
    opacity: 0;
  }}

  body.dark-mode .scanlines {{
    opacity: 1;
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
     1. 발랄한 플래시 게임풍 타이틀 화면 (로고 실제 2배 확대)
     ========================================================= */
  #title-screen {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background-color: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    z-index: 30;
    overflow: hidden;
  }}

  #title-photo-bg {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    object-fit: cover;
    z-index: 1;
    display: none;
  }}

  #title-vector-bg {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background:
      radial-gradient(rgba(255, 255, 255, 0.28) 2.5px, transparent 3px) 0 0 / 16px 16px,
      linear-gradient(172deg, #fff5b8 0%, #ffd1dc 45%, #ff8fab 100%);
    z-index: 1;
  }}

  .torn-paper-edge-top {{
    position: absolute;
    top: 0; right: 0;
    width: 55%;
    height: 36px;
    z-index: 2;
    pointer-events: none;
    filter: drop-shadow(0 2px 3px rgba(0,0,0,0.12));
  }}

  .torn-paper-edge-bottom {{
    position: absolute;
    bottom: 0; left: 0;
    width: 100%;
    height: 68px;
    z-index: 2;
    pointer-events: none;
    filter: drop-shadow(0 -2px 3px rgba(0,0,0,0.1));
  }}

  .sparkle {{
    position: absolute;
    width: 18px;
    height: 18px;
    background: radial-gradient(circle, #ffffff 10%, rgba(255,255,255,0) 70%);
    pointer-events: none;
    z-index: 4;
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
    0%, 100% {{ transform: scale(0.4) rotate(0deg); opacity: 0.35; }}
    50% {{ transform: scale(1.25) rotate(45deg); opacity: 1; }}
  }}

  @keyframes floatLogo {{
    0%, 100% {{ transform: translateY(0px) rotate(-1.2deg); }}
    50% {{ transform: translateY(-6px) rotate(1.2deg); }}
  }}

  .logo-area {{
    position: absolute;
    top: -12px;
    left: -14px;
    z-index: 5;
    animation: floatLogo 2.6s infinite ease-in-out;
    filter: drop-shadow(0 6px 12px rgba(180, 60, 100, 0.28));
    pointer-events: none;
  }}

  /* PNG 내부 빈 여백을 상쇄하고 로고 글씨 자체가 2배 크기로 보이도록 확대 */
  .logo-img {{
    width: 520px;
    height: auto;
    max-height: none;
    transform: scale(1.38);
    transform-origin: top left;
    object-fit: contain;
    mix-blend-mode: screen;
  }}

  .flash-vector-logo {{
    font-family: 'Fredoka One', cursive, sans-serif;
    text-align: left;
    line-height: 0.92;
    margin: 26px 0 0 28px;
  }}
  .flash-vector-logo .top-line {{
    font-size: 68px;
    background: linear-gradient(180deg, #fff380 0%, #ff7eb3 65%, #ff4d88 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 3px #2b2d6e;
    filter: drop-shadow(0 5px 0 #2b2d6e);
  }}
  .flash-vector-logo .sub-line {{
    font-size: 62px;
    margin-left: 95px;
    background: linear-gradient(180deg, #80f5ff 0%, #3b82f6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 3px #2b2d6e;
    filter: drop-shadow(0 5px 0 #2b2d6e);
  }}

  .menu-buttons {{
    position: absolute;
    bottom: 20px;
    right: 24px;
    z-index: 8;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}

  .flash-btn {{
    position: relative;
    width: 190px;
    height: 48px;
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
     2. 3단계 현실 균열 (① 사진 없이 희미한 선만 → ② 커서 올리면 한국 위성지도 열림 → ③ 클릭 시 전체 벗겨짐)
     ========================================================= */
  #reality-full-layer {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 16;
    display: none;
    /* 평소(CLOSED)에는 opacity: 0 이므로 지도가 전혀 보이지 않음 */
    opacity: 0;
    transition: clip-path 0.45s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.25s ease;
    pointer-events: none;
    background-color: #1a2421;
  }}

  /* 실제 한국 지도 앱 위성지도 컨테이너 */
  #korea-satellite-map {{
    width: 100%;
    height: 100%;
    z-index: 1;
  }}

  .leaflet-control-attribution,
  .leaflet-control-zoom {{
    display: none !important;
  }}

  /* 찢어진 종이 사진(찢ㅇ겨진거.jpg) 텍스처 오버레이 */
  #real-paper-texture {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    object-fit: cover;
    mix-blend-mode: screen;
    opacity: 0.45;
    z-index: 3;
    pointer-events: none;
  }}

  /* 평소(CLOSED)에는 이 종이 실금 선만 어두운 배경 위에 희미하게 보임 */
  #torn-paper-rim {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 17;
    pointer-events: none;
    display: none;
    transition: opacity 0.3s ease;
  }}

  #reality-tear-hitbox {{
    position: absolute;
    width: 135px;
    height: 105px;
    cursor: pointer;
    z-index: 19;
    display: none;
  }}

  /* =========================================================
     3. 스테이지 클리어 배너 & 화이트아웃 엔딩 & 크래시 종료
     ========================================================= */
  #clear-banner {{
    display: none;
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.88);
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
    color: #555555;
    display: flex;
    justify-content: space-between;
    transition: color 0.45s ease;
  }}

  body.dark-mode #status-bar {{
    color: #aaaaaa;
  }}

  .dpad {{
    margin-top: 10px;
    display: grid;
    grid-template-columns: repeat(3, 44px);
    grid-template-rows: repeat(2, 44px);
    gap: 6px;
  }}
  .dpad button {{
    background: #ffffff;
    color: #222222;
    border: 2px solid #222222;
    font-size: 13px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.45s ease;
  }}
  body.dark-mode .dpad button {{
    background: #000000;
    color: #ffffff;
    border-color: #ffffff;
  }}
  .dpad button:active {{
    background: #ff8fab;
    color: #ffffff;
  }}
  body.dark-mode .dpad button:active {{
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

      <!-- 현실 한국 위성 지도 앱 레이어 (마우스 올리기 전까지는 투명 숨김) -->
      <div id="reality-full-layer">
        <div id="korea-satellite-map"></div>
        <img id="real-paper-texture" src="" alt=""/>
      </div>

      <!-- 마우스 올리기 전: 어두운 화면 구석에 희미하게 보이는 종이 실금 선 -->
      <svg id="torn-paper-rim" viewBox="0 0 560 460" preserveAspectRatio="none">
        <path id="torn-rim-path-1" d="" fill="none" stroke="#64748b" stroke-width="1.5" stroke-linejoin="round"/>
        <path id="torn-rim-path-2" d="" fill="none" stroke="#475569" stroke-width="1.2" stroke-linejoin="round"/>
      </svg>

      <!-- 모서리 커서 감지 히트박스 -->
      <div id="reality-tear-hitbox"></div>

      <!-- 스테이지 통과 축하 배너 -->
      <div id="clear-banner">
        <h2 id="clear-title">STAGE CLEAR!<br>CONGRATULATIONS!</h2>
        <p id="clear-sub">&gt;&gt; NEXT STAGE</p>
      </div>

      <!-- 발랄한 플래시 게임풍 타이틀 화면 -->
      <div id="title-screen">
        <img id="title-photo-bg" src="" alt="Map-Pup's Quest Background"/>

        <div id="title-vector-bg">
          <svg class="torn-paper-edge-top" viewBox="0 0 300 36" preserveAspectRatio="none">
            <path d="M0,0 L300,0 L300,26 L282,22 L265,27 L245,20 L225,25 L205,19 L185,24 L165,18 L145,23 L125,17 L105,21 L85,15 L65,20 L45,14 L25,18 L10,12 L0,15 Z" fill="#ffffff"/>
          </svg>
          <svg class="torn-paper-edge-bottom" viewBox="0 0 560 68" preserveAspectRatio="none">
            <path d="M0,12 L22,18 L45,14 L68,22 L92,19 L115,27 L140,24 L165,33 L190,29 L215,38 L242,35 L268,44 L295,41 L322,49 L350,46 L378,54 L405,50 L432,57 L460,53 L490,59 L525,55 L560,60 L560,68 L0,68 Z" fill="#ffffff"/>
          </svg>
        </div>

        <div class="sparkle" style="top: 14%; left: 72%; animation-delay: 0s;"></div>
        <div class="sparkle" style="top: 26%; left: 88%; animation-delay: 0.5s;"></div>
        <div class="sparkle" style="top: 66%; left: 16%; animation-delay: 0.9s;"></div>
        <div class="sparkle" style="top: 44%; left: 62%; animation-delay: 0.3s;"></div>

        <div class="logo-area" id="vector-logo-box">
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
  const realityFullLayer = document.getElementById('reality-full-layer');
  const realPaperTexture = document.getElementById('real-paper-texture');
  const tornPaperRim = document.getElementById('torn-paper-rim');
  const tornRimPath1 = document.getElementById('torn-rim-path-1');
  const tornRimPath2 = document.getElementById('torn-rim-path-2');
  const realityTearHitbox = document.getElementById('reality-tear-hitbox');
  const clearBanner = document.getElementById('clear-banner');
  const clearTitle = document.getElementById('clear-title');
  const clearSub = document.getElementById('clear-sub');
  const whiteoutEnding = document.getElementById('whiteout-ending');

  // 1. 타이틀 배경 이미지 (타이틀배경.png) 적용
  const titleBgB64 = "{title_bg_b64}";
  if (titleBgB64) {{
    const titlePhotoBg = document.getElementById('title-photo-bg');
    titlePhotoBg.src = `data:image/png;base64,${{titleBgB64}}`;
    titlePhotoBg.style.display = 'block';
    document.getElementById('title-vector-bg').style.display = 'none';
  }}

  // 2. 2배 확대된 로고 이미지 적용
  const logoB64 = "{logo_b64}";
  if (logoB64) {{
    const logoBox = document.getElementById('vector-logo-box');
    logoBox.innerHTML = `<img src="data:image/jpeg;base64,${{logoB64}}" class="logo-img" alt="Map-Pup's Quest">`;
  }}

  // 3. 실제 종이 찢김 텍스처 이미지 (찢ㅇ겨진거.jpg) 적용
  const tearB64 = "{tear_b64}";
  if (tearB64) {{
    realPaperTexture.src = `data:image/jpeg;base64,${{tearB64}}`;
  }} else {{
    realPaperTexture.style.display = 'none';
  }}

  // =========================================================
  // 4. 한국 지도 앱 위성지도 초기화 (보내주신 서울 성북구 정릉/내부순환로 등 실제 한국 위성뷰)
  // =========================================================
  let leafletMap = null;
  const KOREA_MAP_COORDS = [
    {{ lat: 37.6062, lng: 127.0185, zoom: 16 }}, // Stage 1: 서울 성북구 정릉·길음·내부순환로 위성뷰 (스크린샷 지역!)
    {{ lat: 37.4979, lng: 127.0276, zoom: 16 }}, // Stage 2: 서울 강남역·테헤란로 교차로 위성뷰
    {{ lat: 37.5264, lng: 126.9328, zoom: 16 }}, // Stage 3: 서울 여의도 한강공원·원효대교 위성뷰
    {{ lat: 37.5729, lng: 126.9769, zoom: 16 }}  // Stage 4: 서울 광화문·세종대로 위성뷰
  ];

  function initKoreaSatelliteMap(stage) {{
    const coord = KOREA_MAP_COORDS[(stage - 1) % KOREA_MAP_COORDS.length];
    try {{
      if (!leafletMap && typeof L !== 'undefined') {{
        leafletMap = L.map('korea-satellite-map', {{
          center: [coord.lat, coord.lng],
          zoom: coord.zoom,
          zoomControl: false,
          attributionControl: false,
          dragging: false,
          scrollWheelZoom: false,
          doubleClickZoom: false
        }});

        // 1) 고해상도 위성 사진 베이스 레이어 (Esri World Imagery)
        L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}', {{
          maxZoom: 19
        }}).addTo(leafletMap);

        // 2) 한국어 도로명·지하철역·지명 라벨 오버레이 (Carto/OSM 라벨)
        L.tileLayer('https://{{s}}.basemaps.cartocdn.com/rastertiles/voyager_only_labels/{{z}}/{{x}}/{{y}}{{r}}.png', {{
          subdomains: 'abcd',
          maxZoom: 19
        }}).addTo(leafletMap);
      }} else if (leafletMap) {{
        leafletMap.setView([coord.lat, coord.lng], coord.zoom, {{ animate: false }});
        setTimeout(() => leafletMap.invalidateSize(), 50);
      }}
    }} catch (e) {{}}
  }}

  // =========================================================
  // 5. 스케치 그대로의 3단계 모서리 균열 데이터
  //    ① CLOSED: 사진 전혀 안 보이고 희미한 찢어진 종이 실금 선만 보임
  //    ② HOVER: 커서를 갖다 대면 균열이 열리며 한국 위성지도 일부분이 보임
  //    ③ PEELED: 클릭하면 화면 전체가 한국 위성지도로 벗겨짐
  // =========================================================
  const TEAR_CORNERS = {{
    1: {{
      hitbox: {{ top: '0px', right: '0px', left: 'auto', bottom: 'auto' }},
      closedClip: 'polygon(76% 0%, 81% 5%, 85% 3%, 89% 9%, 94% 8%, 97% 14%, 100% 17%, 100% 18%, 96% 15%, 93% 9%, 88% 10%, 84% 4%, 80% 6%, 75% 0%)',
      closedRim1: 'M 426,0 L 454,23 L 476,14 L 498,41 L 526,37 L 543,64 L 560,78',
      closedRim2: 'M 418,0 L 446,27 L 468,18 L 490,46 L 518,41 L 535,69 L 560,84',
      hoverClip: 'polygon(64% 0%, 70% 8%, 76% 6%, 81% 15%, 87% 13%, 92% 23%, 97% 22%, 100% 30%, 100% 37%, 92% 33%, 86% 35%, 80% 27%, 74% 28%, 68% 19%, 62% 17%, 58% 7%, 54% 0%)',
      hoverRim1: 'M 358,0 L 392,37 L 426,28 L 454,69 L 487,60 L 515,106 L 543,101 L 560,138',
      hoverRim2: 'M 302,0 L 325,32 L 347,78 L 381,87 L 414,129 L 448,124 L 482,161 L 515,152 L 560,170',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 100%, 4% 100%, 2% 96%, 0% 93%)',
      peeledRim1: 'M 0,428 L 11,442 L 22,460',
      peeledRim2: ''
    }},
    2: {{
      hitbox: {{ bottom: '0px', left: '0px', top: 'auto', right: 'auto' }},
      closedClip: 'polygon(0% 80%, 5% 84%, 9% 89%, 15% 92%, 19% 97%, 24% 100%, 23% 100%, 18% 97%, 14% 93%, 8% 90%, 4% 85%, 0% 81%)',
      closedRim1: 'M 0,368 L 28,386 L 50,409 L 84,423 L 106,446 L 134,460',
      closedRim2: 'M 0,374 L 22,391 L 45,414 L 78,428 L 101,451 L 126,460',
      hoverClip: 'polygon(0% 64%, 7% 68%, 11% 75%, 18% 77%, 22% 85%, 30% 88%, 35% 95%, 42% 100%, 33% 100%, 26% 95%, 20% 94%, 14% 87%, 8% 85%, 3% 77%, 0% 74%)',
      hoverRim1: 'M 0,294 L 39,313 L 62,345 L 101,354 L 123,391 L 168,405 L 196,437 L 235,460',
      hoverRim2: 'M 0,340 L 17,354 L 45,391 L 78,400 L 112,432 L 146,437 L 185,460',
      peeledClip: 'polygon(0% 0%, 96% 0%, 98% 4%, 100% 7%, 100% 100%, 0% 100%)',
      peeledRim1: 'M 538,0 L 549,18 L 560,32',
      peeledRim2: ''
    }},
    3: {{
      hitbox: {{ top: '0px', left: '0px', right: 'auto', bottom: 'auto' }},
      closedClip: 'polygon(0% 18%, 5% 14%, 9% 9%, 15% 7%, 20% 3%, 25% 0%, 26% 0%, 21% 4%, 16% 8%, 10% 10%, 6% 15%, 0% 19%)',
      closedRim1: 'M 0,83 L 28,64 L 50,41 L 84,32 L 112,14 L 140,0',
      closedRim2: 'M 0,89 L 34,69 L 56,46 L 90,37 L 118,18 L 146,0',
      hoverClip: 'polygon(0% 32%, 6% 26%, 12% 25%, 17% 17%, 24% 15%, 29% 7%, 36% 5%, 42% 0%, 48% 0%, 43% 9%, 36% 14%, 31% 22%, 23% 25%, 18% 33%, 10% 35%, 4% 41%, 0% 43%)',
      hoverRim1: 'M 0,147 L 34,120 L 67,115 L 95,78 L 134,69 L 162,32 L 202,23 L 235,0',
      hoverRim2: 'M 0,198 L 22,189 L 56,161 L 101,152 L 129,115 L 174,101 L 202,64 L 241,41 L 269,0',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 93%, 97% 96%, 95% 100%, 0% 100%)',
      peeledRim1: 'M 560,428 L 543,442 L 532,460',
      peeledRim2: ''
    }},
    4: {{
      hitbox: {{ bottom: '0px', right: '0px', top: 'auto', left: 'auto' }},
      closedClip: 'polygon(76% 100%, 81% 95%, 86% 93%, 91% 88%, 96% 85%, 100% 80%, 100% 81%, 97% 86%, 92% 89%, 87% 94%, 82% 96%, 77% 100%)',
      closedRim1: 'M 426,460 L 454,437 L 482,428 L 510,405 L 538,391 L 560,368',
      closedRim2: 'M 432,460 L 459,442 L 487,432 L 515,409 L 543,396 L 560,374',
      hoverClip: 'polygon(60% 100%, 66% 93%, 72% 92%, 78% 84%, 84% 82%, 89% 74%, 95% 71%, 100% 64%, 100% 72%, 94% 78%, 89% 85%, 82% 88%, 77% 95%, 70% 97%, 65% 100%)',
      hoverRim1: 'M 336,460 L 370,428 L 403,423 L 437,386 L 470,377 L 498,340 L 532,327 L 560,294',
      hoverRim2: 'M 364,460 L 392,446 L 431,437 L 459,405 L 498,391 L 526,359 L 560,331',
      peeledClip: 'polygon(5% 0%, 100% 0%, 100% 100%, 0% 100%, 0% 7%, 3% 4%)',
      peeledRim1: 'M 0,32 L 17,18 L 28,0',
      peeledRim2: ''
    }}
  }};

  let isTearPeeled = false;

  function setTearVisualState(stage, state) {{
    const data = TEAR_CORNERS[stage] || TEAR_CORNERS[1];
    if (state === 'CLOSED') {{
      // 마우스 안 갖다 댔을 때: 위성 지도 사진은 완전히 감추고(opacity: 0), 희미한 종이 실금 선만 보임
      realityFullLayer.style.clipPath = data.closedClip;
      realityFullLayer.style.opacity = '0';
      tornRimPath1.setAttribute('d', data.closedRim1);
      tornRimPath2.setAttribute('d', data.closedRim2);
      tornRimPath1.setAttribute('stroke', stage === 4 ? '#333333' : '#555555');
      tornRimPath2.setAttribute('stroke', stage === 4 ? '#222222' : '#3a3a3a');
      tornPaperRim.style.opacity = stage === 4 ? '0.45' : '0.6';
    }} else if (state === 'HOVER') {{
      // 커서를 갖다 댔을 때: 틈이 열리면서 한국 위성지도 일부분이 선명하게 나타남
      if (leafletMap) leafletMap.invalidateSize();
      realityFullLayer.style.clipPath = data.hoverClip;
      realityFullLayer.style.opacity = '1';
      tornRimPath1.setAttribute('d', data.hoverRim1);
      tornRimPath2.setAttribute('d', data.hoverRim2);
      tornRimPath1.setAttribute('stroke', '#f1f5f9');
      tornRimPath2.setAttribute('stroke', '#cbd5e1');
      tornPaperRim.style.opacity = '1';
    }} else if (state === 'PEELED') {{
      // 클릭했을 때: 균열이 완전히 벗겨지며 한국 위성지도 전체가 드러남
      if (leafletMap) leafletMap.invalidateSize();
      realityFullLayer.style.clipPath = data.peeledClip;
      realityFullLayer.style.opacity = '1';
      tornRimPath1.setAttribute('d', data.peeledRim1);
      tornRimPath2.setAttribute('d', data.peeledRim2);
      tornRimPath1.setAttribute('stroke', '#f1f5f9');
      tornPaperRim.style.opacity = '1';
    }}
  }}

  function positionRealityTear(stage) {{
    isTearPeeled = false;
    const data = TEAR_CORNERS[stage] || TEAR_CORNERS[1];
    realityTearHitbox.style.top = data.hitbox.top;
    realityTearHitbox.style.bottom = data.hitbox.bottom;
    realityTearHitbox.style.left = data.hitbox.left;
    realityTearHitbox.style.right = data.hitbox.right;

    realityFullLayer.style.display = 'block';
    tornPaperRim.style.display = 'block';
    realityTearHitbox.style.display = 'block';

    initKoreaSatelliteMap(stage);
    setTearVisualState(stage, 'CLOSED');
  }}

  function hideRealityTear() {{
    realityFullLayer.style.display = 'none';
    tornPaperRim.style.display = 'none';
    realityTearHitbox.style.display = 'none';
  }}

  realityTearHitbox.addEventListener('mouseenter', () => {{
    if (!isTearPeeled && (gameState === 'REVEAL' || gameState === 'PLAY')) {{
      playTone(320, 0.06, 'triangle', 0.07);
      setTearVisualState(currentStage, 'HOVER');
    }}
  }});

  realityTearHitbox.addEventListener('mouseleave', () => {{
    if (!isTearPeeled && (gameState === 'REVEAL' || gameState === 'PLAY')) {{
      setTearVisualState(currentStage, 'CLOSED');
    }}
  }});

  realityTearHitbox.addEventListener('click', (e) => {{
    e.stopPropagation();
    if (!isTearPeeled && (gameState === 'REVEAL' || gameState === 'PLAY')) {{
      isTearPeeled = true;
      realityTearHitbox.style.display = 'none';
      clearInterval(timerInterval);
      clearInterval(revealInterval);
      stopDryHorrorBGM();

      playTone(190, 0.09, 'sawtooth', 0.14);
      setTimeout(() => playTone(660, 0.14, 'sine', 0.15), 90);
      setTearVisualState(currentStage, 'PEELED');

      setTimeout(() => {{
        completeCurrentStage(true);
      }}, 950);
    }}
  }});

  function setGlobalTheme(isDark) {{
    if (isDark) {{
      document.body.classList.add('dark-mode');
    }} else {{
      document.body.classList.remove('dark-mode');
    }}
    try {{
      const parentApp = window.parent.document.querySelector('.stApp');
      if (parentApp) {{
        parentApp.style.backgroundColor = isDark ? '#000000' : '#FFFFFF';
        parentApp.style.color = isDark ? '#FFFFFF' : '#111111';
      }}
    }} catch (e) {{}}
  }}

  setGlobalTheme(false);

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

    setGlobalTheme(true);

    window.focus();
    document.body.focus();
    currentStage = 1;
    titleScreen.style.display = 'none';
    clearBanner.style.display = 'none';
    setupStage(currentStage);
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
    if (isTearPeeled) return;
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

    if (viaEasterEgg) {{
      playTone(880, 0.1, 'sine', 0.16);
      setTimeout(() => playTone(1174.66, 0.18, 'sine', 0.16), 80);
    }} else {{
      hideRealityTear();
      playClearFanfare();
    }}

    gameState = 'TRANSITION';

    if (currentStage < 4) {{
      clearTitle.innerHTML = `STAGE ${{currentStage}} CLEAR!<br>CONGRATULATIONS!`;
      clearSub.innerHTML = `&gt;&gt; NEXT STAGE`;
      clearBanner.style.display = 'flex';

      setTimeout(() => {{
        hideRealityTear();
        clearBanner.style.display = 'none';
        currentStage++;
        setupStage(currentStage);
      }}, 1500);
    }} else {{
      clearTitle.innerHTML = `ALL STAGES CLEAR!<br>CONGRATULATIONS!`;
      clearSub.innerHTML = `&gt;&gt; ENDING`;
      clearBanner.style.display = 'flex';

      setTimeout(() => {{
        hideRealityTear();
        triggerWhiteoutEnding();
      }}, 1200);
    }}
  }}

  function triggerWhiteoutEnding() {{
    whiteoutEnding.style.display = 'flex';
    void whiteoutEnding.offsetWidth;
    whiteoutEnding.style.opacity = '1';

    setGlobalTheme(false);

    setTimeout(() => {{
      clearBanner.style.display = 'none';
      vignette.style.opacity = '0';
      stageDisplay.innerText = 'STAGE 1/4';
      phaseDisplay.innerText = 'READY';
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
    if (gameState !== 'PLAY' || isTearPeeled) return;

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
    setGlobalTheme(true);
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    stopDryHorrorBGM();
    hideRealityTear();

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
    if (gameState === 'MENU') {{
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      requestAnimationFrame(render);
      return;
    }}

    ctx.fillStyle = '#000000';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    if (gameState === 'OFF') {{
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
