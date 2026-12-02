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

crack_b64 = get_base64_image([
    "균열긴거.png",
    "균열긴거.jpg",
    "균열.png",
    "균열.jpg",
    "image_4f1908.png"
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
  @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@700&family=Press+Start+2P&family=Titan+One&display=swap');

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
    position: relative;
  }}

  /* =========================================================
     상단 레트로 윈도우 창 바 (타이틀: 컬러 버전 / 게임 시작 이후: 흑백 버전)
     ========================================================= */
  #window-frame {{
    width: 100%;
    border: 3px solid #2b2d6e;
    border-radius: 6px 6px 0 0;
    background-color: #ffffff;
    overflow: hidden;
    box-shadow: 0 10px 26px rgba(180, 70, 110, 0.18);
    transition: border-color 0.45s ease, background-color 0.45s ease, box-shadow 0.45s ease;
  }}

  body.dark-mode #window-frame {{
    border: 3px solid #ffffff;
    border-radius: 0;
    background-color: #000000;
    box-shadow: none;
  }}

  /* 컬러 버전 타이틀바 (첨부 이미지 스타일) */
  #window-titlebar {{
    width: 100%;
    height: 30px;
    background: linear-gradient(90deg, #ff9ebb 0%, #ffc8dd 55%, #fff1a8 100%);
    border-bottom: 3px solid #2b2d6e;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 8px;
    transition: background 0.45s ease, border-color 0.45s ease;
    position: relative;
    z-index: 80;
  }}

  /* 게임 시작 이후 흑백 버전 타이틀바 */
  body.dark-mode #window-titlebar {{
    background: #141414;
    border-bottom: 3px solid #ffffff;
  }}

  .win-title-left {{
    display: flex;
    align-items: center;
    gap: 6px;
    font-family: 'Fredoka', sans-serif;
    font-size: 12px;
    color: #2b2d6e;
    letter-spacing: 0.5px;
  }}

  body.dark-mode .win-title-left {{
    font-family: 'Press Start 2P', monospace;
    font-size: 9px;
    color: #ffffff;
  }}

  .win-controls {{
    display: flex;
    align-items: center;
    gap: 5px;
  }}

  .win-btn {{
    width: 20px;
    height: 18px;
    border: 2px solid #2b2d6e;
    background-color: #fff6cc;
    border-radius: 3px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    padding: 0;
    transition: background-color 0.3s ease, border-color 0.3s ease;
  }}

  .win-btn.close-btn {{
    background-color: #ff7aa2;
  }}

  .win-btn svg {{
    width: 10px;
    height: 10px;
    stroke: #2b2d6e;
    stroke-width: 2.3;
    fill: none;
  }}

  /* 게임 시작 이후 흑백 버튼 스타일 */
  body.dark-mode .win-btn {{
    border: 2px solid #ffffff;
    background-color: #000000;
    border-radius: 0;
  }}

  body.dark-mode .win-btn.close-btn {{
    background-color: #222222;
  }}

  body.dark-mode .win-btn svg {{
    stroke: #ffffff;
  }}

  body.dark-mode .win-btn:hover {{
    background-color: #ffffff;
  }}

  body.dark-mode .win-btn:hover svg {{
    stroke: #000000;
  }}

  /* 창 바 아래 실제 게임/타이틀 본문 영역 */
  #stage-area {{
    position: relative;
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 0 10px 10px 10px;
    background-color: #ffffff;
    transition: background-color 0.45s ease;
  }}

  body.menu-mode #stage-area {{
    padding: 0;
  }}

  body.dark-mode #stage-area {{
    background-color: #000000;
  }}

  body.menu-mode #hud,
  body.menu-mode #status-bar {{
    visibility: hidden;
  }}

  #hud {{
    position: relative;
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    padding: 10px 4px;
    font-size: 11px;
    letter-spacing: 1px;
    border-bottom: 3px solid #222222;
    margin-bottom: 10px;
    transition: border-color 0.45s ease, color 0.45s ease;
    z-index: 40;
  }}

  body.dark-mode #hud {{
    border-bottom-color: #ffffff;
  }}

  #stage-display, #timer-display {{
    flex-shrink: 0;
    z-index: 42;
  }}

  #phase-display {{
    text-align: center;
  }}

  #hud.horror-overflow {{
    overflow: visible !important;
  }}

  #phase-display.horror-spill {{
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    top: 8px;
    width: 280px;
    text-align: center;
    white-space: normal;
    word-break: break-all;
    overflow-wrap: break-word;
    line-height: 1.45;
    font-size: 10.5px;
    color: #a62626 !important;
    text-shadow: 1px 1px 0 #000000, -1px -1px 0 #000000, 0 2px 4px #000000;
    pointer-events: none;
    z-index: 50;
  }}

  #game-container {{
    position: relative;
    width: 100%;
    height: 448px;
    border: 3px solid #222222;
    background-color: #ffffff;
    overflow: hidden;
    transition: border-color 0.45s ease, background-color 0.45s ease;
  }}

  body.menu-mode #game-container {{
    border: none !important;
  }}

  body.dark-mode #game-container {{
    border: 3px solid #ffffff;
    background-color: #000000;
  }}

  canvas {{
    display: block;
    width: 100%;
    height: 100%;
    image-rendering: pixelated;
  }}

  /* =========================================================
     Stage 4 전용 RGB 색수차 글리치 (화면 툭툭 튕김/위치 이동 없이 RGB 채널만 어긋남)
     ========================================================= */
  #game-container.rgb-glitch-stage4 {{
    animation: rgbChromaticAberration 1.4s infinite;
  }}

  @keyframes rgbChromaticAberration {{
    0%, 100% {{
      filter:
        drop-shadow(2px 0 0 rgba(255, 0, 55, 0.72))
        drop-shadow(-2px 0 0 rgba(0, 240, 255, 0.72));
    }}
    22% {{
      filter:
        drop-shadow(4px 0 0 rgba(255, 0, 55, 0.88))
        drop-shadow(-4px 0 0 rgba(0, 240, 255, 0.88));
    }}
    24% {{
      filter:
        drop-shadow(-3px 0 0 rgba(255, 0, 55, 0.82))
        drop-shadow(3px 0 0 rgba(0, 240, 255, 0.82));
    }}
    26% {{
      filter:
        drop-shadow(1.5px 0 0 rgba(255, 0, 55, 0.65))
        drop-shadow(-1.5px 0 0 rgba(0, 240, 255, 0.65));
    }}
    63% {{
      filter:
        drop-shadow(-5px 0 0 rgba(255, 0, 60, 0.92))
        drop-shadow(5px 0 0 rgba(0, 245, 255, 0.92));
    }}
    65% {{
      filter:
        drop-shadow(4px 0 0 rgba(255, 0, 60, 0.85))
        drop-shadow(-4px 0 0 rgba(0, 245, 255, 0.85));
    }}
    67% {{
      filter:
        drop-shadow(2px 0 0 rgba(255, 0, 55, 0.7))
        drop-shadow(-2px 0 0 rgba(0, 240, 255, 0.7));
    }}
  }}

  /* Stage 4 Canvas 위 미세한 RGB 가로 색분리 스캔 밴드 (위치 튕김 없음) */
  #rgb-glitch-overlay {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none;
    z-index: 34;
    display: none;
    background: repeating-linear-gradient(
      180deg,
      rgba(255, 0, 60, 0.06) 0px,
      rgba(255, 0, 60, 0.06) 2px,
      rgba(0, 245, 255, 0.06) 2px,
      rgba(0, 245, 255, 0.06) 4px,
      transparent 4px,
      transparent 16px
    );
    mix-blend-mode: screen;
    animation: rgbColorPulse 0.9s ease-in-out infinite alternate;
  }}

  @keyframes rgbColorPulse {{
    0%   {{ opacity: 0.45; }}
    100% {{ opacity: 0.95; }}
  }}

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
     1. 타이틀 화면 (창 타이틀바 아래 전체 영역을 채움)
     ========================================================= */
  #title-screen {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background-color: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    z-index: 60;
    overflow: hidden;
    cursor: default;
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
    height: 76px;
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
    0%, 100% {{ transform: translate(-18px, -22px) rotate(-1deg); }}
    50% {{ transform: translate(-18px, -28px) rotate(1deg); }}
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
    width: 510px;
    max-width: 92%;
    height: auto;
    object-fit: contain;
    mix-blend-mode: screen;
  }}

  .flash-vector-logo {{
    font-family: 'Titan One', 'Fredoka', cursive, sans-serif;
    text-align: center;
    line-height: 0.95;
  }}
  .flash-vector-logo .top-line {{
    font-size: 54px;
    background: linear-gradient(180deg, #fff380 0%, #ff7eb3 65%, #ff4d88 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}
  .flash-vector-logo .sub-line {{
    font-size: 50px;
    background: linear-gradient(180deg, #80f5ff 0%, #3b82f6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 2.5px #2b2d6e;
    filter: drop-shadow(0 4px 0 #2b2d6e);
  }}

  #press-enter-prompt {{
    position: absolute;
    bottom: 48px;
    left: 0;
    right: 0;
    margin: 0 auto;
    width: fit-content;
    z-index: 8;
    font-family: 'Titan One', 'Fredoka', cursive, sans-serif;
    font-size: 21px;
    letter-spacing: 1.8px;
    color: #fff699;
    -webkit-text-stroke: 1.6px #2b2d6e;
    text-shadow:
      -2px -2px 0 #2b2d6e,
       2px -2px 0 #2b2d6e,
      -2px  2px 0 #2b2d6e,
       2px  2px 0 #2b2d6e,
       0px  4px 0 #2b2d6e;
    white-space: nowrap;
    pointer-events: none;
    cursor: default;
    animation: pulsePrompt 1.25s infinite ease-in-out;
  }}

  @keyframes pulsePrompt {{
    0%, 100% {{ opacity: 1; transform: scale(1); }}
    50% {{ opacity: 0.42; transform: scale(0.97); }}
  }}

  #loading-overlay {{
    display: none;
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: #000000;
    z-index: 28;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 18px;
  }}

  #loading-label {{
    font-family: 'Press Start 2P', monospace;
    font-size: 13px;
    color: #ffffff;
    letter-spacing: 2px;
  }}

  .loading-bar-frame {{
    width: 240px;
    height: 18px;
    border: 3px solid #ffffff;
    padding: 2px;
    background: #000000;
  }}

  #loading-bar-fill {{
    width: 0%;
    height: 100%;
    background: #ffffff;
    transition: width 1.15s cubic-bezier(0.25, 0.8, 0.25, 1);
  }}

  /* =========================================================
     2. 균열긴거.png 기반 정밀 밀착 균열 연출
     ========================================================= */
  #reality-full-layer {{
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 16;
    display: none;
    opacity: 0;
    transition: clip-path 0.3s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.2s ease;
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

  #crack-closed-el {{
    position: absolute;
    width: 220px;
    height: 16px;
    z-index: 17;
    pointer-events: none;
    display: none;
    object-fit: fill;
    transform-origin: center center;
    opacity: 0.22;
    filter: brightness(0.48) contrast(1.65);
    transition: opacity 0.2s ease;
  }}

  #crack-hover-edge-el {{
    position: absolute;
    width: 270px;
    height: 24px;
    z-index: 18;
    pointer-events: none;
    display: none;
    opacity: 0;
    object-fit: fill;
    transform-origin: center center;
    filter: brightness(0.95) contrast(1.45) drop-shadow(0 2px 4px rgba(0, 0, 0, 0.95));
    transition: opacity 0.2s ease;
  }}

  #reality-tear-hitbox {{
    position: absolute;
    width: 145px;
    height: 115px;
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
    font-size: 13.5px;
    line-height: 2.0;
    color: #9e9e9e;
    max-width: 500px;
    white-space: pre-line;
  }}

  #status-bar {{
    width: 100%;
    margin-top: 8px;
    padding: 2px 4px;
    font-size: 10px;
    color: #555555;
    display: flex;
    justify-content: space-between;
    transition: color 0.45s ease;
  }}

  body.dark-mode #status-bar {{
    color: #aaaaaa;
  }}

  /* =========================================================
     4. 모바일 터치 컨트롤 (방향키 + ENTER 버튼)
     ========================================================= */
  .controls-row {{
    margin-top: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 24px;
  }}

  .dpad {{
    display: grid;
    grid-template-columns: repeat(3, 46px);
    grid-template-rows: repeat(2, 46px);
    gap: 6px;
  }}

  .dpad button,
  #btn-enter {{
    background: #ffffff;
    color: #222222;
    border: 2px solid #222222;
    font-family: 'Press Start 2P', monospace;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.2s ease;
    touch-action: manipulation;
  }}

  .dpad button {{
    font-size: 13px;
  }}

  #btn-enter {{
    height: 46px;
    padding: 0 16px;
    font-size: 11px;
    letter-spacing: 1px;
    align-self: flex-end;
  }}

  body.dark-mode .dpad button,
  body.dark-mode #btn-enter {{
    background: #000000;
    color: #ffffff;
    border-color: #ffffff;
  }}

  .dpad button:active,
  #btn-enter:active {{
    background: #ff8fab;
    color: #ffffff;
  }}

  body.dark-mode .dpad button:active,
  body.dark-mode #btn-enter:active {{
    background: #ffffff;
    color: #000000;
  }}

  .dpad .up {{ grid-column: 2; grid-row: 1; }}
  .dpad .left {{ grid-column: 1; grid-row: 2; }}
  .dpad .down {{ grid-column: 2; grid-row: 2; }}
  .dpad .right {{ grid-column: 3; grid-row: 2; }}
