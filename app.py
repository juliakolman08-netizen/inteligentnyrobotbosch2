import streamlit as st
import time

# ==========================================
# STYLIZACJA GRAFICZNA 2D (BOSCH DASHBOARD)
# ==========================================
st.set_page_config(page_title="Bosch AgroDrill - Graphic Interface v5.2", layout="centered")

st.markdown("""
    <style>
    .main-container { background-color: #f8fafc; padding: 20px; border-radius: 15px; border: 2px solid #005691; }
    .status-box { background-color: #1e293b; color: #38bdf8; font-family: 'Courier New', monospace; padding: 20px; border-radius: 10px; border-left: 5px solid #ed0007; margin: 15px 0; }
    .ground-area { background-color: #451a03; border-radius: 0 0 15px 15px; height: 120px; position: relative; overflow: hidden; display: flex; align-items: center; justify-content: center; }
    .sky-area { background-color: #bae6fd; height: 80px; border-radius: 15px 15px 0 0; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 5px; }
    .bosch-header { color: #005691; font-weight: 800; font-size: 32px; text-align: center; margin-bottom: 0; }
    .metric-card { background: white; padding: 15px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); text-align: center; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="bosch-header">⚙️ BOSCH AgroDrill Guard v5.2</p>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #64748b;">Zarządzanie Energią i Telemetria 2D</p>', unsafe_allow_html=True)

# ==========================================
# LOGIKA I BAZA DANYCH
# ==========================================
CHMURA_ROSLIN = {
    "Polska (Umiarkowana)": {"Róża": 40, "Jabłoń": 60, "Borówka": 35},
    "Hiszpania (Śródziemnomorska)": {"Oliwka": 70, "Lawenda": 25}
}

# Panel Boczny (Sterowanie dla Ciebie do prezentacji)
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/16/Bosch-logo.svg/1024px-Bosch-logo.svg.png", width=150)
st.sidebar.write("### 🎛️ Panel Symulacji Awarii")
status = st.sidebar.toggle("🌐 Tryb Online (Cloud)", value=True)

# --- NOWOŚĆ: RĘCZNY SUWAK POZIOMU BATERII ---
poziom_baterii = st.sidebar.slider("Symulowany stan baterii robota (%)", 0, 100, 100)

# ETAP 1: KONFIGURACJA NA EKRANIE GŁÓWNYM
col1, col2 = st.columns(2)
with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.write("**📍 Lokalizacja GPS**")
    region = st.selectbox("Wykryty region:", list(CHMURA_ROSLIN.keys()))
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.write("**🔋 Stan Energii**")
    st.progress(poziom_baterii)
    if poziom_baterii > 15:
        st.write(f"{poziom_baterii}% (Zasilanie stabilne)")
    else:
        st.write(f"⚠️ {poziom_baterii}% (BATERIA KRYTYCZNA!)")
    st.markdown('</div>', unsafe_allow_html=True)

# ETAP 2: WYBÓR ROŚLINY
st.markdown("### 🔍 Wybór Profilu Agrotechnicznego")
wybrana_roslina = st.selectbox("Wybierz roślinę do posadzenia:", list(CHMURA_ROSLIN[region].keys()))
target_depth = CHMURA_ROSLIN[region][wybrana_roslina]

st.write("---")
st.write("**📊 Telemetria narzędzia:**")
wibracje = st.slider("Wibracje wrzeciona wiertła (mm/s)", 1.0, 8.0, 2.4, step=0.1)

# ETAP 3: URUCHOMIENIE CYKLU I DETEKCJA BŁĘDÓW BATERII
if st.button("🚀 URUCHOM CYKL ROBOCZY", type="primary", use_container_width=True):
    
    # 1. NAJPIERW SPRAWDZAMY CZY BATERIA NIE JEST ROZŁADOWANA
    if poziom_baterii <= 15:
        st.error("❌ BŁĄD SYSTEMU: SYSTEM HALTED (ZATRZYMANY) — Zasilanie spadło poniżej bezpiecznego progu 15%!")
        st.warning("""
            🤖 **Procedura awaryjna urządzenia:** Robot automatycznie przeszedł w tryb głębokiego uśpienia (Deep Sleep Hibernate) w celu ochrony elektroniki. Wiertło zostało zablokowane w pozycji górnej.
            
            🛠️ **Instrukcja dla operatora:** Wymień moduł akumulatorowy na naładowany **Bosch PowerPack v4** lub poczekaj na naładowanie ogniw za pomocą wbudowanych paneli solarnych.
        """)
        
        # Animacja awaryjna (pająk śpi z rozładowaną baterią)
        container = st.empty()
        container.markdown(f"""
            <div class="sky-area" style="background-color: #475569;">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 💤 🕷️ 🪫</div>
            <div class="ground-area" style="background-color: #27272a;"><p style="color: #ef4444; font-weight: bold;">[ SYSTEM WYŁĄCZONY — BRAK ENERGII ]</p></div>
        """, unsafe_allow_html=True)

    # 2. NASTĘPNIE SPRAWDZAMY CZY NIE MA KAMIENI
    elif wibracje > 5.5:
        st.error("🚨 ALERT OCHRONY NARZĘDZI AI: Wykryto twardy kamień podłoża! Wibracje przekroczyły krytyczną normę 5.5 mm/s. Awaryjne zatrzymanie silnika robota, aby zapobiec złamaniu wiertła Bosch.")
    
    # 3. JEŚLI WSZYSTKO JEST OK - URUCHAMIAMY NORMALNY CYKL
    else:
        container = st.empty()
        progress_bar = st.progress(0)
        status_text = st.empty()

        # Faza 1: Kroczenie pająka
        for i in range(0, 30, 5):
            spacer = "&nbsp;" * i
            leg_icon = "🕷️" if i % 10 == 0 else "👣"
            container.markdown(f"""
                <div class="sky-area">{spacer} {leg_icon} 🤖</div>
                <div class="ground-area"><p style="color: #632a08;">░░░░ GLEBA NIENARUSZONA ░░░░</p></div>
            """, unsafe_allow_html=True)
            status_text.warning(f"KROK: Pająk Bosch przemieszcza się na pozycję... ({i}%)")
            time.sleep(0.1)

        # Faza 2: Wiercenie
        for depth in range(0, target_depth + 1, 5):
            hole = "🕳️" * (depth // 10)
            container.markdown(f"""
                <div class="sky-area">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 🕷️<br> ⚙️</div>
                <div class="ground-area"><p style="font-size: 25px;">{hole} ⛏️</p></div>
            """, unsafe_allow_html=True)
            status_text.info(f"PRACA: Wiercenie otworu... Głębokość: {depth} cm | Telemetria wibracji: {wibracje} mm/s (W normie)")
            progress_bar.progress(int((depth / target_depth) * 100))
            time.sleep(0.15)

        # Faza 3: Sadzenie
        for grow in range(1, 4):
            plant = "🌱" if grow == 1 else "🌿" if grow == 2 else "🌳"
            container.markdown(f"""
                <div class="sky-area">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 🕷️ (Gotowe!)</div>
                <div class="ground-area"><p style="font-size: 40px;">{plant}</p></div>
            """, unsafe_allow_html=True)
            status_text.success(f"SADZENIE: Roślina '{wybrana_roslina}' została pomyślnie osadzona!")
            time.sleep(0.4)

        st.balloons()