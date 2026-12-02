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

# 1) 평소(CLOSED) 상태의 얇은 실금 텍스처
crack_line_b64 = get_base64_image([
    "균열.png",
    "균열.jpg",
    "image_4f1908.png",
    "균열선.png"
])

# 2) 마우스 호버(HOVER) 시 벌어지는 실제 종이 찢김 텍스처
torn_paper_b64 = get_base64_image([
    "찢ㅇ겨진거.jpg",
    "찢ㅇ겨진거.png",
    "찢겨진거.jpg",
    "찢겨진거.png",
    "tear.jpg"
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

  /* 시간이 흐를수록 안쪽으로 서서히 잠식하는 칠흑 비네팅 */
  .horror-vignette {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    box-shadow: inset 0 0 140px 60px #000000;
    pointer-events: none;
    z-index: 6;
    opacity: 0;
    transition: opacity 0.6s ease, box-shadow 1s linear;
  }}

  /* =========================================================
     1. 타이틀 화면
     ========================================================= */
  #title-screen {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background-color: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    z-index: 30;
    overflow: hidden;
    cursor: pointer;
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

  @keyframes floatLogoCenter {{
    0%, 100% {{ transform: translateY(-14px) rotate(-1deg); }}
    50% {{ transform: translateY(-20px) rotate(1deg); }}
  }}

  .logo-area {{
    position: relative;
    z-index: 5;
    display: flex;
    align-items: center;
    justify-content: center;
    animation: floatLogoCenter 2.6s infinite ease-in-out;
    filter: drop-shadow(0 6px 12px rgba(180, 60, 100, 0.28));
    pointer-events: none;
  }}

  .logo-img {{
    width: 495px;
    height: auto;
    object-fit: contain;
    mix-blend-mode: screen;
  }}

  .flash-vector-logo {{
    font-family: 'Fredoka One', cursive, sans-serif;
    text-align: center;
    line-height: 0.95;
  }}
  .flash-vector-logo .top-line {{
    font-size: 52px;
    background: linear-gradient(180deg, #fff380 0%, #ff7eb3 65%, #ff4d88 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}
  .flash-vector-logo .sub-line {{
    font-size: 48px;
    background: linear-gradient(180deg, #80f5ff 0%, #3b82f6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}

  #press-enter-prompt {{
    position: absolute;
    bottom: 44px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 8;
    font-family: 'Press Start 2P', monospace;
    font-size: 13px;
    letter-spacing: 1.5px;
    color: #2b2d6e;
    background: rgba(255, 255, 255, 0.82);
    padding: 10px 18px;
    border-radius: 20px;
    border: 2.5px solid #2b2d6e;
    box-shadow: 0 4px 0 #2b2d6e;
    white-space: nowrap;
    animation: pulsePrompt 1.1s infinite steps(2, start);
  }}

  @keyframes pulsePrompt {{
    0%, 100% {{ opacity: 1; transform: translateX(-50%) scale(1); }}
    50% {{ opacity: 0.35; transform: translateX(-50%) scale(0.98); }}
  }}

  /* =========================================================
     2. 100% 실제 사진(균열.png & 찢ㅇ겨진거.jpg) 기반 균열 연출
     ========================================================= */
  /* 한국 위성 지도 전체 배경 레이어 */
  #reality-full-layer {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 16;
    display: none;
    opacity: 0;
    transition: clip-path 0.38s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.2s ease;
    pointer-events: none;
    background-color: #1a2421;
  }}

  #korea-satellite-map {{
    width: 100%;
    height: 100%;
    z-index: 1;
  }}

  .leaflet-control-attribution,
  .leaflet-control-zoom {{
    display: none !important;
  }}

  /* ① 평소(CLOSED) 상태: 균열.png (얇고 희미한 실금) */
  #real-crack-texture-el {{
    position: absolute;
    width: 135px;
    height: 14px;
    z-index: 17;
    pointer-events: none;
    display: none;
    object-fit: fill;
    opacity: 0.22;
    filter: brightness(0.45) contrast(1.6);
    transition: opacity 0.2s ease;
  }}

  /* ② 호버(HOVER) 상태: 실제 종이 찢김 사진(찢ㅇ겨진거.jpg) 텍스처 오버레이 */
  #real-torn-paper-el {{
    position: absolute;
    width: 195px;
    height: 145px;
    z-index: 18;
    pointer-events: none;
    display: none;
    opacity: 0;
    object-fit: cover;
    /* 찢ㅇ겨진거.jpg의 가운데 검은 틈을 투명하게 만들어 아래 위성지도가 보이게 하고,
       주변 회색 종이 질감과 하얀 찢어진 단면 섬유질을 그대로 남김 */
    mix-blend-mode: screen;
    filter: contrast(1.15) drop-shadow(0 2px 6px rgba(0, 0, 0, 0.9));
    -webkit-mask-image: radial-gradient(ellipse at center, #000 56%, transparent 94%);
    mask-image: radial-gradient(ellipse at center, #000 56%, transparent 94%);
    transition: opacity 0.22s ease, transform 0.28s ease;
  }}

  #reality-tear-hitbox {{
    position: absolute;
    width: 125px;
    height: 95px;
    cursor: pointer;
    z-index: 19;
    display: none;
  }}

  /* =========================================================
     3. 스테이지 클리어 배너 & 화이트아웃 엔딩 & 섬뜩한 크래시 종료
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
    font-size: 13.5px;
    line-height: 2.0;
    color: #9e9e9e;
    max-width: 500px;
    white-space: pre-line;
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

      <!-- 한국 위성 지도 전체 배경 레이어 -->
      <div id="reality-full-layer">
        <div id="korea-satellite-map"></div>
      </div>

      <!-- ① 평소(CLOSED) 상태의 실제 얇은 균열선 사진 (균열.png) -->
      <img id="real-crack-texture-el" src="" alt=""/>

      <!-- ② 호버(HOVER) 상태의 실제 찢어진 종이 사진 (찢ㅇ겨진거.jpg) -->
      <img id="real-torn-paper-el" src="" alt=""/>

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

        <div class="sparkle" style="top: 16%; left: 22%; animation-delay: 0s;"></div>
        <div class="sparkle" style="top: 22%; left: 78%; animation-delay: 0.5s;"></div>
        <div class="sparkle" style="top: 68%; left: 18%; animation-delay: 0.9s;"></div>
        <div class="sparkle" style="top: 65%; left: 82%; animation-delay: 0.3s;"></div>

        <div class="logo-area" id="vector-logo-box">
          <div class="flash-vector-logo">
            <div class="top-line">♪Map-Pup's</div>
            <div class="sub-line">♥Quest!</div>
          </div>
        </div>

        <div id="press-enter-prompt">PRESS ENTER TO START</div>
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

  <!-- Stage 4 시간 초과 시 해석할수록 섬뜩한 오류 종료 화면 -->
  <div id="crash-screen">
    <div id="crash-text"></div>
  </div>

<script>
(function() {{
  const canvas = document.getElementById('gameCanvas');
  const ctx = canvas.getContext('2d');
  const titleScreen = document.getElementById('title-screen');
  const stageDisplay = document.getElementById('stage-display');
  const phaseDisplay = document.getElementById('phase-display');
  const timerDisplay = document.getElementById('timer-display');
  const hintText = document.getElementById('hint-text');
  const vignette = document.getElementById('vignette');
  const crashScreen = document.getElementById('crash-screen');
  const crashTextEl = document.getElementById('crash-text');
  const gameContainer = document.getElementById('game-container');
  const realityFullLayer = document.getElementById('reality-full-layer');
  const realCrackTextureEl = document.getElementById('real-crack-texture-el');
  const realTornPaperEl = document.getElementById('real-torn-paper-el');
  const realityTearHitbox = document.getElementById('reality-tear-hitbox');
  const clearBanner = document.getElementById('clear-banner');
  const clearTitle = document.getElementById('clear-title');
  const clearSub = document.getElementById('clear-sub');
  const whiteoutEnding = document.getElementById('whiteout-ending');

  // 1. 타이틀 배경 이미지 적용
  const titleBgB64 = "{title_bg_b64}";
  if (titleBgB64) {{
    const titlePhotoBg = document.getElementById('title-photo-bg');
    titlePhotoBg.src = `data:image/png;base64,${{titleBgB64}}`;
    titlePhotoBg.style.display = 'block';
    document.getElementById('title-vector-bg').style.display = 'none';
  }}

  // 2. 로고 이미지 적용
  const logoB64 = "{logo_b64}";
  if (logoB64) {{
    const logoBox = document.getElementById('vector-logo-box');
    logoBox.innerHTML = `<img src="data:image/jpeg;base64,${{logoB64}}" class="logo-img" alt="Map-Pup's Quest">`;
  }}

  // 3. 평소(CLOSED) 실제 실금 사진 (균열.png / image_4f1908.png) 적용
  const crackLineB64 = "{crack_line_b64}";
  if (crackLineB64) {{
    realCrackTextureEl.src = `data:image/png;base64,${{crackLineB64}}`;
  }} else {{
    realCrackTextureEl.src = "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 20'><path d='M0,10 Q25,4 50,11 T100,9 T150,12 T200,8' fill='none' stroke='%23ffffff' stroke-width='1.1'/></svg>";
  }}

  // 4. 호버(HOVER) 실제 찢어진 종이 사진 (찢ㅇ겨진거.jpg) 적용
  const tornPaperB64 = "{torn_paper_b64}";
  if (tornPaperB64) {{
    realTornPaperEl.src = `data:image/jpeg;base64,${{tornPaperB64}}`;
  }}

  // =========================================================
  // 5. 한국 지도 앱 위성지도 초기화
  // =========================================================
  let leafletMap = null;
  const KOREA_MAP_COORDS = [
    {{ lat: 37.6062, lng: 127.0185, zoom: 16 }}, // Stage 1: 서울 성북구 정릉·내부순환로 위성뷰
    {{ lat: 37.4979, lng: 127.0276, zoom: 16 }}, // Stage 2: 서울 강남역·테헤란로 교차로 위성뷰
    {{ lat: 37.5264, lng: 126.9328, zoom: 16 }}, // Stage 3: 서울 여의도 한강공원 위성뷰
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

        L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}', {{
          maxZoom: 19
        }}).addTo(leafletMap);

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
  // 6. 100% 실제 사진 기반 균열 배치 및 상태 제어
  //    ① CLOSED: 균열.png 실금만 보임 (지도 투명)
  //    ② HOVER: 찢ㅇ겨진거.jpg 종이 단면이 나타나며 그 틈으로 한국 위성지도 일부분 노출
  //    ③ PEELED: 클릭 시 화면 전체가 한국 위성지도로 벗겨짐
  // =========================================================
  const TEAR_CORNERS = {{
    1: {{
      hitbox: {{ top: '0px', right: '0px', left: 'auto', bottom: 'auto' }},
      crackPos: {{ top: '28px', right: '-14px', left: 'auto', bottom: 'auto', transform: 'rotate(38deg)' }},
      tornPos:  {{ top: '-12px', right: '-18px', left: 'auto', bottom: 'auto', transform: 'rotate(64deg)' }},
      hoverClip: 'polygon(68% 0%, 100% 0%, 100% 34%, 92% 31%, 84% 24%, 76% 14%)',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }},
    2: {{
      hitbox: {{ bottom: '0px', left: '0px', top: 'auto', right: 'auto' }},
      crackPos: {{ bottom: '28px', left: '-14px', top: 'auto', right: 'auto', transform: 'rotate(38deg)' }},
      tornPos:  {{ bottom: '-12px', left: '-18px', top: 'auto', right: 'auto', transform: 'rotate(64deg)' }},
      hoverClip: 'polygon(0% 66%, 8% 69%, 16% 76%, 24% 86%, 32% 100%, 0% 100%)',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }},
    3: {{
      hitbox: {{ top: '0px', left: '0px', right: 'auto', bottom: 'auto' }},
      crackPos: {{ top: '28px', left: '-14px', right: 'auto', bottom: 'auto', transform: 'rotate(-38deg)' }},
      tornPos:  {{ top: '-12px', left: '-18px', right: 'auto', bottom: 'auto', transform: 'rotate(-64deg)' }},
      hoverClip: 'polygon(0% 0%, 32% 0%, 24% 14%, 16% 24%, 8% 31%, 0% 34%)',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }},
    4: {{
      hitbox: {{ bottom: '0px', right: '0px', top: 'auto', left: 'auto' }},
      crackPos: {{ bottom: '28px', right: '-14px', top: 'auto', left: 'auto', transform: 'rotate(-38deg)' }},
      tornPos:  {{ bottom: '-12px', right: '-18px', top: 'auto', left: 'auto', transform: 'rotate(-64deg)' }},
      hoverClip: 'polygon(76% 86%, 84% 76%, 92% 69%, 100% 66%, 100% 100%, 68% 100%)',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }}
  }};

  let isTearPeeled = false;

  function setTearVisualState(stage, state) {{
    const data = TEAR_CORNERS[stage] || TEAR_CORNERS[1];
    if (state === 'CLOSED') {{
      realityFullLayer.style.opacity = '0';
      realTornPaperEl.style.opacity = '0';
      realCrackTextureEl.style.display = 'block';
      realCrackTextureEl.style.opacity = stage === 4 ? '0.13' : '0.22';
    }} else if (state === 'HOVER') {{
      if (leafletMap) leafletMap.invalidateSize();
      realCrackTextureEl.style.opacity = '0';
      realityFullLayer.style.clipPath = data.hoverClip;
      realityFullLayer.style.opacity = '1';
      realTornPaperEl.style.display = 'block';
      realTornPaperEl.style.opacity = '1';
    }} else if (state === 'PEELED') {{
      if (leafletMap) leafletMap.invalidateSize();
      realCrackTextureEl.style.opacity = '0';
      realTornPaperEl.style.opacity = '0';
      realityFullLayer.style.clipPath = data.peeledClip;
      realityFullLayer.style.opacity = '1';
    }}
  }}

  function positionRealityTear(stage) {{
    isTearPeeled = false;
    const data = TEAR_CORNERS[stage] || TEAR_CORNERS[1];
    realityTearHitbox.style.top = data.hitbox.top;
    realityTearHitbox.style.bottom = data.hitbox.bottom;
    realityTearHitbox.style.left = data.hitbox.left;
    realityTearHitbox.style.right = data.hitbox.right;

    realCrackTextureEl.style.top = data.crackPos.top;
    realCrackTextureEl.style.bottom = data.crackPos.bottom;
    realCrackTextureEl.style.left = data.crackPos.left;
    realCrackTextureEl.style.right = data.crackPos.right;
    realCrackTextureEl.style.transform = data.crackPos.transform;

    realTornPaperEl.style.top = data.tornPos.top;
    realTornPaperEl.style.bottom = data.tornPos.bottom;
    realTornPaperEl.style.left = data.tornPos.left;
    realTornPaperEl.style.right = data.tornPos.right;
    realTornPaperEl.style.transform = data.tornPos.transform;

    realityFullLayer.style.display = 'block';
    realTornPaperEl.style.display = 'block';
    realityTearHitbox.style.display = 'block';

    initKoreaSatelliteMap(stage);
    setTearVisualState(stage, 'CLOSED');
  }}

  function hideRealityTear() {{
    realityFullLayer.style.display = 'none';
    realCrackTextureEl.style.display = 'none';
    realTornPaperEl.style.display = 'none';
    realityTearHitbox.style.display = 'none';
  }}

  realityTearHitbox.addEventListener('mouseenter', () => {{
    if (!isTearPeeled && (gameState === 'REVEAL' || gameState === 'PLAY')) {{
      playDryClickPulse(150, 0.08);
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

  // =========================================================
  // 7. 오디오 엔진 (점프스케어 없이 숨통을 조이는 극저음·심박·정전기 사운드)
  // =========================================================
  let audioCtx = null;
  let horrorBgmNodes = [];
  let horrorPulseTimer = null;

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

  function playDryClickPulse(pitch = 95, vol = 0.16) {{
    try {{
      if (!audioCtx) return;
      const bufferSize = Math.floor(audioCtx.sampleRate * 0.028);
      const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
      const data = buffer.getChannelData(0);
      for (let i = 0; i < bufferSize; i++) {{
        data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (bufferSize * 0.22));
      }}
      const noise = audioCtx.createBufferSource();
      noise.buffer = buffer;

      const filter = audioCtx.createBiquadFilter();
      filter.type = 'bandpass';
      filter.frequency.setValueAtTime(pitch * 11, audioCtx.currentTime);
      filter.Q.setValueAtTime(4.5, audioCtx.currentTime);

      const gain = audioCtx.createGain();
      gain.gain.setValueAtTime(vol, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.028);

      noise.connect(filter);
      filter.connect(gain);
      gain.connect(audioCtx.destination);
      noise.start();
    }} catch (e) {{}}
  }}

  function startDryHorrorBGM() {{
    stopDryHorrorBGM();
    try {{
      if (!audioCtx) return;
      // 1) 서서히 숨통을 조이는 불협화음 서브 베이스 드론 (32.7Hz C1 + 34.6Hz C#1 + 46.2Hz F#1)
      const freqs = [32.70, 34.65, 46.25];
      freqs.forEach((f, idx) => {{
        const osc = audioCtx.createOscillator();
        const filter = audioCtx.createBiquadFilter();
        filter.type = 'lowpass';
        filter.frequency.setValueAtTime(145, audioCtx.currentTime);

        const gain = audioCtx.createGain();
        osc.type = idx === 0 ? 'sawtooth' : 'sine';
        osc.frequency.setValueAtTime(f, audioCtx.currentTime);

        const lfo = audioCtx.createOscillator();
        const lfoGain = audioCtx.createGain();
        lfo.frequency.setValueAtTime(0.18 + idx * 0.09, audioCtx.currentTime);
        lfoGain.gain.setValueAtTime(1.6, audioCtx.currentTime);
        lfo.connect(lfoGain);
        lfoGain.connect(osc.frequency);
        lfo.start();

        gain.gain.setValueAtTime(idx === 0 ? 0.055 : 0.08, audioCtx.currentTime);
        osc.connect(filter);
        filter.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start();

        horrorBgmNodes.push({{ osc, lfo, gain }});
      }});

      // 2) 두근거리는 심장 박동(lub-dub) + 바싹 마른 초침 클릭
      let step = 0;
      const schedulePulse = () => {{
        if (gameState === 'OFF' || gameState === 'MENU' || currentStage !== 4) return;
        step++;
        const isLub = step % 2 === 1;
        // 심박 저음 펄스
        playTone(isLub ? 44 : 36, 0.09, 'sine', isLub ? 0.22 : 0.16);
        // 건조한 기계음 초침
        if (isLub) {{
          playDryClickPulse(115, 0.14);
        }}
        // 불규칙하게 귓가에서 바스락거리는 미세 노이즈
        if (Math.random() < 0.28) {{
          setTimeout(() => playDryClickPulse(260, 0.05), 80);
        }}

        const urgency = Math.max(0, 18 - Math.max(0, timeLeft));
        const nextDelay = isLub
          ? Math.max(130, 230 - urgency * 5)
          : Math.max(220, 560 - urgency * 18);
        horrorPulseTimer = setTimeout(schedulePulse, nextDelay);
      }};
      schedulePulse();
    }} catch (e) {{}}
  }}

  function stopDryHorrorBGM() {{
    clearTimeout(horrorPulseTimer);
    horrorBgmNodes.forEach(node => {{
      try {{
        node.osc.stop();
        node.lfo.stop();
        node.osc.disconnect();
      }} catch (e) {{}}
    }});
    horrorBgmNodes = [];
  }}

  // =========================================================
  // 8. 스테이지 난이도 & 심리적 공포 연출
  // =========================================================
  const STAGE_CONFIG = {{
    1: {{ grid: 5,  minSteps: 6,  revealMs: 360, timeLimit: 45, hidePlayer: false, extreme: false }},
    2: {{ grid: 6,  minSteps: 9,  revealMs: 300, timeLimit: 45, hidePlayer: false, extreme: false }},
    3: {{ grid: 7,  minSteps: 12, revealMs: 250, timeLimit: 40, hidePlayer: false, extreme: false }},
    4: {{ grid: 17, minSteps: 72, revealMs: 52,  timeLimit: 18, hidePlayer: true,  extreme: true  }}
  }};

  // Stage 4에서 시간이 줄어들수록 바뀌는 불길한 심리 압박 문구
  const CREEPY_WHISPERS = [
    {{ at: 18, text: "where is the way?" }},
    {{ at: 14, text: "you are walking in circles." }},
    {{ at: 10, text: "don't look away from the screen." }},
    {{ at: 6,  text: "it found your location." }},
    {{ at: 3,  text: "don't turn around." }}
  ];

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
    let bestPath = [];
    for (let attempt = 0; attempt < 900; attempt++) {{
      let startX = Math.floor(Math.random() * gridSize);
      let startY = Math.floor(Math.random() * gridSize);
      let visited = new Set([startX + ',' + startY]);
      let currentPath = [{{ x: startX, y: startY }}];

      while (currentPath.length < targetLength) {{
        let curr = currentPath[currentPath.length - 1];
        let dirs = [
          {{ dx: 0, dy: -1 }}, {{ dx: 0, dy: 1 }},
          {{ dx: -1, dy: 0 }}, {{ dx: 1, dy: 0 }}
        ];

        if (currentPath.length >= 2) {{
          let prev = currentPath[currentPath.length - 2];
          let lastDx = curr.x - prev.x;
          let lastDy = curr.y - prev.y;
          dirs.sort((a, b) => {{
            let aSame = (a.dx === lastDx && a.dy === lastDy) ? 1 : 0;
            let bSame = (b.dx === lastDx && b.dy === lastDy) ? 1 : 0;
            if (aSame !== bSame) return aSame - bSame;
            return Math.random() - 0.5;
          }});
        }} else {{
          dirs.sort(() => Math.random() - 0.5);
        }}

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

      if (currentPath.length > bestPath.length) {{
        bestPath = currentPath;
      }}
      if (currentPath.length >= targetLength) {{
        return currentPath;
      }}
    }}
    return bestPath.length > 0 ? bestPath : [{{x:0, y:0}}, {{x:1, y:0}}, {{x:1, y:1}}, {{x:2, y:1}}, {{x:2, y:2}}];
  }}

  function startGame() {{
    if (gameState !== 'MENU') return;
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
    stageDisplay.style.color = cfg.extreme ? '#555555' : '#ffffff';

    positionRealityTear(stage);

    if (cfg.extreme) {{
      vignette.style.boxShadow = 'inset 0 0 140px 60px #000000';
      vignette.style.opacity = '1';
      gameContainer.style.borderColor = '#222222';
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
    phaseDisplay.style.color = cfg.extreme ? '#666666' : '#ffffff';
    hintText.innerText = cfg.extreme ? 'SIGNAL: LOST' : 'STEP: 0 / ' + (path.length - 1);
    timerDisplay.innerText = 'TIME: ' + cfg.timeLimit + 's';

    fakePaths = [];
    if (cfg.extreme) {{
      for (let i = 0; i < 16; i++) {{
        let branchFrom = path[Math.floor(Math.random() * (path.length - 4)) + 2];
        let midX = Math.min(cfg.grid - 1, Math.max(0, branchFrom.x + (Math.random() > 0.5 ? 2 : -2)));
        let midY = branchFrom.y;
        let endX = midX;
        let endY = Math.min(cfg.grid - 1, Math.max(0, branchFrom.y + (Math.random() > 0.5 ? 3 : -3)));
        fakePaths.push([branchFrom, {{ x: midX, y: midY }}, {{ x: endX, y: endY }}]);
      }}
    }}

    revealInterval = setInterval(() => {{
      revealedCount++;
      if (!cfg.extreme) {{
        const stepFreq = 440 + (revealedCount * 28);
        playTone(stepFreq, 0.12, 'square', 0.14);
      }} else {{
        playDryClickPulse(140, 0.08);
      }}

      if (revealedCount >= path.length) {{
        clearInterval(revealInterval);
        setTimeout(() => {{
          startPlayPhase(stage);
        }}, cfg.extreme ? 110 : 750);
      }}
    }}, cfg.revealMs);
  }}

  function getCreepyWhisper(secondsLeft) {{
    for (let item of CREEPY_WHISPERS) {{
      if (secondsLeft >= item.at) return item.text;
    }}
    return "don't turn around.";
  }}

  function startPlayPhase(stage) {{
    if (isTearPeeled) return;
    const cfg = STAGE_CONFIG[stage];
    gameState = 'PLAY';
    phaseDisplay.innerText = cfg.extreme ? 'where is the way?' : 'GO!';
    phaseDisplay.style.color = cfg.extreme ? '#666666' : '#ffffff';
    timeLeft = cfg.timeLimit;

    if (!cfg.extreme) {{
      playTone(260, 0.22, 'triangle', 0.14);
    }}

    timerInterval = setInterval(() => {{
      timeLeft--;
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';

      if (stage === 4) {{
        // 시간이 줄어들수록 어둠이 화면 안쪽까지 서서히 조여옴
        const elapsed = 18 - Math.max(0, timeLeft);
        const spread = 60 + elapsed * 7.5;
        vignette.style.boxShadow = `inset 0 0 165px ${{spread}}px #000000`;

        // 속삭임 문구 갱신
        phaseDisplay.innerText = getCreepyWhisper(timeLeft);
        if (timeLeft <= 6) {{
          phaseDisplay.style.color = '#8a3b3b';
          timerDisplay.style.color = '#8a3b3b';
        }}
      }}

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
    timerDisplay.style.color = '';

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
        playDryClickPulse(160, 0.07);
        phaseDisplay.innerText = getCreepyWhisper(timeLeft);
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
      playDryClickPulse(55, 0.24);
      playerPos = {{ x: path[0].x, y: path[0].y }};
      playerStepIndex = 0;
      phaseDisplay.innerText = 'wrong way. it heard you.';
      phaseDisplay.style.color = '#994444';

      clearTimeout(wrongWayTimeout);
      wrongWayTimeout = setTimeout(() => {{
        if (gameState === 'PLAY' && currentStage === 4) {{
          phaseDisplay.innerText = getCreepyWhisper(timeLeft);
          phaseDisplay.style.color = timeLeft <= 6 ? '#8a3b3b' : '#666666';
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

  // =========================================================
  // 9. 해석할수록 소름 돋는 Stage 4 시간 초과 에러 메시지 (한 줄씩 건조하게 출력)
  // =========================================================
  function cutOffGame() {{
    gameState = 'OFF';
    setGlobalTheme(true);
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    stopDryHorrorBGM();
    hideRealityTear();

    // 전원이 툭 끊기는 건조한 릴레이 차단음
    playDryClickPulse(45, 0.25);

    const errorLines = [
      "FATAL_ERR_0x00000404 : PLAYER_DISCONNECTED",
      "",
      "> session owner : UNKNOWN (override confirmed)",
      "> your map has been handed over to someone else.",
      "> local GPS pin locked : [YOUR CURRENT ROOM]",
      "> camera / mic sync : passive listening...",
      "",
      "it followed your footsteps back from the dark.",
      "the door behind you is no longer closed.",
      "",
      "do not turn around.",
      "process terminated."
    ];

    crashTextEl.textContent = "";
    crashScreen.style.display = "flex";

    let lineIdx = 0;
    const typeNextLine = () => {{
      if (lineIdx < errorLines.length) {{
        crashTextEl.textContent += (lineIdx > 0 ? "\\n" : "") + errorLines[lineIdx];
        if (errorLines[lineIdx] !== "") {{
          playDryClickPulse(130, 0.06);
        }}
        lineIdx++;
        setTimeout(typeNextLine, lineIdx >= 7 ? 650 : 320);
      }} else {{
        setTimeout(() => {{
          if (audioCtx) {{
            try {{ audioCtx.close(); }} catch (e) {{}}
          }}
        }}, 400);
      }}
    }};
    typeNextLine();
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
      ctx.strokeStyle = cfg.extreme ? '#6e6e6e' : '#ffffff';
      ctx.lineWidth = cfg.extreme ? 1.8 : 5;
      ctx.lineCap = 'square';
      ctx.beginPath();

      for (let i = 0; i < revealedCount; i++) {{
        const px = path[i].x * cellW + cellW / 2;
        const py = path[i].y * cellH + cellH / 2;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }}
      ctx.stroke();

      if (cfg.extreme && fakePaths.length > 0 && revealedCount > 4) {{
        ctx.strokeStyle = '#353535';
        ctx.lineWidth = 1.6;
        fakePaths.forEach(fp => {{
          ctx.beginPath();
          ctx.moveTo(fp[0].x * cellW + cellW / 2, fp[0].y * cellH + cellH / 2);
          ctx.lineTo(fp[1].x * cellW + cellW / 2, fp[1].y * cellH + cellH / 2);
          ctx.lineTo(fp[2].x * cellW + cellW / 2, fp[2].y * cellH + cellH / 2);
          ctx.stroke();
        }});
      }}

      const tip = path[revealedCount - 1];
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(
        tip.x * cellW + cellW / 2 - 4,
        tip.y * cellH + cellH / 2 - 4,
        8, 8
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

  titleScreen.addEventListener('click', startGame);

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
