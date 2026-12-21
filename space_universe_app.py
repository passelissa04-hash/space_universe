import streamlit as st
import streamlit.components.v1 as components
import random
import json
import base64

st.set_page_config(page_title="새 지구를 찾아서: 우주 창조 & 역사 탐험", page_icon="🚀", layout="wide")

def init_universe():
    bodies = [
        {
            "id": "sun_core",
            "name": "태양 (Sun)",
            "kind": "star",
            "radius": 11.0,
            "gravity": 85,
            "mass": 1000000,
            "x": 0.0, "y": 0.0, "z": 0.0,
            "vx": 0.0, "vy": 0.0, "vz": 0.0,
            "shape": "sphere",
            "atmosphere": "hydrogen",
            "atmo_thickness": 0.45,
            "stage": "main",
            "age": 35.0,
            "max_age": 120.0,
            "color": "#facc15",
            "core_color": "#ffffff",
            "mantle_color": "#fb923c",
            "history": {
                "era": "냉전 시대 ~ 현대",
                "craft": "헬리오스 1·2호 (미국·서독, 1974/1976) & 파커 태양 탐사선 (2018)",
                "fate": "헬리오스 1·2호는 태양 가까이에서 엄청난 속도를 기록한 뒤 1980년대 초 통신이 두절되어 현재도 태양 주위를 도는 침묵의 위성으로 남아 있습니다. 파커 탐사선은 지금도 태양 코로나를 스치며 인류 최고 속도를 갱신 중입니다.",
            },
        },
        {
            "id": "mercury_01",
            "name": "수성 (Mercury)",
            "kind": "planet",
            "radius": 3.4,
            "gravity": 28,
            "mass": 2000,
            "x": 24.0, "y": 0.0, "z": -14.0,
            "vx": 0.06, "vy": 0.0, "vz": 0.38,
            "shape": "rocky",
            "atmosphere": "none",
            "atmo_thickness": 0.0,
            "stage": "main",
            "age": 30.0,
            "max_age": 140.0,
            "color": "#94a3b8",
            "core_color": "#cbd5e1",
            "mantle_color": "#64748b",
            "history": {
                "era": "냉전 시대 (1973~1975)",
                "craft": "매리너 10호 (Mariner 10, 미국 NASA)",
                "fate": "금성의 중력을 이용한 인류 최초의 본격적인 스윙바이(중력 도움)로 수성에 3차례 접근해 표면의 절반 가까이를 촬영했습니다. 자세 제어용 가스가 고갈된 1975년 임무를 종료하고 현재도 태양 주위를 떠돌고 있습니다.",
            },
        },
        {
            "id": "earth_01",
            "name": "지구 (Earth)",
            "kind": "planet",
            "radius": 5.5,
            "gravity": 45,
            "mass": 5000,
            "x": 48.0, "y": 0.0, "z": 12.0,
            "vx": 0.0, "vy": 0.0, "vz": 0.42,
            "shape": "sphere",
            "atmosphere": "nitrogen_oxygen",
            "atmo_thickness": 0.65,
            "stage": "main",
            "age": 20.0,
            "max_age": 140.0,
            "color": "#38bdf8",
            "core_color": "#fde047",
            "mantle_color": "#ea580c",
            "history": {
                "era": "냉전 시대 (1957~1970년대)",
                "craft": "스푸트니크 1호 (소련, 1957) & 아폴로 11호 (미국, 1969)",
                "fate": "인류 최초의 인공위성 스푸트니크 1호는 92일간 궤도를 돌다 1958년 1월 지구 대기권에 재진입하며 불타 소멸했습니다. 이후 아폴로 11호가 인류를 달에 착륙시키며 우주 시대의 정점을 찍었습니다.",
            },
        },
        {
            "id": "mars_01",
            "name": "화성 (Mars)",
            "kind": "planet",
            "radius": 4.2,
            "gravity": 34,
            "mass": 3200,
            "x": 76.0, "y": -3.0, "z": -28.0,
            "vx": -0.18, "vy": 0.0, "vz": 0.30,
            "shape": "sphere",
            "atmosphere": "co2",
            "atmo_thickness": 0.35,
            "stage": "main",
            "age": 25.0,
            "max_age": 140.0,
            "color": "#ef4444",
            "core_color": "#fca5a5",
            "mantle_color": "#b91c1c",
            "history": {
                "era": "냉전 시대 (1971 / 1976)",
                "craft": "마스 3호 (소련) & 바이킹 1·2호 (미국)",
                "fate": "마스 3호는 인류 최초로 화성 표면에 연착륙했지만 단 20초 만에 모래폭풍 등의 영향으로 통신이 끊겼습니다. 미국의 바이킹 1호는 6년 넘게 화성 기상 데이터를 보낸 뒤 1982년 배터리 노후화로 침묵했습니다.",
            },
        },
        {
            "id": "jupiter_01",
            "name": "목성 (Jupiter)",
            "kind": "planet",
            "radius": 9.2,
            "gravity": 78,
            "mass": 42000,
            "x": -62.0, "y": 8.0, "z": -38.0,
            "vx": 0.25, "vy": 0.0, "vz": -0.28,
            "shape": "ringed",
            "atmosphere": "hydrogen",
            "atmo_thickness": 0.72,
            "stage": "main",
            "age": 28.0,
            "max_age": 150.0,
            "color": "#f59e0b",
            "core_color": "#fef3c7",
            "mantle_color": "#d97706",
            "history": {
                "era": "냉전 시대 (1973~1979)",
                "craft": "파이어니어 10호 & 보이저 1·2호 (미국)",
                "fate": "파이어니어 10호는 인류 최초로 소행성대를 넘어 목성을 근접 촬영한 뒤 태양계 밖으로 향했고, 2003년 마지막 미약한 신호를 보낸 뒤 연락이 두절됐습니다. 보이저 1호는 목성 스윙바이로 가속해 현재 성간 우주를 비행 중입니다.",
            },
        },
        {
            "id": "perseids_01",
            "name": "페르세우스자리 유성우 (109P/스위프트-터틀)",
            "kind": "planet",
            "radius": 3.0,
            "gravity": 18,
            "mass": 900,
            "x": -22.0, "y": 24.0, "z": 58.0,
            "vx": 0.42, "vy": -0.05, "vz": -0.22,
            "shape": "rocky",
            "atmosphere": "nitrogen_oxygen",
            "atmo_thickness": 0.85,
            "stage": "main",
            "age": 15.0,
            "max_age": 140.0,
            "color": "#7dd3fc",
            "core_color": "#ffffff",
            "mantle_color": "#38bdf8",
            "history": {
                "era": "1862년 발견 ~ 현대 관측",
                "craft": "지상 관측망 & 유성체 추적 레이더",
                "fate": "매년 8월 지구가 스위프트-터틀 혜성이 남긴 먼지 띠를 통과할 때 불타오르며 장관을 이룹니다. 작은 파편들은 지구 대기층과 마찰해 지상까지 닿지 못하고 빛의 줄기로 생을 마감합니다.",
            },
        },
        {
            "id": "andromeda_01",
            "name": "안드로메다 은하 (M31)",
            "kind": "star",
            "radius": 13.5,
            "gravity": 95,
            "mass": 2000000,
            "x": 145.0, "y": 28.0, "z": -135.0,
            "vx": -0.05, "vy": 0.0, "vz": 0.04,
            "shape": "ringed",
            "atmosphere": "methane",
            "atmo_thickness": 0.8,
            "stage": "main",
            "age": 18.0,
            "max_age": 180.0,
            "color": "#c084fc",
            "core_color": "#f5d0fe",
            "mantle_color": "#7e22ce",
            "history": {
                "era": "1924년 ~ 현대 우주 망원경 시대",
                "craft": "에드윈 허블의 100인치 망원경 & 허블·제임스 웹 우주망원경",
                "fate": "아직 인류의 어떤 물리적 우주선도 도달하지 못했습니다(약 250만 광년 거리). 다만 빛의 관측을 통해 약 45억 년 뒤 우리 은하와 충돌·병합할 것이라는 미래가 밝혀졌습니다.",
            },
        },
    ]

    bg_stars = [
        [
            round(random.uniform(-450, 450), 1),
            round(random.uniform(-450, 450), 1),
            round(random.uniform(-450, 450), 1),
        ]
        for _ in range(1800)
    ]
    return bodies, bg_stars

