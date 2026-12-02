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

# 만약 직접 넣은 한국 항공샷 파일이 있으면 우선 사용하고, 없으면 내장된 한국 도심 항공 사진 URL 자동 사용
custom_korea_b64 = get_base64_image([
    "korea_aerial.jpg",
    "korea_aerial.png",
    "한국항공샷.jpg",
    "한국항공샷.png"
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
     1. 발랄한 플래시 게임풍 타이틀 화면 (로고 2배 확대)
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
    position: relative;
    z-index: 5;
    align-self: flex-start;
    margin: 4px 0 0 8px;
    animation: floatLogo 2.6s infinite ease-in-out;
    filter: drop-shadow(0 6px 12px rgba(180, 60, 100, 0.28));
    pointer-events: none;
  }}

  /* 기존 대비 2배 크기로 대폭 확대한 로고 */
  .logo-img {{
    width: 470px;
    max-height: 315px;
    object-fit: contain;
    mix-blend-mode: screen;
    border-radius: 16px;
  }}

  .flash-vector-logo {{
    font-family: 'Fredoka One', cursive, sans-serif;
    text-align: left;
    line-height: 0.92;
    margin: 14px 0 0 14px;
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
     2. 스케치 그대로의 3단계 현실 균열 연출 (① 실금 → ② 열림 → ③ 전체 벗겨짐)
     ========================================================= */
  /* 화면 전체 크기로 고정된 현실 한국 항공 사진 레이어 */
  #reality-full-layer {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 16;
    display: none;
    /* ① 기본 화면 상태: 모서리 구석에 아주 얇고 거친 지그재그 실금만 열려 있음 */
    clip-path: polygon(
      76% 0%, 81% 5%, 85% 3%, 89% 9%, 94% 8%, 97% 14%, 100% 17%,
      100% 21%, 94% 17%, 91% 12%, 86% 11%, 82% 7%, 77% 5%, 73% 0%
    );
    transition: clip-path 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    pointer-events: none;
  }}

  /* 구석 클릭/호버 감지를 위한 히트박스 */
  #reality-tear-hitbox {{
    position: absolute;
    width: 145px;
    height: 115px;
    cursor: pointer;
    z-index: 19;
    display: none;
  }}

  /* 실제 한국 도심 항공 사진 */
  #reality-city-photo {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    object-fit: cover;
  }}

  /* 찢어진 종이의 거친 하얀 단면 테두리 & 그림자 */
  #torn-paper-rim {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 17;
    pointer-events: none;
    display: none;
  }}

  /* 찢어진 종이 사진(찢ㅇ겨진거.jpg) 텍스처 오버레이 */
  #real-paper-texture {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    object-fit: cover;
    mix-blend-mode: screen;
    opacity: 0.55;
    pointer-events: none;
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

      <!-- ①~③ 현실 균열 & 한국 항공 사진 전체 레이어 -->
      <div id="reality-full-layer">
        <img id="reality-city-photo" src="" alt="Korea City Aerial"/>
        <img id="real-paper-texture" src="" alt=""/>
      </div>

      <!-- 거친 종이 찢어진 단면 SVG 테두리 (① 실금 / ② 열림 / ③ 벗겨짐 상태 연동) -->
      <svg id="torn-paper-rim" viewBox="0 0 560 460" preserveAspectRatio="none">
        <defs>
          <filter id="tear-shadow" x="-10%" y="-10%" width="120%" height="120%">
            <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#000000" flood-opacity="0.85"/>
          </filter>
        </defs>
        <path id="torn-rim-path-1" d="" fill="none" stroke="#e2e8f0" stroke-width="3.5" stroke-linejoin="round" filter="url(#tear-shadow)"/>
        <path id="torn-rim-path-2" d="" fill="none" stroke="#cbd5e1" stroke-width="2.5" stroke-linejoin="round" filter="url(#tear-shadow)"/>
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

        <div class="sparkle" style="top: 14%; left: 68%; animation-delay: 0s;"></div>
        <div class="sparkle" style="top: 26%; left: 86%; animation-delay: 0.5s;"></div>
        <div class="sparkle" style="top: 66%; left: 16%; animation-delay: 0.9s;"></div>
        <div class="sparkle" style="top: 44%; left: 58%; animation-delay: 0.3s;"></div>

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
  const realityCityPhoto = document.getElementById('reality-city-photo');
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

  // 4. 국내(한국 서울 도심/한강/교차로) 실제 항공 사진 URL 목록 (외부에서 자동 로드)
  const customKoreaB64 = "{custom_korea_b64}";
  const KOREA_AERIAL_PHOTOS = [
    "https://images.unsplash.com/photo-1538485399081-7191377e8241?auto=format&fit=crop&w=900&q=85", // 서울 도심 고층 빌딩·도로 항공뷰
    "https://images.unsplash.com/photo-1517154421773-0529f29ea451?auto=format&fit=crop&w=900&q=85", // 서울 한강·교량·아파트 단지 항공뷰
    "https://images.unsplash.com/photo-1548115184-bc6544d06a58?auto=format&fit=crop&w=900&q=85", // 서울 도심 야경·도로망 항공뷰
    "https://images.unsplash.com/photo-1601621915196-2621bfb0cd6e?auto=format&fit=crop&w=900&q=85"  // 한국 도심 교차로·고속도로 항공샷
  ];

  // =========================================================
  // 스케치 그대로의 3단계 모서리 균열 데이터 (① 실금 → ② 열림 → ③ 전체 벗겨짐)
  // =========================================================
  const TEAR_CORNERS = {{
    // Stage 1: 우측 상단 모서리 (스케치와 동일한 위치!)
    1: {{
      hitbox: {{ top: '0px', right: '0px', left: 'auto', bottom: 'auto' }},
      // ① 기본 화면: 우측 상단 모서리에 종이가 찢어진 지그재그 실금
      closedClip: 'polygon(74% 0%, 79% 5%, 83% 3%, 88% 9%, 92% 7%, 96% 14%, 100% 18%, 100% 21%, 94% 16%, 90% 11%, 85% 10%, 81% 6%, 76% 4%, 71% 0%)',
      closedRim1: 'M 414,0 L 442,23 L 465,14 L 493,41 L 515,32 L 538,64 L 560,83',
      closedRim2: 'M 398,0 L 426,18 L 454,28 L 476,46 L 504,51 L 526,74 L 560,97',
      // ② 커서를 갖다 대면: 균열이 넓게 벌어지며 도시 항공 사진의 일부분이 보임
      hoverClip: 'polygon(64% 0%, 70% 8%, 76% 6%, 81% 15%, 87% 13%, 92% 23%, 97% 22%, 100% 30%, 100% 37%, 92% 33%, 86% 35%, 80% 27%, 74% 28%, 68% 19%, 62% 17%, 58% 7%, 54% 0%)',
      hoverRim1: 'M 358,0 L 392,37 L 426,28 L 454,69 L 487,60 L 515,106 L 543,101 L 560,138',
      hoverRim2: 'M 302,0 L 325,32 L 347,78 L 381,87 L 414,129 L 448,124 L 482,161 L 515,152 L 560,170',
      // ③ 클릭하면: 찢어진 종이가 대각선 전체로 벗겨지면서 도시 사진 전체가 드러남
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 100%, 4% 100%, 2% 96%, 0% 93%)',
      peeledRim1: 'M 0,428 L 11,442 L 22,460',
      peeledRim2: ''
    }},
    // Stage 2: 좌측 하단 모서리
    2: {{
      hitbox: {{ bottom: '0px', left: '0px', top: 'auto', right: 'auto' }},
      closedClip: 'polygon(0% 79%, 5% 83%, 9% 88%, 15% 91%, 19% 96%, 25% 100%, 21% 100%, 16% 97%, 11% 92%, 6% 89%, 2% 84%, 0% 82%)',
      closedRim1: 'M 0,363 L 28,382 L 50,405 L 84,419 L 106,442 L 140,460',
      closedRim2: 'M 0,377 L 11,386 L 34,409 L 62,423 L 90,446 L 118,460',
      hoverClip: 'polygon(0% 64%, 7% 68%, 11% 75%, 18% 77%, 22% 85%, 30% 88%, 35% 95%, 42% 100%, 33% 100%, 26% 95%, 20% 94%, 14% 87%, 8% 85%, 3% 77%, 0% 74%)',
      hoverRim1: 'M 0,294 L 39,313 L 62,345 L 101,354 L 123,391 L 168,405 L 196,437 L 235,460',
      hoverRim2: 'M 0,340 L 17,354 L 45,391 L 78,400 L 112,432 L 146,437 L 185,460',
      peeledClip: 'polygon(0% 0%, 96% 0%, 98% 4%, 100% 7%, 100% 100%, 0% 100%)',
      peeledRim1: 'M 538,0 L 549,18 L 560,32',
      peeledRim2: ''
    }},
    // Stage 3: 좌측 상단 모서리
    3: {{
      hitbox: {{ top: '0px', left: '0px', right: 'auto', bottom: 'auto' }},
      closedClip: 'polygon(0% 18%, 5% 14%, 9% 9%, 15% 7%, 20% 3%, 26% 0%, 29% 0%, 23% 5%, 18% 9%, 12% 11%, 7% 16%, 0% 21%)',
      closedRim1: 'M 0,83 L 28,64 L 50,41 L 84,32 L 112,14 L 146,0',
      closedRim2: 'M 0,97 L 39,74 L 67,51 L 101,41 L 129,23 L 162,0',
      hoverClip: 'polygon(0% 32%, 6% 26%, 12% 25%, 17% 17%, 24% 15%, 29% 7%, 36% 5%, 42% 0%, 48% 0%, 43% 9%, 36% 14%, 31% 22%, 23% 25%, 18% 33%, 10% 35%, 4% 41%, 0% 43%)',
      hoverRim1: 'M 0,147 L 34,120 L 67,115 L 95,78 L 134,69 L 162,32 L 202,23 L 235,0',
      hoverRim2: 'M 0,198 L 22,189 L 56,161 L 101,152 L 129,115 L 174,101 L 202,64 L 241,41 L 269,0',
      peeledClip: 'polygon(0% 0%, 100% 0%, 100% 93%, 97% 96%, 95% 100%, 0% 100%)',
      peeledRim1: 'M 560,428 L 543,442 L 532,460',
      peeledRim2: ''
    }},
    // Stage 4: 우측 하단 모서리 (어둠 속에 숨겨진 탈출 균열)
    4: {{
      hitbox: {{ bottom: '0px', right: '0px', top: 'auto', left: 'auto' }},
      closedClip: 'polygon(75% 100%, 80% 95%, 85% 93%, 90% 88%, 95% 85%, 100% 80%, 100% 83%, 96% 88%, 91% 91%, 86% 95%, 81% 97%, 78% 100%)',
      closedRim1: 'M 420,460 L 448,437 L 476,428 L 504,405 L 532,391 L 560,368',
      closedRim2: 'M 437,460 L 454,446 L 482,437 L 510,419 L 538,405 L 560,382',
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
      realityFullLayer.style.clipPath = data.closedClip;
      tornRimPath1.setAttribute('d', data.closedRim1);
      tornRimPath2.setAttribute('d', data.closedRim2);
      realityFullLayer.style.opacity = stage === 4 ? '0.45' : '0.75';
      tornPaperRim.style.opacity = stage === 4 ? '0.35' : '0.65';
    }} else if (state === 'HOVER') {{
      realityFullLayer.style.clipPath = data.hoverClip;
      tornRimPath1.setAttribute('d', data.hoverRim1);
      tornRimPath2.setAttribute('d', data.hoverRim2);
      realityFullLayer.style.opacity = '1';
      tornPaperRim.style.opacity = '1';
    }} else if (state === 'PEELED') {{
      realityFullLayer.style.clipPath = data.peeledClip;
      tornRimPath1.setAttribute('d', data.peeledRim1);
      tornRimPath2.setAttribute('d', data.peeledRim2);
      realityFullLayer.style.opacity = '1';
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

    if (customKoreaB64) {{
      realityCityPhoto.src = `data:image/jpeg;base64,${{customKoreaB64}}`;
    }} else {{
      realityCityPhoto.src = KOREA_AERIAL_PHOTOS[(stage - 1) % KOREA_AERIAL_PHOTOS.length];
    }}

    realityFullLayer.style.display = 'block';
    tornPaperRim.style.display = 'block';
    realityTearHitbox.style.display = 'block';
    setTearVisualState(stage, 'CLOSED');
  }}

  function hideRealityTear() {{
    realityFullLayer.style.display = 'none';
    tornPaperRim.style.display = 'none';
    realityTearHitbox.style.display = 'none';
  }}

  // ② 커서를 갖다 대면 균열이 열리며 한국 항공 사진의 일부분이 보임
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

  // ③ 커서로 누르면 균열이 완전히 벗겨지면서 화면 전체가 한국 도시 항공 사진으로 전환
  realityTearHitbox.addEventListener('click', (e) => {{
    e.stopPropagation();
    if (!isTearPeeled && (gameState === 'REVEAL' || gameState === 'PLAY')) {{
      isTearPeeled = true;
      realityTearHitbox.style.display = 'none';
      clearInterval(timerInterval);
      clearInterval(revealInterval);
      stopDryHorrorBGM();

      // 종이가 찢어지며 벗겨지는 효과음 + 전환
      playTone(190, 0.09, 'sawtooth', 0.14);
      setTimeout(() => playTone(660, 0.14, 'sine', 0.15), 90);
      setTearVisualState(currentStage, 'PEELED');

      // 도시 사진 전체를 감상할 수 있도록 0.9초 보여준 뒤 스테이지 클리어 배너 표시
      setTimeout(() => {{
        completeCurrentStage(true);
      }}, 900);
    }}
  }});

  // 부모 Streamlit 페이지 배경색 및 iframe 내부 테마 동시 전환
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