</style>
</head>
<body class="menu-mode" tabindex="0">

  <div id="wrapper">
    <!-- 상단 창 타이틀바가 포함된 전체 윈도우 프레임 -->
    <div id="window-frame">
      <div id="window-titlebar">
        <div class="win-title-left">
          <span>🐾 Map-Pup's Quest!</span>
        </div>
        <div class="win-controls">
          <!-- 최소화 버튼 -->
          <button type="button" class="win-btn" title="Minimize" tabindex="-1">
            <svg viewBox="0 0 12 12"><line x1="2" y1="9" x2="10" y2="9"/></svg>
          </button>
          <!-- 최대화 버튼 -->
          <button type="button" class="win-btn" title="Maximize" tabindex="-1">
            <svg viewBox="0 0 12 12"><rect x="2" y="2" width="8" height="8"/></svg>
          </button>
          <!-- 닫기/리셋 버튼 -->
          <button type="button" class="win-btn close-btn" id="win-close-btn" title="Reset Stage" tabindex="-1">
            <svg viewBox="0 0 12 12"><line x1="2.5" y1="2.5" x2="9.5" y2="9.5"/><line x1="9.5" y1="2.5" x2="2.5" y2="9.5"/></svg>
          </button>
        </div>
      </div>

      <div id="stage-area">
        <div id="hud">
          <span id="stage-display">STAGE 1/4</span>
          <span id="phase-display">READY</span>
          <span id="timer-display">TIME: --</span>
        </div>

        <div id="game-container">
          <canvas id="gameCanvas" width="534" height="442"></canvas>
          <div id="rgb-glitch-overlay"></div>
          <div class="horror-vignette" id="vignette"></div>

          <!-- 한국 위성 지도 전체 배경 레이어 -->
          <div id="reality-full-layer">
            <div id="korea-satellite-map"></div>
          </div>

          <!-- ① 평소(CLOSED) 상태의 긴 실금 (균열긴거.png) -->
          <img id="crack-closed-el" src="" alt=""/>

          <!-- ② 호버(HOVER) 상태의 균열 경계선 (균열긴거.png) -->
          <img id="crack-hover-edge-el" src="" alt=""/>

          <!-- 모서리 커서 감지 히트박스 -->
          <div id="reality-tear-hitbox"></div>

          <!-- 스테이지 통과 축하 배너 -->
          <div id="clear-banner">
            <h2 id="clear-title">STAGE CLEAR!<br>CONGRATULATIONS!</h2>
            <p id="clear-sub">&gt;&gt; NEXT STAGE</p>
          </div>

          <!-- 게임 시작 시 경쾌한 효과음을 듣기 위한 짧은 로딩 화면 -->
          <div id="loading-overlay">
            <div id="loading-label">LOADING...</div>
            <div class="loading-bar-frame">
              <div id="loading-bar-fill"></div>
            </div>
          </div>
        </div>

        <div id="status-bar">
          <span id="hint-text">STEP: 0 / 0</span>
          <span>ESC: RESET</span>
        </div>

        <!-- 타이틀 화면: 창 타이틀바 아래 HUD~상태바까지 전부 포함한 전체 영역 -->
        <div id="title-screen">
          <img id="title-photo-bg" src="" alt="Map-Pup's Quest Background"/>

          <div id="title-vector-bg">
            <svg class="torn-paper-edge-top" viewBox="0 0 300 36" preserveAspectRatio="none">
              <path d="M0,0 L300,0 L300,26 L282,22 L265,27 L245,20 L225,25 L205,19 L185,24 L165,18 L145,23 L125,17 L105,21 L85,15 L65,20 L45,14 L25,18 L10,12 L0,15 Z" fill="#ffffff"/>
            </svg>
            <svg class="torn-paper-edge-bottom" viewBox="0 0 560 76" preserveAspectRatio="none">
              <path d="M0,12 L22,18 L45,14 L68,22 L92,19 L115,27 L140,24 L165,33 L190,29 L215,38 L242,35 L268,44 L295,41 L322,49 L350,46 L378,54 L405,50 L432,57 L460,53 L490,59 L525,55 L560,60 L560,76 L0,76 Z" fill="#ffffff"/>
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
    </div>

    <div class="controls-row">
      <div class="dpad">
        <button type="button" class="up" id="btn-up">▲</button>
        <button type="button" class="left" id="btn-left">◀</button>
        <button type="button" class="down" id="btn-down">▼</button>
        <button type="button" class="right" id="btn-right">▶</button>
      </div>
      <button type="button" id="btn-enter">ENTER</button>
    </div>
  </div>

  <!-- 엔딩 화이트아웃 화면 -->
  <div id="whiteout-ending">
    <h1 style="font-family:'Titan One', sans-serif; font-size:32px; color:#ff5c93; margin-bottom:14px;">
      ★ CONGRATULATIONS! ★
    </h1>
    <p style="font-family:'Press Start 2P', monospace; font-size:11px; color:#333333; line-height:2;">
      YOU FOUND THE EXIT BEYOND THE DARK.<br>
      RETURNING TO TITLE...
    </p>
  </div>

  <!-- Stage 4 시간 초과 시 오류 종료 화면 -->
  <div id="crash-screen">
    <div id="crash-text"></div>
  </div>