if "bodies" not in st.session_state:
    bodies, bg_stars = init_universe()
    st.session_state.bodies = bodies
    st.session_state.bg_stars = bg_stars
    st.session_state.target_id = "earth_01"

# 사이드바
with st.sidebar:
    st.title("🪐 천체 창조소")

    with st.expander("✨ 새 별 / 행성 만들기", expanded=False):
        name = st.text_input("천체 이름", value=f"코스모스-{random.randint(10, 99)}")
        kind = st.radio("천체 종류", ["행성 (Planet)", "별 (Star)"], horizontal=True)
        radius = st.slider("크기 (반경)", 2.5, 16.0, 6.0, 0.5)
        gravity = st.slider("중력 크기 (스윙바이 강도)", 5, 100, 50, 5)
        col1, col2, col3 = st.columns(3)
        px = col1.number_input("X 위치", value=random.randint(-90, 90))
        py = col2.number_input("Y 위치", value=random.randint(-20, 20))
        pz = col3.number_input("Z 위치", value=random.randint(-90, 90))

        shape_map = {
            "구형": "sphere",
            "타원형": "ellipsoid",
            "고리형": "ringed",
            "울퉁불퉁형": "rocky",
        }
        shape_label = st.selectbox("모양", list(shape_map.keys()))

        atmo_map = {
            "없음": "none",
            "질소·산소 (푸른 대기)": "nitrogen_oxygen",
            "메탄 (보라/청록 대기)": "methane",
            "이산화탄소 (주황 대기)": "co2",
            "수소·헬륨 (황금빛 대기)": "hydrogen",
        }
        atmo_label = st.selectbox("대기 종류", list(atmo_map.keys()))
        atmo_thickness = st.slider("대기 두께", 0.0, 1.0, 0.6 if atmo_map[atmo_label] != "none" else 0.0, 0.05)

        if st.button("🌠 성운에서 천체 생성하기", type="primary", use_container_width=True):
            is_star = "별" in kind
            body_color = random.choice(["#fef08a", "#fb923c", "#60a5fa", "#f87171"]) if is_star else random.choice(["#34d399", "#38bdf8", "#f472b6", "#fbbf24", "#c084fc"])
            new_body = {
                "id": f"body_{random.randint(1000, 99999)}",
                "name": name,
                "kind": "star" if is_star else "planet",
                "radius": float(radius),
                "gravity": int(gravity),
                "mass": int(gravity * 200 if not is_star else gravity * 8000),
                "x": float(px), "y": float(py), "z": float(pz),
                "vx": round(random.uniform(-0.35, 0.35), 3),
                "vy": round(random.uniform(-0.04, 0.04), 3),
                "vz": round(random.uniform(-0.35, 0.35), 3),
                "shape": shape_map[shape_label],
                "atmosphere": atmo_map[atmo_label],
                "atmo_thickness": float(atmo_thickness),
                "stage": "nebula",
                "age": 0.0,
                "max_age": 90.0 if is_star else 150.0,
                "color": body_color,
                "core_color": "#ffffff" if is_star else "#facc15",
                "mantle_color": "#fb923c" if is_star else "#b45309",
                "history": None,
            }
            st.session_state.bodies.append(new_body)
            st.session_state.target_id = new_body["id"]
            st.success(f"'{name}'이(가) 성운 상태로 탄생했습니다!")
            st.rerun()

    st.divider()
    st.subheader("🔭 천체 찾기 & 역사 탐험")
    names = {b["name"]: b["id"] for b in st.session_state.bodies}
    selected_name = st.selectbox("이동할 천체 선택", list(names.keys()), index=0)
    st.session_state.target_id = names[selected_name]

    view_mode = st.radio(
        "관찰 시점",
        ["외부 보기 (우주선)", "표면 보기 (지표면)", "단면 보기 (내부 구조)"],
    )
    ride_body = st.checkbox("🚀 선택한 천체에 올라타기 (함께 이동)", value=False)
    enable_swingby = st.checkbox("⚡ 스윙바이(중력 도움) 활성화", value=True)
    time_speed = st.slider("⏱️ 천체 시간 배속 (성운→노화→폭발)", 0.5, 8.0, 2.0, 0.5)

    st.divider()
    st.subheader("🖼️ 조종석 사진 프레임")
    st.caption("방금 만든 가족사진 일러스트나 원하는 사진을 올려 서랍에 넣어보세요.")
    uploaded_photo = st.file_uploader("사진 업로드 (선택)", type=["png", "jpg", "jpeg"])
    photo_data_url = ""
    if uploaded_photo is not None:
        encoded = base64.b64encode(uploaded_photo.read()).decode("utf-8")
        mime = uploaded_photo.type or "image/png"
        photo_data_url = f"data:{mime};base64,{encoded}"

    if st.button("🔄 우주 전체 초기화 (연료 100%)", use_container_width=True):
        b, s = init_universe()
        st.session_state.bodies = b
        st.session_state.bg_stars = s
        st.rerun()

