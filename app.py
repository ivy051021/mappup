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

# 첨부된 실제 도시 풍경 사진 및 타이틀 이미지 로드
city_b64 = get_base64_image([
    "ivana-cajina-4oHCnZx1umk-unsplash.jpg",
    "city.jpg",
    "city.png"
])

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

# Streamlit 부모 페이지 자체의 배경색을 제어할 수 있도록 기본 스타일 설정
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
    /* 초기 타이틀 상태: 페이지 전체가 밝고 깨끗한 흰색 */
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

  /* 게임 시작 시(dark-mode) 페이지 전체가 순식간에 어둡게 변함 */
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
     1. 타이틀 화면 (사진 3: 찢어진 종이 테두리 + 폴카닷 + 발랄한 플래시 스타일)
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

  /* 사진 3(타이틀2222.jpg)을 직접 띄울 때 사용하는 배경 레이어 */
  #title-photo-bg {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    object-fit: cover;
    z-index: 1;
    display: none;
  }}

  /* 사진 3과 똑같은 폴카닷 + 찢어진 흰색 종이 테두리 벡터 폴백 레이어 */
  #title-vector-bg {{
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background:
      radial-gradient(rgba(255, 255, 255, 0.28) 2.5px, transparent 3px) 0 0 / 16px 16px,
      linear-gradient(172deg, #fff5b8 0%, #ffd1dc 45%, #ff8fab 100%);
    z-index: 1;
  }}

  /* 상단 우측 & 하단 좌측 흰색 찢어진 종이 테두리 SVG */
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
    0%, 100% {{ transform: translateY(0px) rotate(-1.5deg); }}
    50% {{ transform: translateY(-5px) rotate(1.5deg); }}
  }}

  .logo-area {{
    position: relative;
    z-index: 5;
    align-self: flex-start;
    margin: 22px 0 0 26px;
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
    font-size: 46px;
    background: linear-gradient(180deg, #fff380 0%, #ff7eb3 65%, #ff4d88 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}
  .flash-vector-logo .sub-line {{
    font-size: 42px;
    margin-left: 72px;
    background: linear-gradient(180deg, #80f5ff 0%, #3b82f6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}

  /* 실제 타이틀2222.jpg가 있을 때 우측 하단 START/QUIT 위치에 투명 클릭 핫스팟 배치 */
  .menu-buttons {{
    position: relative;
    z-index: 6;
    align-self: flex-end;
    display: flex;
    flex-direction: column;
    gap: 12px;
    margin: 0 28px 26px 0;
  }}

  .flash-btn {{
    position: relative;
    width: 195px;
    height: 52px;
    border-radius: 26px;
    border: 3.5px solid #2b2d6e;
    font-family: 'Fredoka One', cursive, sans-serif;
    font-size: 22px;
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
     2. 실제 사진 기반 종이 찢어진 균열 & 현실 도시 풍경 (사진 1 & 2)
     ========================================================= */
  #reality-tear-zone {{
    position: absolute;
    width: 96px;
    height: 62px;
    cursor: pointer;
    z-index: 18;
    display: none;
    align-items: center;
    justify-content: center;
  }}

  /* 실제 종이 섬유질 단면과 사진 1(도시 교차로 항공뷰)이 합쳐진 SVG 틈새 */
  #reality-tear-svg {{
    width: 100%;
    height: 100%;
    opacity: 0.38; /* 평소엔 어두운 화면 속 희미하게 찢어진 종이 실금처럼 보임 */
    transform: scale(0.78);
    transition: all 0.35s cubic-bezier(0.22, 1, 0.36, 1);
    filter: drop-shadow(0 0 2px rgba(255, 255, 255, 0.25));
  }}

  #reality-tear-zone:hover #reality-tear-svg {{
    opacity: 1;
    transform: scale(1.22) rotate(-3deg);
    filter: drop-shadow(0 4px 12px rgba(0, 0, 0, 0.9)) drop-shadow(0 0 4px rgba(255, 255, 255, 0.7));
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

      <!-- 실제 종이 찢어짐 텍스처 + 현실 도시 풍경 사진이 담긴 이스터에그 균열 -->
      <div id="reality-tear-zone">
        <svg id="reality-tear-svg" viewBox="0 0 120 76" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <!-- 거칠고 불규칙한 실제 종이 찢어진 외곽 단면 (사진 2 참고) -->
            <path id="paper-outer-tear" d="
              M 4,36 L 11,31 L 17,33 L 24,25 L 31,28 L 38,20 L 45,23 L 53,14 L 61,18 L 69,12 L 77,17 L 85,10 L 94,15 L 103,9 L 112,16 L 117,24
              L 111,33 L 115,41 L 107,49 L 101,55 L 92,53 L 84,61 L 75,58 L 66,66 L 57,62 L 48,68 L 39,61 L 30,65 L 21,57 L 12,59 L 6,49 Z
            "/>
            <!-- 안쪽 뚫린 현실 구멍 -->
            <clipPath id="inner-reality-clip">
              <path d="
                M 11,37 L 18,34 L 25,28 L 32,31 L 39,24 L 46,27 L 54,19 L 62,22 L 70,17 L 78,21 L 86,15 L 95,20 L 104,15 L 110,23
                L 105,32 L 108,39 L 100,46 L 93,50 L 84,49 L 76,55 L 67,53 L 58,60 L 49,56 L 40,61 L 31,55 L 22,57 L 14,50 L 9,43 Z
              "/>
            </clipPath>
            <!-- 종이 섬유질 질감 필터 -->
            <filter id="paper-grain" x="-10%" y="-10%" width="120%" height="120%">
              <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" result="noise"/>
              <feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.14 0" in="noise" result="coloredNoise"/>
              <feComposite operator="in" in="coloredNoise" in2="SourceGraphic" result="textured"/>
              <feBlend mode="multiply" in="SourceGraphic" in2="textured"/>
            </filter>
          </defs>

          <!-- 1. 찢어진 하얀 종이 단면 (섬유질 테두리) -->
          <use href="#paper-outer-tear" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1" filter="url(#paper-grain)"/>

          <!-- 2. 그 틈 사이로 보이는 실제 현실 도시 풍경 (사진 1 삽입 또는 고해상도 폴백) -->
          <g clip-path="url(#inner-reality-clip)">
            <image id="reality-photo-img" x="0" y="0" width="120" height="76" preserveAspectRatio="xMidYMid slice" href=""/>
          </g>

          <!-- 3. 찢어진 안쪽 그림자 (깊이감) -->
          <path d="
            M 11,37 L 18,34 L 25,28 L 32,31 L 39,24 L 46,27 L 54,19 L 62,22 L 70,17 L 78,21 L 86,15 L 95,20 L 104,15 L 110,23
          " fill="none" stroke="rgba(0,0,0,0.55)" stroke-width="2"/>
        </svg>
      </div>

      <!-- 스테이지 통과 축하 배너 -->
      <div id="clear-banner">
        <h2 id="clear-title">STAGE CLEAR!<br>CONGRATULATIONS!</h2>
        <p id="clear-sub">&gt;&gt; NEXT STAGE</p>
      </div>

      <!-- 발랄한 플래시 게임풍 타이틀 화면 (사진 3 적용) -->
      <div id="title-screen">
        <!-- 첨부된 타이틀2222.jpg가 있을 경우 전체 배경으로 표시 -->
        <img id="title-photo-bg" src="" alt="Map-Pup's Quest Title"/>

        <!-- 벡터 폴백 배경 (사진 3과 동일한 폴카닷 + 찢어진 흰색 종이 테두리) -->
        <div id="title-vector-bg">
          <svg class="torn-paper-edge-top" viewBox="0 0 300 36" preserveAspectRatio="none">
            <path d="M0,0 L300,0 L300,26 L282,22 L265,27 L245,20 L225,25 L205,19 L185,24 L165,18 L145,23 L125,17 L105,21 L85,15 L65,20 L45,14 L25,18 L10,12 L0,15 Z" fill="#ffffff"/>
          </svg>
          <svg class="torn-paper-edge-bottom" viewBox="0 0 560 68" preserveAspectRatio="none">
            <path d="M0,12 L22,18 L45,14 L68,22 L92,19 L115,27 L140,24 L165,33 L190,29 L215,38 L242,35 L268,44 L295,41 L322,49 L350,46 L378,54 L405,50 L432,57 L460,53 L490,59 L525,55 L560,60 L560,68 L0,68 Z" fill="#ffffff"/>
          </svg>
        </div>

        <div class="sparkle" style="top: 14%; left: 58%; animation-delay: 0s;"></div>
        <div class="sparkle" style="top: 26%; left: 82%; animation-delay: 0.5s;"></div>
        <div class="sparkle" style="top: 62%; left: 18%; animation-delay: 0.9s;"></div>
        <div class="sparkle" style="top: 44%; left: 48%; animation-delay: 0.3s;"></div>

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
  const realityTearZone = document.getElementById('reality-tear-zone');
  const realityTearSvg = document.getElementById('reality-tear-svg');
  const realityPhotoImg = document.getElementById('reality-photo-img');
  const clearBanner = document.getElementById('clear-banner');
  const clearTitle = document.getElementById('clear-title');
  const clearSub = document.getElementById('clear-sub');
  const whiteoutEnding = document.getElementById('whiteout-ending');

// 1. 타이틀 배경(타이틀배경.png) 적용
  const titleBgB64 = "{title_bg_b64}";
  if (titleBgB64) {{
    const titlePhotoBg = document.getElementById('title-photo-bg');
    titlePhotoBg.src = `data:image/png;base64,${{titleBgB64}}`;
    titlePhotoBg.style.display = 'block';
    document.getElementById('title-vector-bg').style.display = 'none';
  }}

  // 2. 로고 이미지(Gemini_Generated_Image_b4j4jnb4j4jnb4j4-Photoroom.jpg) 복구
  const logoB64 = "{logo_b64}";
  if (logoB64) {{
    const logoBox = document.getElementById('vector-logo-box');
    logoBox.innerHTML = `<img src="data:image/jpeg;base64,${{logoB64}}" class="logo-img" alt="Map-Pup's Quest">`;
  }}
  // 2. 사진 1(ivana-cajina-4oHCnZx1umk-unsplash.jpg) Base64가 존재하면 균열 내부 이미지로 적용
  // 파일이 없을 경우를 대비해 동일한 사진(Unsplash 도시 교차로 항공뷰) URL을 폴백으로 연결
  const cityB64 = "{city_b64}";
  if (cityB64) {{
    realityPhotoImg.setAttribute('href', `data:image/jpeg;base64,${{cityB64}}`);
  }} else {{
    realityPhotoImg.setAttribute('href', 'https://images.unsplash.com/photo-1514924013411-cbf25faa35bb?auto=format&fit=crop&w=400&q=80');
  }}

  // 부모 Streamlit 페이지 배경색까지 함께 전환하는 헬퍼 함수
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

  // 초기 진입 시 페이지 전체를 밝고 깨끗한 흰색으로 설정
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

    // 게임 시작과 동시에 페이지 전체가 어둡게 반전됨
    setGlobalTheme(true);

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
    // Stage 4에서는 더 어둡게 숨겨져 있지만 유심히 보면 찾을 수 있음
    realityTearSvg.style.opacity = stage === 4 ? '0.26' : '0.42';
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

  // 엔딩을 보면 페이지 전체가 하얀색으로 밝아진 상태로 타이틀로 복귀
  function triggerWhiteoutEnding() {{
    whiteoutEnding.style.display = 'flex';
    void whiteoutEnding.offsetWidth;
    whiteoutEnding.style.opacity = '1';

    // 부모 페이지와 게임 전체 배경을 밝은 흰색 테마로 전환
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
    setGlobalTheme(true);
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