<script>
(function() {{
  const canvas = document.getElementById('gameCanvas');
  const ctx = canvas.getContext('2d');
  const titleScreen = document.getElementById('title-screen');
  const loadingOverlay = document.getElementById('loading-overlay');
  const loadingBarFill = document.getElementById('loading-bar-fill');
  const hudEl = document.getElementById('hud');
  const stageDisplay = document.getElementById('stage-display');
  const phaseDisplay = document.getElementById('phase-display');
  const timerDisplay = document.getElementById('timer-display');
  const hintText = document.getElementById('hint-text');
  const vignette = document.getElementById('vignette');
  const crashScreen = document.getElementById('crash-screen');
  const crashTextEl = document.getElementById('crash-text');
  const gameContainer = document.getElementById('game-container');
  const rgbGlitchOverlay = document.getElementById('rgb-glitch-overlay');
  const realityFullLayer = document.getElementById('reality-full-layer');
  const crackClosedEl = document.getElementById('crack-closed-el');
  const crackHoverEdgeEl = document.getElementById('crack-hover-edge-el');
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

  // 3. 균열긴거.png 단일 텍스처 적용
  const crackB64 = "{crack_b64}";
  const crackSrc = crackB64
    ? `data:image/png;base64,${{crackB64}}`
    : "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 20'><path d='M0,10 Q35,3 70,12 T140,8 T210,13 T300,7' fill='none' stroke='%23ffffff' stroke-width='1.3'/></svg>";

  crackClosedEl.src = crackSrc;
  crackHoverEdgeEl.src = crackSrc;

  // =========================================================
  // 4. 한국 지도 앱 위성지도 초기화
  // =========================================================
  let leafletMap = null;
  const KOREA_MAP_COORDS = [
    {{ lat: 37.6062, lng: 127.0185, zoom: 16 }},
    {{ lat: 37.4979, lng: 127.0276, zoom: 16 }},
    {{ lat: 37.5264, lng: 126.9328, zoom: 16 }},
    {{ lat: 37.5729, lng: 126.9769, zoom: 16 }}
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
  // 5. 균열긴거.png 좌표와 clip-path 경계선 매핑
  // =========================================================
  const TEAR_CORNERS = {{
    1: {{
      hitbox:    {{ top: '0px', right: '0px', left: 'auto', bottom: 'auto' }},
      closedPos: {{ left: '372px', top: '42px', width: '190px', transform: 'rotate(39deg)' }},
      hoverPos:  {{ left: '334px', top: '53px', width: '240px', transform: 'rotate(39.1deg)' }},
      hoverClip: 'polygon(71% 0%, 100% 0%, 100% 28.8%, 92% 22%, 85% 15%, 78% 8%)',
      peeledClip:'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }},
    2: {{
      hitbox:    {{ bottom: '0px', left: '0px', top: 'auto', right: 'auto' }},
      closedPos: {{ left: '-28px', top: '382px', width: '190px', transform: 'rotate(39deg)' }},
      hoverPos:  {{ left: '-40px', top: '362px', width: '240px', transform: 'rotate(39.1deg)' }},
      hoverClip: 'polygon(0% 71.2%, 8% 78%, 15% 85%, 22% 92%, 29% 100%, 0% 100%)',
      peeledClip:'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }},
    3: {{
      hitbox:    {{ top: '0px', left: '0px', right: 'auto', bottom: 'auto' }},
      closedPos: {{ left: '-28px', top: '42px', width: '190px', transform: 'rotate(-39deg)' }},
      hoverPos:  {{ left: '-40px', top: '53px', width: '240px', transform: 'rotate(-39.1deg)' }},
      hoverClip: 'polygon(0% 0%, 29% 0%, 22% 8%, 15% 15%, 8% 22%, 0% 28.8%)',
      peeledClip:'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }},
    4: {{
      hitbox:    {{ bottom: '0px', right: '0px', top: 'auto', left: 'auto' }},
      closedPos: {{ left: '372px', top: '382px', width: '190px', transform: 'rotate(-39deg)' }},
      hoverPos:  {{ left: '334px', top: '362px', width: '240px', transform: 'rotate(-39.1deg)' }},
      hoverClip: 'polygon(78% 92%, 85% 85%, 92% 78%, 100% 71.2%, 100% 100%, 71% 100%)',
      peeledClip:'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)'
    }}
  }};

  let isTearPeeled = false;

  function setTearVisualState(stage, state) {{
    const data = TEAR_CORNERS[stage] || TEAR_CORNERS[1];
    if (state === 'CLOSED') {{
      realityFullLayer.style.opacity = '0';
      crackHoverEdgeEl.style.opacity = '0';
      crackClosedEl.style.display = 'block';
      crackClosedEl.style.opacity = stage === 4 ? '0.14' : '0.24';
    }} else if (state === 'HOVER') {{
      if (leafletMap) leafletMap.invalidateSize();
      crackClosedEl.style.opacity = '0';
      realityFullLayer.style.clipPath = data.hoverClip;
      realityFullLayer.style.opacity = '1';
      crackHoverEdgeEl.style.display = 'block';
      crackHoverEdgeEl.style.opacity = '0.96';
    }} else if (state === 'PEELED') {{
      if (leafletMap) leafletMap.invalidateSize();
      crackClosedEl.style.opacity = '0';
      crackHoverEdgeEl.style.opacity = '0';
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

    crackClosedEl.style.left = data.closedPos.left;
    crackClosedEl.style.top = data.closedPos.top;
    crackClosedEl.style.width = data.closedPos.width;
    crackClosedEl.style.transform = data.closedPos.transform;

    crackHoverEdgeEl.style.left = data.hoverPos.left;
    crackHoverEdgeEl.style.top = data.hoverPos.top;
    crackHoverEdgeEl.style.width = data.hoverPos.width;
    crackHoverEdgeEl.style.transform = data.hoverPos.transform;

    realityFullLayer.style.display = 'block';
    crackHoverEdgeEl.style.display = 'block';
    realityTearHitbox.style.display = 'block';

    initKoreaSatelliteMap(stage);
    setTearVisualState(stage, 'CLOSED');
  }}

  function hideRealityTear() {{
    realityFullLayer.style.display = 'none';
    crackClosedEl.style.display = 'none';
    crackHoverEdgeEl.style.display = 'none';
    realityTearHitbox.style.display = 'none';
  }}

  realityTearHitbox.addEventListener('mouseenter', () => {{
    if (!isTearPeeled && (gameState === 'REVEAL' || gameState === 'PLAY')) {{
      playDryClickPulse(150, 0.22);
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
      stopHorrorTyping();
      stopDryHorrorBGM();

      playTone(190, 0.09, 'sawtooth', 0.16);
      setTimeout(() => playTone(660, 0.14, 'sine', 0.18), 90);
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
  // 6. 오디오 엔진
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

  function playTone(freq, duration, type = 'square', vol = 0.14) {{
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

  function playCheerfulStartSound() {{
    try {{
      if (!audioCtx) return;
      const now = audioCtx.currentTime;

      const sweepNotes = [523.25, 659.25, 783.99, 987.77, 1174.66, 1318.51, 1567.98];
      sweepNotes.forEach((freq, i) => {{
        const start = now + i * 0.036;
        const dur = i === sweepNotes.length - 1 ? 0.55 : 0.14;

        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, start);

        gain.gain.setValueAtTime(0.001, start);
        gain.gain.linearRampToValueAtTime(0.18, start + 0.012);
        gain.gain.exponentialRampToValueAtTime(0.0008, start + dur);

        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start(start);
        osc.stop(start + dur + 0.02);
      }});

      const shimmerStart = now + (sweepNotes.length - 1) * 0.036;
      [1046.50, 1567.98, 2093.00].forEach((freq, idx) => {{
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(freq, shimmerStart);

        const peakVol = idx === 2 ? 0.10 : 0.14;
        gain.gain.setValueAtTime(0.001, shimmerStart);
        gain.gain.linearRampToValueAtTime(peakVol, shimmerStart + 0.015);
        gain.gain.exponentialRampToValueAtTime(0.0008, shimmerStart + 0.65);

        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start(shimmerStart);
        osc.stop(shimmerStart + 0.68);
      }});
    }} catch (e) {{}}
  }}

  function playDryClickPulse(pitch = 95, vol = 0.34) {{
    try {{
      if (!audioCtx) return;
      const bufferSize = Math.floor(audioCtx.sampleRate * 0.032);
      const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
      const data = buffer.getChannelData(0);
      for (let i = 0; i < bufferSize; i++) {{
        data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (bufferSize * 0.28));
      }}
      const noise = audioCtx.createBufferSource();
      noise.buffer = buffer;

      const filter = audioCtx.createBiquadFilter();
      filter.type = 'bandpass';
      filter.frequency.setValueAtTime(pitch * 10, audioCtx.currentTime);
      filter.Q.setValueAtTime(3.2, audioCtx.currentTime);

      const gain = audioCtx.createGain();
      gain.gain.setValueAtTime(vol, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.032);

      noise.connect(filter);
      filter.connect(gain);
      gain.connect(audioCtx.destination);
      noise.start();
    }} catch (e) {{}}
  }}

  function playHeavyThudCutoff() {{
    try {{
      if (!audioCtx) return;
      const now = audioCtx.currentTime;

      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(118, now);
      osc.frequency.exponentialRampToValueAtTime(26, now + 0.14);

      gain.gain.setValueAtTime(0.62, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.16);

      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now);
      osc.stop(now + 0.17);

      playDryClickPulse(72, 0.48);
    }} catch (e) {{}}
  }}

  function startDryHorrorBGM() {{
    stopDryHorrorBGM();
    try {{
      if (!audioCtx) return;

      const freqs = [55.0, 58.27, 82.41];
      freqs.forEach((f, idx) => {{
        const osc = audioCtx.createOscillator();
        const filter = audioCtx.createBiquadFilter();
        filter.type = 'lowpass';
        filter.frequency.setValueAtTime(290, audioCtx.currentTime);

        const gain = audioCtx.createGain();
        osc.type = idx === 0 ? 'sawtooth' : 'triangle';
        osc.frequency.setValueAtTime(f, audioCtx.currentTime);

        const lfo = audioCtx.createOscillator();
        const lfoGain = audioCtx.createGain();
        lfo.frequency.setValueAtTime(0.17 + idx * 0.13, audioCtx.currentTime);
        lfoGain.gain.setValueAtTime(2.8, audioCtx.currentTime);
        lfo.connect(lfoGain);
        lfoGain.connect(osc.frequency);
        lfo.start();

        gain.gain.setValueAtTime(idx === 0 ? 0.14 : 0.19, audioCtx.currentTime);
        osc.connect(filter);
        filter.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start();

        horrorBgmNodes.push({{ osc, lfo, gain }});
      }});

      const noiseLen = audioCtx.sampleRate * 2;
      const noiseBuf = audioCtx.createBuffer(1, noiseLen, audioCtx.sampleRate);
      const output = noiseBuf.getChannelData(0);
      for (let i = 0; i < noiseLen; i++) {{
        output[i] = Math.random() * 2 - 1;
      }}
      const whiteNoise = audioCtx.createBufferSource();
      whiteNoise.buffer = noiseBuf;
      whiteNoise.loop = true;

      const bandpass = audioCtx.createBiquadFilter();
      bandpass.type = 'bandpass';
      bandpass.frequency.setValueAtTime(420, audioCtx.currentTime);
      bandpass.Q.setValueAtTime(6.0, audioCtx.currentTime);

      const noiseLfo = audioCtx.createOscillator();
      const noiseLfoGain = audioCtx.createGain();
      noiseLfo.frequency.setValueAtTime(0.22, audioCtx.currentTime);
      noiseLfoGain.gain.setValueAtTime(240, audioCtx.currentTime);
      noiseLfo.connect(noiseLfoGain);
      noiseLfoGain.connect(bandpass.frequency);
      noiseLfo.start();

      const noiseGain = audioCtx.createGain();
      noiseGain.gain.setValueAtTime(0.085, audioCtx.currentTime);

      whiteNoise.connect(bandpass);
      bandpass.connect(noiseGain);
      noiseGain.connect(audioCtx.destination);
      whiteNoise.start();
      horrorBgmNodes.push({{ osc: whiteNoise, lfo: noiseLfo, gain: noiseGain }});

      const scheduleCreepyCreak = () => {{
        if (gameState === 'OFF' || gameState === 'MENU' || gameState === 'LOADING' || currentStage !== 4) return;
        const pitch = 90 + Math.random() * 220;
        playDryClickPulse(pitch, 0.24);
        if (Math.random() < 0.35) {{
          setTimeout(() => playDryClickPulse(pitch * 1.4, 0.16), 95);
        }}
        const nextDelay = 380 + Math.random() * 820;
        horrorPulseTimer = setTimeout(scheduleCreepyCreak, nextDelay);
      }};
      scheduleCreepyCreak();
    }} catch (e) {{}}
  }}

  function stopDryHorrorBGM() {{
    clearTimeout(horrorPulseTimer);
    horrorBgmNodes.forEach(node => {{
      try {{
        node.osc.stop();
        if (node.lfo) node.lfo.stop();
        node.osc.disconnect();
      }} catch (e) {{}}
    }});
    horrorBgmNodes = [];
  }}

  // =========================================================
  // 7. 스테이지 난이도 & Stage 4 타자기 누적 연출
  // =========================================================
  const STAGE_CONFIG = {{
    1: {{ grid: 5,  minSteps: 6,  revealMs: 360, timeLimit: 45, hidePlayer: false, extreme: false }},
    2: {{ grid: 6,  minSteps: 9,  revealMs: 300, timeLimit: 45, hidePlayer: false, extreme: false }},
    3: {{ grid: 7,  minSteps: 12, revealMs: 250, timeLimit: 40, hidePlayer: false, extreme: false }},
    4: {{ grid: 17, minSteps: 72, revealMs: 52,  timeLimit: 18, hidePlayer: true,  extreme: true  }}
  }};

  const HORROR_ACCUMULATE_PHRASES = [
    "find the way!",
    "Itisbehindyou.",
    "Wrong way!",
    "don't turn around.",
    "IT FOUND YOU.",
    "LOOK BEHIND YOU.",
    "NO EXIT.",
    "it hears you breathing."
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

  let horrorCharQueue = "";
  let renderedHorrorText = "";
  let horrorTypeInterval = null;
  let horrorPhraseIdx = 0;

  function enqueueHorrorMessage(customPhrase) {{
    if (currentStage !== 4) return;
    const phrase = customPhrase || HORROR_ACCUMULATE_PHRASES[horrorPhraseIdx % HORROR_ACCUMULATE_PHRASES.length];
    if (!customPhrase) horrorPhraseIdx++;
    horrorCharQueue += phrase;
  }}

  function startHorrorTyping() {{
    stopHorrorTyping();
    horrorCharQueue = "";
    renderedHorrorText = "";
    horrorPhraseIdx = 0;
    phaseDisplay.innerText = "";

    horrorTypeInterval = setInterval(() => {{
      if (gameState !== 'PLAY' || currentStage !== 4) return;
      if (horrorCharQueue.length > 0) {{
        const nextChar = horrorCharQueue[0];
        horrorCharQueue = horrorCharQueue.slice(1);
        renderedHorrorText += nextChar;
        phaseDisplay.innerText = renderedHorrorText;
        playDryClickPulse(195, 0.16);
      }}
    }}, 24);
  }}

  function stopHorrorTyping() {{
    clearInterval(horrorTypeInterval);
    horrorTypeInterval = null;
    horrorCharQueue = "";
  }}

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
    gameState = 'LOADING';
    initAudio();
    playCheerfulStartSound();

    document.body.classList.remove('menu-mode');
    setGlobalTheme(true);
    window.focus();
    document.body.focus();

    titleScreen.style.display = 'none';
    clearBanner.style.display = 'none';
    loadingBarFill.style.width = '0%';
    loadingOverlay.style.display = 'flex';

    requestAnimationFrame(() => {{
      requestAnimationFrame(() => {{
        loadingBarFill.style.width = '100%';
      }});
    }});

    setTimeout(() => {{
      loadingOverlay.style.display = 'none';
      currentStage = 1;
      setupStage(currentStage);
    }}, 1250);
  }}

  function setupStage(stage) {{
    clearInterval(timerInterval);
    clearInterval(revealInterval);
    stopHorrorTyping();
    clearBanner.style.display = 'none';

    const cfg = STAGE_CONFIG[stage];
    stageDisplay.innerText = 'STAGE ' + stage + '/4';
    stageDisplay.style.color = cfg.extreme ? '#555555' : '#ffffff';

    positionRealityTear(stage);

    // Stage 4에서만 RGB 글리치 효과 적용 (Stage 1~3은 깔끔하게 유지)
    gameContainer.classList.remove('rgb-glitch-stage4');
    if (cfg.extreme) {{
      gameContainer.classList.add('rgb-glitch-stage4');
      rgbGlitchOverlay.style.display = 'block';
      hudEl.classList.add('horror-overflow');
      phaseDisplay.classList.add('horror-spill');
      vignette.style.boxShadow = 'inset 0 0 140px 60px #000000';
      vignette.style.opacity = '1';
      gameContainer.style.borderColor = '#222222';
      startDryHorrorBGM();
    }} else {{
      rgbGlitchOverlay.style.display = 'none';
      hudEl.classList.remove('horror-overflow');
      phaseDisplay.classList.remove('horror-spill');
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
        playDryClickPulse(145, 0.22);
      }}

      if (revealedCount >= path.length) {{
        clearInterval(revealInterval);
        setTimeout(() => {{
          startPlayPhase(stage);
        }}, cfg.extreme ? 110 : 750);
      }}
    }}, cfg.revealMs);
  }}

  function startPlayPhase(stage) {{
    if (isTearPeeled) return;
    const cfg = STAGE_CONFIG[stage];
    gameState = 'PLAY';

    if (cfg.extreme) {{
      startHorrorTyping();
      enqueueHorrorMessage();
    }} else {{
      phaseDisplay.innerText = 'GO!';
      phaseDisplay.style.color = '#ffffff';
      playTone(260, 0.22, 'triangle', 0.14);
    }}

    timeLeft = cfg.timeLimit;

    timerInterval = setInterval(() => {{
      timeLeft--;
      timerDisplay.innerText = 'TIME: ' + timeLeft + 's';

      if (stage === 4) {{
        const elapsed = 18 - Math.max(0, timeLeft);
        const spread = 60 + elapsed * 7.5;
        vignette.style.boxShadow = `inset 0 0 165px ${{spread}}px #000000`;

        if (timeLeft > 0) {{
          enqueueHorrorMessage();
        }}
        if (timeLeft <= 6) {{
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
    if (gameState === 'TRANSITION' || gameState === 'OFF' || gameState === 'MENU' || gameState === 'LOADING') return;

    clearInterval(timerInterval);
    clearInterval(revealInterval);
    stopHorrorTyping();
    stopDryHorrorBGM();
    timerDisplay.style.color = '';
    hudEl.classList.remove('horror-overflow');
    phaseDisplay.classList.remove('horror-spill');
    gameContainer.classList.remove('rgb-glitch-stage4');
    rgbGlitchOverlay.style.display = 'none';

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
      document.body.classList.add('menu-mode');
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
        playDryClickPulse(165, 0.20);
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
      playDryClickPulse(60, 0.42);
      playerPos = {{ x: path[0].x, y: path[0].y }};
      playerStepIndex = 0;
      enqueueHorrorMessage("Wrong way!");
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
    stopHorrorTyping();
    stopDryHorrorBGM();
    hideRealityTear();
    gameContainer.classList.remove('rgb-glitch-stage4');
    rgbGlitchOverlay.style.display = 'none';

    playHeavyThudCutoff();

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

    crashTextEl.textContent = errorLines.join("\\n");
    crashScreen.style.display = "flex";

    setTimeout(() => {{
      if (audioCtx) {{
        try {{ audioCtx.close(); }} catch (e) {{}}
      }}
    }}, 450);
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

  // Stage 4 전용 순수 RGB 색수차 패스 (좌표를 툭툭 튕기지 않고 R/C 잔상만 겹침)
  function applyStage4RgbGlitchPass(isExtreme) {{
    if (!isExtreme) return;

    const offset = 2.5 + Math.sin(performance.now() * 0.015) * 1.8;
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';

    // Red 채널 잔상
    ctx.fillStyle = 'rgba(255, 0, 55, 0.22)';
    if (gameState === 'REVEAL' && revealedCount > 0) {{
      const cfg = STAGE_CONFIG[4];
      const cellW = canvas.width / cfg.grid;
      const cellH = canvas.height / cfg.grid;
      ctx.strokeStyle = 'rgba(255, 0, 55, 0.55)';
      ctx.lineWidth = 2;
      ctx.beginPath();
      for (let i = 0; i < revealedCount; i++) {{
        const px = path[i].x * cellW + cellW / 2 + offset;
        const py = path[i].y * cellH + cellH / 2;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }}
      ctx.stroke();

      // Cyan 채널 잔상
      ctx.strokeStyle = 'rgba(0, 245, 255, 0.55)';
      ctx.beginPath();
      for (let i = 0; i < revealedCount; i++) {{
        const px = path[i].x * cellW + cellW / 2 - offset;
        const py = path[i].y * cellH + cellH / 2;
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }}
      ctx.stroke();
    }}

    ctx.restore();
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

    if (gameState === 'OFF' || gameState === 'LOADING') {{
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

    applyStage4RgbGlitchPass(cfg.extreme);

    requestAnimationFrame(render);
  }}

  function claimKeyboardFocus() {{
    try {{
      window.focus();
      if (document.body) document.body.focus();
    }} catch (e) {{}}
  }}

  function handleGlobalKeydown(e) {{
    if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', ' '].includes(e.key)) {{
      e.preventDefault();
    }}
    if (gameState === 'MENU' && (e.key === 'Enter' || e.key === ' ')) {{
      e.preventDefault();
      startGame();
      return;
    }}
    switch (e.key) {{
      case 'ArrowUp': case 'w': case 'W': handleMove(0, -1); break;
      case 'ArrowDown': case 's': case 'S': handleMove(0, 1); break;
      case 'ArrowLeft': case 'a': case 'A': handleMove(-1, 0); break;
      case 'ArrowRight': case 'd': case 'D': handleMove(1, 0); break;
      case 'Escape':
        if (gameState !== 'MENU' && gameState !== 'OFF' && gameState !== 'LOADING') {{
          setupStage(currentStage);
        }}
        break;
    }}
  }}

  window.addEventListener('load', claimKeyboardFocus);
  setTimeout(claimKeyboardFocus, 150);
  setTimeout(claimKeyboardFocus, 500);

  document.getElementById('btn-up').addEventListener('click', () => handleMove(0, -1));
  document.getElementById('btn-down').addEventListener('click', () => handleMove(0, 1));
  document.getElementById('btn-left').addEventListener('click', () => handleMove(-1, 0));
  document.getElementById('btn-right').addEventListener('click', () => handleMove(1, 0));
  document.getElementById('btn-enter').addEventListener('click', () => {{
    if (gameState === 'MENU') {{
      startGame();
    }}
  }});
  document.getElementById('win-close-btn').addEventListener('click', () => {{
    if (gameState !== 'MENU' && gameState !== 'OFF' && gameState !== 'LOADING') {{
      setupStage(currentStage);
    }}
  }});
  document.body.addEventListener('click', claimKeyboardFocus);

  window.addEventListener('keydown', handleGlobalKeydown);

  try {{
    if (window.parent && window.parent !== window) {{
      if (window.parent.__mapPupKeyHandler) {{
        window.parent.removeEventListener('keydown', window.parent.__mapPupKeyHandler);
      }}
      window.parent.__mapPupKeyHandler = handleGlobalKeydown;
      window.parent.addEventListener('keydown', handleGlobalKeydown);
    }}
  }} catch (e) {{}}

  requestAnimationFrame(render);
}})();
</script>
</body>
</html>
"""

components.html(game_html, height=690, scrolling=False)