st.markdown("## 🌌 새 지구를 찾아서 — 창조 · 스윙바이 · 인류 우주 탐사 역사")
st.caption("서사: 지구에서의 기억을 품고 연료 100%로 출발한 당신. 선배 탐험가들이 남긴 흔적을 따라 새로운 지구를 찾아 떠나세요.")

payload = {
    "bodies": st.session_state.bodies,
    "bgStars": st.session_state.bg_stars,
    "targetId": st.session_state.target_id,
    "viewMode": "surface" if "표면" in view_mode else ("cross" if "단면" in view_mode else "orbit"),
    "rideBody": ride_body,
    "enableSwingby": enable_swingby,
    "timeSpeed": time_speed,
    "photoUrl": photo_data_url,
}

html_code = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<style>
  body {{ margin: 0; overflow: hidden; background: #020617; color: #f8fafc; font-family: sans-serif; }}
  #hud {{
    position: absolute; top: 12px; left: 12px; z-index: 20;
    background: rgba(15, 23, 42, 0.82); padding: 10px 14px; border-radius: 10px;
    border: 1px solid rgba(148, 163, 184, 0.3); font-size: 12.5px; line-height: 1.5;
  }}
  #history-panel {{
    position: absolute; top: 12px; right: 12px; z-index: 20; width: 310px; max-width: 40vw;
    background: rgba(15, 23, 42, 0.88); padding: 12px 14px; border-radius: 12px;
    border: 1px solid rgba(250, 204, 21, 0.45); font-size: 12px; line-height: 1.55;
    box-shadow: 0 8px 24px rgba(0,0,0,0.5); display: none;
  }}
  #alert {{
    position: absolute; top: 145px; left: 12px; z-index: 20;
    background: rgba(14, 116, 144, 0.92); padding: 8px 14px; border-radius: 10px;
    border: 1px solid #38bdf8; font-size: 12.5px; font-weight: bold; display: none;
  }}
  #dock-wrap {{
    position: absolute; bottom: 10px; left: 50%; transform: translateX(-50%); z-index: 25;
    display: flex; flex-direction: column; align-items: center; gap: 6px;
  }}
  #drawer {{
    display: none; width: 690px; max-width: 94vw;
    background: rgba(15, 23, 42, 0.95); border: 1px solid rgba(96, 165, 250, 0.45);
    border-radius: 14px; padding: 14px; box-shadow: 0 -8px 30px rgba(0,0,0,0.7);
    gap: 14px; align-items: stretch;
  }}
  #drawer.open {{ display: flex; }}
  .drawer-left {{ flex: 1.55; display: flex; flex-direction: column; gap: 8px; }}
  .tab-row {{ display: flex; gap: 6px; }}
  .tab-btn {{
    background: #1e293b; color: #cbd5e1; border: 1px solid #334155;
    border-radius: 8px; padding: 5px 10px; font-size: 12px; cursor: pointer;
  }}
  .tab-btn.active {{ background: #2563eb; border-color: #60a5fa; color: #fff; font-weight: bold; }}
  #tab-guide {{
    font-size: 12px; line-height: 1.6; color: #e2e8f0; background: #0f172a;
    border: 1px solid #334155; border-radius: 8px; padding: 10px; height: 132px; overflow-y: auto;
  }}
  #tab-notes {{ display: none; flex-direction: column; gap: 6px; }}
  #tab-notes textarea {{
    width: 100%; height: 100px; background: #0f172a; color: #f8fafc;
    border: 1px solid #334155; border-radius: 8px; padding: 8px; resize: none; font-size: 12.5px;
  }}
  .drawer-photo {{
    flex: 1; background: #0f172a; border: 1px dashed #475569; border-radius: 10px;
    padding: 8px; display: flex; flex-direction: column; align-items: center; justify-content: center;
    text-align: center; font-size: 11.5px; color: #94a3b8;
  }}
  .drawer-photo img {{ max-width: 100%; max-height: 125px; border-radius: 8px; margin-bottom: 6px; }}
  #control-panel {{
    background: rgba(15, 23, 42, 0.90); padding: 9px 14px; border-radius: 14px;
    border: 1px solid rgba(96, 165, 250, 0.4); display: flex; align-items: center; gap: 10px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.6); flex-wrap: wrap; justify-content: center;
  }}
  .key-grid {{ display: flex; gap: 5px; align-items: center; }}
  .ship-btn {{
    background: #1e293b; color: #e2e8f0; border: 1px solid #475569;
    border-radius: 8px; padding: 6px 9px; font-size: 12px; cursor: pointer; user-select: none;
  }}
  .ship-btn:hover, .ship-btn:active {{ background: #2563eb; border-color: #60a5fa; }}
  .drawer-toggle {{ background: #0f766e; border-color: #2dd4bf; color: #f0fdfa; font-weight: bold; }}
  canvas {{ display: block; width: 100vw; height: 100vh; }}
</style>
</head>
<body>
<div id="hud">로딩 중...</div>
<div id="history-panel"></div>
<div id="alert"></div>

<div id="dock-wrap">
  <div id="drawer">
    <div class="drawer-left">
      <div class="tab-row">
        <button id="btn-tab-guide" class="tab-btn active" onclick="switchTab('guide')">📖 사용설명서</button>
        <button id="btn-tab-notes" class="tab-btn" onclick="switchTab('notes')">📓 탐험 일지 & 메모</button>
      </div>
      <div id="tab-guide">
        <b>1. 우주선 조종:</b> <code>W/A/S/D</code> 전후좌우, <code>E/Q</code> 상승/하강, <code>Shift</code> 부스터 (마우스 드래그로 시점 회전)<br/>
        <b>2. 연료 100%:</b> 접속 시 연료가 100%로 채워지며, 추진 이동량 <b>200 km/s</b> 누적 시 1%씩 감소합니다.<br/>
        <b>3. 스윙바이(중력 도움):</b> 파란 가이드 링 안쪽에서 천체의 <b>뒤쪽</b>을 스치면 연료 없이 가속하고, 행성 속도는 미세하게 줄어듭니다.<br/>
        <b>4. 천체 창조 & 일생:</b> 왼쪽 사이드바에서 별/행성을 만들면 <b>성운 → 성장 → 노화 → 폭발</b>을 거치며, 대기층 충돌 시 <b>유성우</b>가 발생합니다.<br/>
        <b>5. 역사 탐사:</b> 지구·수성·화성·목성·태양·안드로메다·유성우를 선택하면 오른쪽에 <b>냉전 시대 우주선과 그 최후</b>가 표시됩니다.
      </div>
      <div id="tab-notes">
        <textarea id="note-input" placeholder="새 지구 후보의 특징, 스윙바이 기록, 냉전 탐사선 기록을 메모해 보세요..."></textarea>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span id="save-status" style="font-size:11px; color:#34d399;"></span>
          <button class="ship-btn" onclick="saveNote()">💾 메모 저장</button>
        </div>
      </div>
    </div>
    <div class="drawer-photo">
      <div id="photo-slot"></div>
      <div>조종석의 소중한 기억<br/>(왼쪽 사이드바에서 사진 등록)</div>
    </div>
  </div>

  <div id="control-panel">
    <div style="font-size:12px; color:#93c5fd; font-weight:bold;">🚀 조작표</div>
    <div class="key-grid">
      <button class="ship-btn" onmousedown="press('KeyW')" onmouseup="release('KeyW')" onmouseleave="release('KeyW')">W 전진</button>
      <button class="ship-btn" onmousedown="press('KeyS')" onmouseup="release('KeyS')" onmouseleave="release('KeyS')">S 후진</button>
      <button class="ship-btn" onmousedown="press('KeyA')" onmouseup="release('KeyA')" onmouseleave="release('KeyA')">A 좌</button>
      <button class="ship-btn" onmousedown="press('KeyD')" onmouseup="release('KeyD')" onmouseleave="release('KeyD')">D 우</button>
      <button class="ship-btn" onmousedown="press('KeyE')" onmouseup="release('KeyE')" onmouseleave="release('KeyE')">E 상승</button>
      <button class="ship-btn" onmousedown="press('KeyQ')" onmouseup="release('KeyQ')" onmouseleave="release('KeyQ')">Q 하강</button>
      <button class="ship-btn" onmousedown="press('ShiftLeft')" onmouseup="release('ShiftLeft')" onmouseleave="release('ShiftLeft')">Shift 부스터</button>
    </div>
    <div id="fuel-badge" style="font-size:12px; color:#34d399; font-weight:bold;">⛽ 연료: 100%</div>
    <div id="ship-speed" style="font-size:12px; color:#facc15;">속도: 0 km/s</div>
    <div id="swingby-badge" style="font-size:12px; color:#38bdf8; font-weight:bold;">스윙바이: 대기</div>
    <button class="ship-btn drawer-toggle" onclick="toggleDrawer()">📂 서랍 열기</button>
  </div>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
const DATA = {json.dumps(payload, ensure_ascii=False)};
const hud = document.getElementById('hud');
const historyPanel = document.getElementById('history-panel');
const alertBox = document.getElementById('alert');
const speedBox = document.getElementById('ship-speed');
const fuelBadge = document.getElementById('fuel-badge');
const swingbyBadge = document.getElementById('swingby-badge');
const drawer = document.getElementById('drawer');
const noteInput = document.getElementById('note-input');
const saveStatus = document.getElementById('save-status');
const photoSlot = document.getElementById('photo-slot');

noteInput.value = localStorage.getItem('space_explorer_note') || '지구 출발 기록: 연료 100%로 선배 탐험가들의 흔적을 따라 출발한다.';
window.toggleDrawer = () => drawer.classList.toggle('open');
window.saveNote = () => {{
  localStorage.setItem('space_explorer_note', noteInput.value);
  saveStatus.innerText = '저장 완료!';
  setTimeout(() => saveStatus.innerText = '', 2000);
}};
window.switchTab = (tab) => {{
  const isGuide = tab === 'guide';
  document.getElementById('tab-guide').style.display = isGuide ? 'block' : 'none';
  document.getElementById('tab-notes').style.display = isGuide ? 'none' : 'flex';
  document.getElementById('btn-tab-guide').classList.toggle('active', isGuide);
  document.getElementById('btn-tab-notes').classList.toggle('active', !isGuide);
}};

if (DATA.photoUrl) {{
  photoSlot.innerHTML = `<img src="${{DATA.photoUrl}}" alt="조종석 사진" />`;
}} else {{
  photoSlot.innerHTML = `<div style="font-size:34px; margin-bottom:4px;">🖼️</div>`;
}}

let lastAlertAt = 0;
function showAlert(msg, bgColor = 'rgba(14, 116, 144, 0.92)') {{
  const now = Date.now();
  if (now - lastAlertAt < 1100) return;
  lastAlertAt = now;
  alertBox.style.background = bgColor;
  alertBox.innerText = msg;
  alertBox.style.display = 'block';
  setTimeout(() => alertBox.style.display = 'none', 3200);
}}

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(62, window.innerWidth / window.innerHeight, 0.1, 2000);
const renderer = new THREE.WebGLRenderer({{ antialias: true }});
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

scene.add(new THREE.AmbientLight(0x8899bb, 0.9));
const dirLight = new THREE.DirectionalLight(0xffffff, 1.3);
dirLight.position.set(120, 150, 90);
scene.add(dirLight);

const bgGeo = new THREE.BufferGeometry();
bgGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(DATA.bgStars.flat()), 3));
scene.add(new THREE.Points(bgGeo, new THREE.PointsMaterial({{ color: 0xffffff, size: 1.0, opacity: 0.75, transparent: true }})));

const ship = new THREE.Group();
const shipBody = new THREE.Mesh(
  new THREE.ConeGeometry(0.9, 3.0, 8),
  new THREE.MeshStandardMaterial({{ color: 0xe2e8f0, metalness: 0.6, roughness: 0.3 }})
);
shipBody.rotation.x = Math.PI / 2;
ship.add(shipBody);
const engineGlow = new THREE.Mesh(new THREE.SphereGeometry(0.55, 12, 12), new THREE.MeshBasicMaterial({{ color: 0x38bdf8 }}));
engineGlow.position.z = -1.6;
ship.add(engineGlow);
ship.position.set(0, 14, 72);
scene.add(ship);

const shipVel = new THREE.Vector3(0, 0, 0);
let fuel = 100.0;
let thrustDistAccum = 0.0;
let swingbyBoostTimer = 0;
let totalShipGain = 0.0;
let lastPlanetLoss = 0.0;
let lastPlanetName = '-';

const ATMO_COLORS = {{ none: null, nitrogen_oxygen: 0x38bdf8, methane: 0xa78bfa, co2: 0xfb923c, hydrogen: 0xfde047 }};
const particles = [];
function spawnBurst(pos, color, count, isMeteor = false) {{
  for (let i = 0; i < count; i++) {{
    const p = new THREE.Mesh(
      new THREE.SphereGeometry(isMeteor ? 0.32 : 0.6, 6, 6),
      new THREE.MeshBasicMaterial({{ color, transparent: true, opacity: 1 }})
    );
    p.position.copy(pos);
    const speed = isMeteor ? (0.8 + Math.random() * 1.4) : (0.35 + Math.random() * 1.5);
    const th = Math.random() * Math.PI * 2;
    const ph = Math.random() * Math.PI;
    p.userData = {{ vx: Math.sin(ph) * Math.cos(th) * speed, vy: Math.cos(ph) * speed, vz: Math.sin(ph) * Math.sin(th) * speed, life: 1.0 }};
    scene.add(p);
    particles.push(p);
  }}
}}

const bodyObjs = DATA.bodies.map(b => {{
  const group = new THREE.Group();
  group.position.set(b.x, b.y, b.z);
  const geo = b.shape === 'rocky' ? new THREE.IcosahedronGeometry(b.radius, 1) : new THREE.SphereGeometry(b.radius, 28, 28);
  const mat = b.kind === 'star' ? new THREE.MeshBasicMaterial({{ color: b.color }}) : new THREE.MeshStandardMaterial({{ color: b.color, roughness: 0.7 }});
  const mesh = new THREE.Mesh(geo, mat);
  if (b.shape === 'ellipsoid') mesh.scale.set(1.35, 0.75, 1.0);
  group.add(mesh);

  if (b.shape === 'ringed') {{
    const ring = new THREE.Mesh(
      new THREE.TorusGeometry(b.radius * 1.65, b.radius * 0.14, 12, 64),
      new THREE.MeshBasicMaterial({{ color: 0xe2e8f0, transparent: true, opacity: 0.65 }})
    );
    ring.rotation.x = Math.PI / 2.3;
    group.add(ring);
  }}

  const atmoColor = ATMO_COLORS[b.atmosphere];
  if (atmoColor && b.atmo_thickness > 0) {{
    group.add(new THREE.Mesh(
      new THREE.SphereGeometry(b.radius * (1 + b.atmo_thickness * 0.25), 24, 24),
      new THREE.MeshBasicMaterial({{ color: atmoColor, transparent: true, opacity: 0.22, side: THREE.BackSide }})
    ));
  }}

  const assistRing = new THREE.Mesh(
    new THREE.RingGeometry(b.radius * 3.1, b.radius * 3.22, 48),
    new THREE.MeshBasicMaterial({{ color: 0x38bdf8, transparent: true, opacity: 0.22, side: THREE.DoubleSide }})
  );
  assistRing.rotation.x = Math.PI / 2;
  assistRing.visible = DATA.enableSwingby;
  group.add(assistRing);

  const nebulaGeo = new THREE.BufferGeometry();
  const nebArr = [];
  for (let i = 0; i < 150; i++) {{
    const rr = b.radius * (1.2 + Math.random() * 2.1);
    const th = Math.random() * Math.PI * 2;
    const ph = Math.random() * Math.PI;
    nebArr.push(rr * Math.sin(ph) * Math.cos(th), rr * Math.cos(ph), rr * Math.sin(ph) * Math.sin(th));
  }}
  nebulaGeo.setAttribute('position', new THREE.Float32BufferAttribute(nebArr, 3));
  const nebulaCloud = new THREE.Points(nebulaGeo, new THREE.PointsMaterial({{ color: b.color, size: 1.4, transparent: true, opacity: 0.85 }}));
  nebulaCloud.visible = (b.stage === 'nebula');
  group.add(nebulaCloud);

  const coreMesh = new THREE.Mesh(new THREE.SphereGeometry(b.radius * 0.38, 20, 20), new THREE.MeshBasicMaterial({{ color: b.core_color }}));
  const mantleMesh = new THREE.Mesh(new THREE.SphereGeometry(b.radius * 0.72, 20, 20), new THREE.MeshBasicMaterial({{ color: b.mantle_color, transparent: true, opacity: 0.75 }}));
  coreMesh.visible = false; mantleMesh.visible = false;
  group.add(coreMesh, mantleMesh);

  scene.add(group);
  return {{ data: b, group, mesh, nebulaCloud, coreMesh, mantleMesh, alive: true }};
}});

const keys = {{}};
window.press = (code) => keys[code] = true;
window.release = (code) => keys[code] = false;
window.addEventListener('keydown', e => {{ if (document.activeElement !== noteInput) keys[e.code] = true; }});
window.addEventListener('keyup', e => keys[e.code] = false);

let isDragging = false, prevX = 0, prevY = 0, yaw = 0, pitch = 0.2;
window.addEventListener('mousedown', e => {{ if (!e.target.closest('#dock-wrap')) {{ isDragging = true; prevX = e.clientX; prevY = e.clientY; }} }});
window.addEventListener('mousemove', e => {{
  if (!isDragging) return;
  yaw -= (e.clientX - prevX) * 0.005;
  pitch = Math.max(-1.2, Math.min(1.2, pitch + (e.clientY - prevY) * 0.005));
  prevX = e.clientX; prevY = e.clientY;
}});
window.addEventListener('mouseup', () => isDragging = false);

function stageText(s) {{
  if (s === 'nebula') return '성운 (탄생 중)';
  if (s === 'proto') return '원시 천체 (수축/성장)';
  if (s === 'main') return '주계열 / 안정기';
  if (s === 'giant') return '노화기 / 거성 팽창';
  return '소멸 / 초신성 폭발';
}}

function animate() {{
  requestAnimationFrame(animate);
  const dt = 0.03 * DATA.timeSpeed;

  for (let i = 0; i < bodyObjs.length; i++) {{
    const obj = bodyObjs[i];
    if (!obj.alive) continue;
    const d = obj.data;

    d.age += dt * 0.6;
    const ratio = d.age / d.max_age;
    if (ratio < 0.14) {{
      d.stage = 'nebula'; obj.nebulaCloud.visible = true; obj.nebulaCloud.rotation.y += 0.015;
      obj.mesh.scale.setScalar(0.35 + ratio * 2.5);
    }} else if (ratio < 0.28) {{
      d.stage = 'proto'; obj.nebulaCloud.visible = false;
      obj.mesh.scale.setScalar(0.75 + (ratio - 0.14) * 1.5);
    }} else if (ratio < 0.78) {{
      d.stage = 'main'; obj.nebulaCloud.visible = false; obj.mesh.scale.setScalar(1.0);
    }} else if (ratio < 1.0) {{
      d.stage = 'giant'; obj.mesh.scale.setScalar(1.0 + (ratio - 0.78) * 2.6);
      if (d.kind === 'star') obj.mesh.material.color.set('#ef4444');
    }} else {{
      obj.alive = false;
      spawnBurst(obj.group.position, d.color, 55, false);
      scene.remove(obj.group);
      showAlert(`💥 ${{d.name}}이(가) 초신성 폭발했습니다!`, 'rgba(185, 28, 28, 0.9)');
      continue;
    }}

    obj.group.position.x += d.vx * DATA.timeSpeed * 0.25;
    obj.group.position.y += d.vy * DATA.timeSpeed * 0.25;
    obj.group.position.z += d.vz * DATA.timeSpeed * 0.25;
    obj.mesh.rotation.y += 0.004;

    const isTarget = d.id === DATA.targetId;
    if (isTarget && DATA.viewMode === 'cross') {{
      obj.mesh.material.transparent = true; obj.mesh.material.opacity = 0.22;
      obj.coreMesh.visible = true; obj.mantleMesh.visible = true;
    }} else {{
      obj.mesh.material.transparent = false; obj.mesh.material.opacity = 1.0;
      obj.coreMesh.visible = false; obj.mantleMesh.visible = false;
    }}

    for (let j = i + 1; j < bodyObjs.length; j++) {{
      const other = bodyObjs[j];
      if (!other.alive) continue;
      if (obj.group.position.distanceTo(other.group.position) < d.radius + other.data.radius) {{
        const victim = d.radius <= other.data.radius ? obj : other;
        const survivor = victim === obj ? other : obj;
        victim.alive = false;
        const hasAtmo = survivor.data.atmosphere !== 'none' && survivor.data.atmo_thickness > 0;
        spawnBurst(survivor.group.position, hasAtmo ? 0x7dd3fc : 0xfb923c, hasAtmo ? 65 : 35, hasAtmo);
        scene.remove(victim.group);
        showAlert(hasAtmo ? `🌠 유성우 발생! (${{survivor.data.name}})` : `💥 충돌 소멸! (${{victim.data.name}})`, 'rgba(194, 65, 12, 0.92)');
      }}
    }}
  }}

  for (let i = particles.length - 1; i >= 0; i--) {{
    const p = particles[i];
    p.position.x += p.userData.vx; p.position.y += p.userData.vy; p.position.z += p.userData.vz;
    p.userData.life -= 0.015; p.material.opacity = Math.max(0, p.userData.life);
    if (p.userData.life <= 0) {{ scene.remove(p); particles.splice(i, 1); }}
  }}

  const isThrusting = keys['KeyW'] || keys['KeyS'] || keys['KeyA'] || keys['KeyD'] || keys['KeyE'] || keys['KeyQ'];
  const boost = keys['ShiftLeft'] ? 2.1 : 1.0;
  const accel = 0.065 * boost;
  const forward = new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw));
  const right = new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw));

  if (isThrusting && fuel > 0) {{
    if (keys['KeyW']) shipVel.addScaledVector(forward, -accel);
    if (keys['KeyS']) shipVel.addScaledVector(forward, accel);
    if (keys['KeyA']) shipVel.addScaledVector(right, -accel);
    if (keys['KeyD']) shipVel.addScaledVector(right, accel);
    if (keys['KeyE']) shipVel.y += accel;
    if (keys['KeyQ']) shipVel.y -= accel;

    thrustDistAccum += (shipVel.length() * 180) * 0.04;
    if (thrustDistAccum >= 200) {{
      fuel = Math.max(0, fuel - 1);
      thrustDistAccum -= 200;
    }}
  }} else if (isThrusting && fuel <= 0) {{
    showAlert('⚠️ 연료 고갈! 스윙바이로만 이동할 수 있습니다.', 'rgba(185, 28, 28, 0.9)');
  }}

  let swingbyState = '대기';
  if (DATA.enableSwingby && !DATA.rideBody) {{
    for (const obj of bodyObjs) {{
      if (!obj.alive) continue;
      const d = obj.data;
      const toBody = new THREE.Vector3().subVectors(obj.group.position, ship.position);
      const dist = toBody.length();
      if (dist > d.radius * 1.25 && dist < d.radius * 4.2) {{
        shipVel.addScaledVector(toBody.normalize(), (d.gravity * 0.00055) / Math.max(dist * 0.15, 0.5));
        const bodyVel = new THREE.Vector3(d.vx, d.vy, d.vz);
        if (bodyVel.lengthSq() > 0.001) {{
          const relFromBody = new THREE.Vector3().subVectors(ship.position, obj.group.position).normalize();
          const dot = relFromBody.dot(bodyVel.clone().normalize());
          if (dot < -0.15) {{
            const deltaV = 0.045 * (d.gravity / 45);
            shipVel.addScaledVector(bodyVel.clone().normalize(), deltaV);
            const shipGainKms = deltaV * 180;
            const planetLossKms = shipGainKms / d.mass;
            totalShipGain += shipGainKms; lastPlanetLoss = planetLossKms; lastPlanetName = d.name;
            d.vx *= 0.99999; d.vz *= 0.99999;
            swingbyState = `⚡ 가속 (+${{shipGainKms.toFixed(1)}} km/s)`;
            swingbyBoostTimer = 25;
            spawnBurst(ship.position, 0x38bdf8, 3, true);
          }} else if (dot > 0.25) {{
            shipVel.multiplyScalar(0.96); swingbyState = '🛑 감속 중';
          }}
        }} else {{
          shipVel.multiplyScalar(1.015); swingbyState = '⚡ 중력 가속!'; swingbyBoostTimer = 15;
        }}
      }}
    }}
  }}

  if (swingbyBoostTimer > 0) {{ swingbyBoostTimer--; engineGlow.material.color.set('#22d3ee'); engineGlow.scale.setScalar(1.8); }}
  else {{ engineGlow.material.color.set('#38bdf8'); engineGlow.scale.setScalar(1.0); }}

  shipVel.multiplyScalar(0.985);
  ship.position.add(shipVel);
  speedBox.innerText = `속도: ${{Math.round(shipVel.length() * 180)}} km/s`;
  fuelBadge.innerText = `⛽ 연료: ${{Math.round(fuel)}}%`;
  fuelBadge.style.color = fuel < 20 ? '#f87171' : '#34d399';
  swingbyBadge.innerText = `스윙바이: ${{swingbyState}}`;

  const targetObj = bodyObjs.find(o => o.data.id === DATA.targetId && o.alive);
  if (targetObj) {{
    const tp = targetObj.group.position;
    if (DATA.rideBody) {{
      ship.position.set(tp.x, tp.y + targetObj.data.radius * 1.9, tp.z + targetObj.data.radius * 2.2);
      shipVel.set(0, 0, 0);
    }}
    if (DATA.viewMode === 'surface') {{
      camera.position.set(tp.x, tp.y + targetObj.data.radius * 1.15, tp.z + targetObj.data.radius * 0.4);
      camera.lookAt(tp.x + Math.sin(yaw) * 20, tp.y + targetObj.data.radius * 1.05, tp.z - Math.cos(yaw) * 20);
    }} else if (DATA.viewMode === 'cross') {{
      camera.position.set(tp.x + Math.sin(yaw) * targetObj.data.radius * 2.8, tp.y + 6, tp.z + Math.cos(yaw) * targetObj.data.radius * 2.8);
      camera.lookAt(tp);
    }} else {{
      camera.position.set(ship.position.x + Math.sin(yaw) * 16, ship.position.y + 6 + pitch * 12, ship.position.z + Math.cos(yaw) * 16);
      camera.lookAt(DATA.rideBody ? tp : ship.position.clone().addScaledVector(forward, -40));
    }}

    hud.innerHTML = `
      <b>대상 천체:</b> ${{targetObj.data.name}} | <b>진화:</b> ${{stageText(targetObj.data.stage)}}<br/>
      <b>스윙바이 누적:</b> +${{totalShipGain.toFixed(1)}} km/s | <b>행성 감속(${{lastPlanetName}}):</b> -${{lastPlanetLoss.toExponential(2)}} km/s<br/>
      <b>대기:</b> ${{targetObj.data.atmosphere}} | <b>중력:</b> ${{targetObj.data.gravity}} | <b>생존 천체:</b> ${{bodyObjs.filter(o => o.alive).length}}개
    `;

    // 📜 인류 우주 탐사 역사 패널 업데이트
    if (targetObj.data.history) {{
      historyPanel.style.display = 'block';
      historyPanel.innerHTML = `
        <div style="color:#facc15; font-weight:bold; font-size:13px; margin-bottom:4px;">📜 인류 탐사 기록 — ${{targetObj.data.name}}</div>
        <div><b>시대:</b> ${{targetObj.data.history.era}}</div>
        <div><b>우주선:</b> ${{targetObj.data.history.craft}}</div>
        <div style="margin-top:4px; color:#cbd5e1;"><b>최후와 의의:</b> ${{targetObj.data.history.fate}}</div>
      `;
    }} else {{
      historyPanel.style.display = 'none';
    }}
  }} else {{
    hud.innerHTML = `선택한 천체가 소멸했습니다. 왼쪽에서 새 천체를 만들거나 다른 천체를 선택하세요.`;
    historyPanel.style.display = 'none';
  }}

  renderer.render(scene, camera);
}}
animate();
window.addEventListener('resize', () => {{
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
}});
</script>
</body>
</html>
"""

components.html(html_code, height=690, scrolling=False)
