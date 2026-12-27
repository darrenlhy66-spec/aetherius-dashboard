import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Aetherius Aerospace | Orbital Intelligence Hub",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
    #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
    }
    .stApp {
        background-color: #050811 !important;
    }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        display: block;
        border: none;
        width: 100vw;
        height: 100vh;
    }
</style>
""",
    unsafe_allow_html=True,
)

dashboard_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<script src="https://cdn.tailwindcss.com"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Orbitron:wght@600;700;800&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
<style>
    :root {
        --bg-dark: #050811;
        --panel-bg: rgba(11, 17, 32, 0.85);
        --border-glow: rgba(0, 240, 255, 0.25);
        --cyan: #00f0ff;
        --purple: #b537f2;
        --pink: #ff2a6d;
    }
    * { box-sizing: border-box; }
    body {
        margin: 0;
        background-color: var(--bg-dark);
        background-image:
            radial-gradient(circle at 15% 20%, rgba(0, 240, 255, 0.07) 0%, transparent 45%),
            radial-gradient(circle at 85% 80%, rgba(181, 55, 242, 0.08) 0%, transparent 45%),
            linear-gradient(rgba(0, 240, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 240, 255, 0.03) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 28px 28px, 28px 28px;
        color: #e2e8f0;
        font-family: 'Rajdhani', sans-serif;
        min-height: 100vh;
        overflow-x: hidden;
        overflow-y: auto;
    }
    .font-orbitron { font-family: 'Orbitron', sans-serif; }
    .font-mono-tech { font-family: 'JetBrains Mono', monospace; }

    .glass-panel {
        background: var(--panel-bg);
        backdrop-filter: blur(12px);
        border: 1px solid var(--border-glow);
        box-shadow: 0 0 25px rgba(0, 0, 0, 0.6), inset 0 0 15px rgba(0, 240, 255, 0.03);
        border-radius: 12px;
        position: relative;
    }
    .glass-panel::before {
        content: '';
        position: absolute;
        top: -1px; left: 20px; right: 20px; height: 1px;
        background: linear-gradient(90deg, transparent, var(--cyan), transparent);
        opacity: 0.6;
    }
    .nav-item {
        transition: all 0.2s ease;
        border-left: 3px solid transparent;
    }
    .nav-item:hover, .nav-item.active {
        background: linear-gradient(90deg, rgba(0, 240, 255, 0.16), transparent);
        border-left: 3px solid var(--cyan);
        color: #fff;
        text-shadow: 0 0 8px rgba(0, 240, 255, 0.6);
    }
    .cyan-glow { text-shadow: 0 0 10px rgba(0, 240, 255, 0.5); }

    @keyframes pulse-ring {
        0% { transform: scale(0.8); opacity: 0.9; }
        100% { transform: scale(2.4); opacity: 0; }
    }
    .ping-dot { position: relative; }
    .ping-dot::after {
        content: '';
        position: absolute;
        inset: -4px;
        border-radius: 50%;
        border: 1px solid var(--cyan);
        animation: pulse-ring 2s infinite ease-out;
    }
</style>
</head>
<body class="flex flex-col lg:flex-row min-h-screen w-full p-2.5 lg:p-3 gap-3">

    <!-- MOBILE BACKDROP -->
    <div id="mobileBackdrop" onclick="toggleSidebar()" class="fixed inset-0 bg-black/75 z-30 hidden lg:hidden backdrop-blur-sm"></div>

    <!-- SIDEBAR (Slide-over drawer on mobile, fixed column on desktop) -->
    <aside id="sidebarDrawer" class="glass-panel fixed lg:static inset-y-2.5 left-2.5 z-40 w-64 lg:w-60 flex flex-col justify-between p-4 shrink-0 transform -translate-x-[115%] lg:translate-x-0 transition-transform duration-300 ease-out">
        <div>
            <div class="flex items-center justify-between pb-4 border-b border-slate-800/80">
                <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-lg bg-cyan-500/10 border border-cyan-400/50 flex items-center justify-center shadow-[0_0_15px_rgba(0,240,255,0.25)]">
                        <svg class="w-5 h-5 text-cyan-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
                    </div>
                    <div>
                        <div class="font-orbitron font-bold text-sm tracking-wider text-white">AETHERIUS</div>
                        <div class="text-[10px] tracking-[0.2em] text-cyan-400 font-semibold">ORBITAL INTEL HUB</div>
                    </div>
                </div>
                <button onclick="toggleSidebar()" class="lg:hidden text-slate-400 hover:text-white p-1 text-lg">✕</button>
            </div>

            <div class="mt-5">
                <div class="text-[10px] font-mono-tech text-slate-500 tracking-widest mb-2 px-2">COMMAND MODULES</div>
                <nav class="space-y-1 text-sm font-semibold tracking-wide text-slate-400">
                    <button onclick="setModule(this, 'COMMAND OVERVIEW')" class="nav-item active w-full text-left px-3 py-2.5 rounded-r-lg flex items-center gap-2.5">
                        <span class="text-cyan-400">◈</span> Command Overview
                    </button>
                    <button onclick="setModule(this, 'PROPULSION MATRIX')" class="nav-item w-full text-left px-3 py-2.5 rounded-r-lg flex items-center gap-2.5">
                        <span class="text-purple-400">⚡</span> Propulsion Matrix
                    </button>
                    <button onclick="setModule(this, 'ORBITAL DYNAMICS')" class="nav-item w-full text-left px-3 py-2.5 rounded-r-lg flex items-center gap-2.5">
                        <span class="text-cyan-400">🌐</span> Orbital Dynamics
                    </button>
                    <button onclick="setModule(this, 'DEEP SPACE RELAY')" class="nav-item w-full text-left px-3 py-2.5 rounded-r-lg flex items-center gap-2.5">
                        <span class="text-purple-400">📡</span> Deep Space Relay
                    </button>
                </nav>
            </div>

            <div class="mt-6 pt-4 border-t border-slate-800/80">
                <div class="text-[10px] font-mono-tech text-slate-500 tracking-widest mb-2 px-2">ACTIVE SATELLITE</div>
                <select id="satSelect" onchange="switchSatellite()" class="w-full bg-slate-900/95 border border-cyan-500/30 rounded-lg px-2.5 py-2 text-xs font-mono-tech text-cyan-300 focus:outline-none focus:border-cyan-400">
                    <option value="AETH-01">AETH-01 // LEO VANGUARD</option>
                    <option value="AETH-04">AETH-04 // GEO RELAY</option>
                    <option value="AETH-09">AETH-09 // POLAR RECON</option>
                </select>

                <div class="mt-4 px-1">
                    <div class="flex justify-between text-[11px] font-mono-tech text-slate-400 mb-1">
                        <span>SIMULATION RATE</span>
                        <span id="rateLabel" class="text-cyan-400">1.0x</span>
                    </div>
                    <input id="simSpeed" type="range" min="0" max="2" step="1" value="1" oninput="updateSpeed()" class="w-full accent-cyan-400 cursor-pointer">
                </div>
            </div>
        </div>

        <div class="bg-slate-950/80 border border-slate-800/90 rounded-lg p-3 text-[11px] font-mono-tech space-y-1.5 mt-4">
            <div class="flex justify-between"><span class="text-slate-500">UPLINK:</span><span class="text-emerald-400">● 99.98%</span></div>
            <div class="flex justify-between"><span class="text-slate-500">CIPHER:</span><span class="text-cyan-400">AES-256-GCM</span></div>
            <div class="flex justify-between"><span class="text-slate-500">UTC:</span><span id="utcClock" class="text-slate-300">--:--:--</span></div>
        </div>
    </aside>

    <!-- MAIN CONTENT -->
    <main class="flex-1 flex flex-col gap-3 min-w-0 pb-6 lg:pb-0">

        <!-- TOP BAR & KPI STRIP -->
        <header class="glass-panel px-4 py-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 shrink-0">
            <div class="flex items-start sm:items-center justify-between gap-2">
                <div class="flex items-center gap-2.5">
                    <button onclick="toggleSidebar()" class="lg:hidden bg-cyan-500/15 border border-cyan-400/40 text-cyan-300 px-2.5 py-1.5 rounded-lg font-mono-tech text-xs font-bold shrink-0">
                        ☰ MENU
                    </button>
                    <div>
                        <div class="flex flex-wrap items-center gap-2">
                            <h1 class="font-orbitron text-sm sm:text-lg font-bold tracking-wider text-white cyan-glow">ORBITAL INTELLIGENCE HUB</h1>
                            <span id="moduleTag" class="text-[9px] sm:text-[10px] font-mono-tech px-2 py-0.5 rounded bg-purple-500/20 border border-purple-400/40 text-purple-300">COMMAND OVERVIEW</span>
                        </div>
                        <p class="text-[11px] text-slate-400 font-mono-tech mt-0.5">STREAM: <span id="activeSatLabel" class="text-cyan-400">AETH-01 // LEO VANGUARD</span></p>
                    </div>
                </div>
                <div class="flex sm:hidden items-center gap-1.5 px-2.5 py-1 rounded-full bg-cyan-500/10 border border-cyan-400/40 text-cyan-300 text-[10px] font-mono-tech shrink-0">
                    <span class="ping-dot w-2 h-2 rounded-full bg-cyan-400 inline-block"></span>
                    LIVE
                </div>
            </div>

            <div class="flex items-center justify-between sm:justify-end gap-3 sm:gap-4">
                <div class="text-left sm:text-right">
                    <div class="text-[9px] sm:text-[10px] font-mono-tech text-slate-500">ALTITUDE</div>
                    <div id="kpiAlt" class="font-mono-tech text-xs sm:text-base font-bold text-cyan-400">542.84 km</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div class="text-left sm:text-right">
                    <div class="text-[9px] sm:text-[10px] font-mono-tech text-slate-500">VELOCITY</div>
                    <div id="kpiVel" class="font-mono-tech text-xs sm:text-base font-bold text-white">7.592 km/s</div>
                </div>
                <div class="h-6 w-px bg-slate-800"></div>
                <div class="text-left sm:text-right">
                    <div class="text-[9px] sm:text-[10px] font-mono-tech text-slate-500">THRUST</div>
                    <div id="kpiThrust" class="font-mono-tech text-xs sm:text-base font-bold text-purple-400">424.6 kN</div>
                </div>
                <div class="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-400/40 text-emerald-300 text-xs font-mono-tech">
                    <span class="ping-dot w-2 h-2 rounded-full bg-emerald-400 inline-block"></span>
                    LIVE
                </div>
            </div>
        </header>

        <!-- GRID BODY -->
        <section class="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-3 min-h-0">

            <!-- ORBITAL GLOBE -->
            <div class="glass-panel lg:col-span-5 p-4 flex flex-col justify-between min-h-[280px]">
                <div class="flex items-center justify-between">
                    <h2 class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">🌐 ORBITAL TRAJECTORY VECTOR</h2>
                    <span class="text-[11px] font-mono-tech text-slate-400">INC: 51.6°</span>
                </div>
                <div class="flex-1 flex items-center justify-center">
                    <canvas id="globeCanvas"></canvas>
                </div>
                <div class="grid grid-cols-3 gap-2 text-center font-mono-tech text-xs pt-2 border-t border-slate-800/80">
                    <div><div class="text-[10px] text-slate-500">APOGEE</div><div class="text-cyan-300">548.2 km</div></div>
                    <div><div class="text-[10px] text-slate-500">PERIGEE</div><div class="text-cyan-300">537.5 km</div></div>
                    <div><div class="text-[10px] text-slate-500">PERIOD</div><div class="text-purple-300">95.4 min</div></div>
                </div>
            </div>

            <!-- PROPULSION CHART -->
            <div class="glass-panel lg:col-span-7 p-4 flex flex-col min-h-[280px]">
                <div class="flex items-center justify-between mb-2">
                    <h2 class="font-orbitron text-xs font-bold tracking-wider text-purple-300">⚡ PROPULSION &amp; THERMAL TELEMETRY</h2>
                    <div class="flex items-center gap-4 text-[11px] font-mono-tech">
                        <span class="text-cyan-300">● Thrust (kN)</span>
                        <span class="text-purple-300">● Core Flux (K)</span>
                    </div>
                </div>
                <div class="flex-1 min-h-[200px]">
                    <canvas id="propulsionChart"></canvas>
                </div>
            </div>

            <!-- MISSION PIPELINE -->
            <div class="glass-panel lg:col-span-5 p-4 flex flex-col justify-center gap-3">
                <h2 class="font-orbitron text-xs font-bold tracking-wider text-white">🚀 MISSION PIPELINE</h2>
                <div class="space-y-2.5 text-xs font-mono-tech">
                    <div>
                        <div class="flex justify-between mb-1"><span>Project Helios (Solar Sail)</span><span class="text-cyan-400">88%</span></div>
                        <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-cyan-400" style="width:88%"></div></div>
                    </div>
                    <div>
                        <div class="flex justify-between mb-1"><span>Valkyrie Heavy Lift</span><span class="text-purple-400">64%</span></div>
                        <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-purple-400" style="width:64%"></div></div>
                    </div>
                    <div>
                        <div class="flex justify-between mb-1"><span>Lunar Relay Constellation</span><span class="text-cyan-300">42%</span></div>
                        <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-cyan-300" style="width:42%"></div></div>
                    </div>
                    <div>
                        <div class="flex justify-between mb-1"><span>Cryo-Plasma Thruster</span><span class="text-pink-400">19%</span></div>
                        <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-pink-400" style="width:19%"></div></div>
                    </div>
                </div>
            </div>

            <!-- RELAY NODES -->
            <div class="glass-panel lg:col-span-3 p-4 flex flex-col justify-between gap-2">
                <div class="flex items-center justify-between">
                    <h2 class="font-orbitron text-xs font-bold tracking-wider text-cyan-300">📡 GLOBAL RELAY NODES</h2>
                    <span class="text-[10px] font-mono-tech text-emerald-400">5/5 ONLINE</span>
                </div>
                <ul class="space-y-2 text-xs font-mono-tech">
                    <li class="flex justify-between"><span class="text-slate-300">GOLDSTONE</span><span class="text-emerald-400">● LOCK</span></li>
                    <li class="flex justify-between"><span class="text-slate-300">SVALBARD</span><span class="text-emerald-400">● LOCK</span></li>
                    <li class="flex justify-between"><span class="text-slate-300">KOUROU</span><span class="text-emerald-400">● LOCK</span></li>
                    <li class="flex justify-between"><span class="text-slate-300">KL-RELAY</span><span class="text-emerald-400">● LOCK</span></li>
                    <li class="flex justify-between"><span class="text-slate-300">CANBERRA</span><span class="text-emerald-400">● LOCK</span></li>
                </ul>
            </div>

            <!-- ALERTS -->
            <div class="glass-panel lg:col-span-4 p-4 flex flex-col justify-between overflow-y-auto">
                <h2 class="font-orbitron text-xs font-bold tracking-wider text-amber-300 mb-2">⚠️ TELEMETRY ALERTS</h2>
                <div class="space-y-2 text-xs font-mono-tech">
                    <div class="p-2 rounded bg-rose-500/10 border border-rose-500/30">
                        <div class="text-rose-300 font-bold">[CRIT-04] GYRO HARMONIC</div>
                        <div class="text-slate-400 text-[11px]">Reaction Wheel #2 +1.4σ drift. Auto-dampening active.</div>
                    </div>
                    <div class="p-2 rounded bg-amber-500/10 border border-amber-500/30">
                        <div class="text-amber-300 font-bold">[WARN-12] SOLAR FLUX KP-5</div>
                        <div class="text-slate-400 text-[11px]">Geomagnetic wave window in 02h 14m.</div>
                    </div>
                    <div class="p-2 rounded bg-cyan-500/10 border border-cyan-500/30">
                        <div class="text-cyan-300 font-bold">[SYNC-89] KA-BAND LOCK</div>
                        <div class="text-slate-400 text-[11px]">Packet integrity verified via Kuala Lumpur Relay.</div>
                    </div>
                </div>
            </div>

        </section>
    </main>

<script>
// Mobile Drawer Toggle
function toggleSidebar() {
    const drawer = document.getElementById('sidebarDrawer');
    const backdrop = document.getElementById('mobileBackdrop');
    const isClosed = drawer.classList.contains('-translate-x-[115%]');
    if (isClosed) {
        drawer.classList.remove('-translate-x-[115%]');
        backdrop.classList.remove('hidden');
    } else {
        drawer.classList.add('-translate-x-[115%]');
        backdrop.classList.add('hidden');
    }
}

// UTC Clock
function updateClock() {
    document.getElementById('utcClock').textContent = new Date().toISOString().substring(11, 19);
}
updateClock();
setInterval(updateClock, 1000);

// Navigation & Controls
function setModule(btn, name) {
    document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('moduleTag').textContent = name;
    if (window.innerWidth < 1024) toggleSidebar();
}
function switchSatellite() {
    const sel = document.getElementById('satSelect');
    document.getElementById('activeSatLabel').textContent = sel.options[sel.selectedIndex].text;
}
let intervalMs = 1200;
function updateSpeed() {
    const val = document.getElementById('simSpeed').value;
    const labels = ['PAUSED', '1.0x', '2.5x'];
    document.getElementById('rateLabel').textContent = labels[val];
    intervalMs = val === '0' ? 0 : (val === '1' ? 1200 : 450);
}

// 3D Wireframe Globe Canvas
const globeCanvas = document.getElementById('globeCanvas');
const gCtx = globeCanvas.getContext('2d');
globeCanvas.width = 210;
globeCanvas.height = 210;
let rot = 0;
function drawGlobe() {
    const w = globeCanvas.width, h = globeCanvas.height;
    const cx = w / 2, cy = h / 2, r = 74;
    gCtx.clearRect(0, 0, w, h);

    const grad = gCtx.createRadialGradient(cx, cy, r * 0.4, cx, cy, r * 1.25);
    grad.addColorStop(0, 'rgba(0, 240, 255, 0.12)');
    grad.addColorStop(1, 'transparent');
    gCtx.fillStyle = grad;
    gCtx.beginPath(); gCtx.arc(cx, cy, r * 1.25, 0, Math.PI * 2); gCtx.fill();

    gCtx.strokeStyle = 'rgba(0, 240, 255, 0.45)';
    gCtx.lineWidth = 1.5;
    gCtx.beginPath(); gCtx.arc(cx, cy, r, 0, Math.PI * 2); gCtx.stroke();

    for (let i = 0; i < 6; i++) {
        const angle = rot + (i * Math.PI) / 6;
        const rx = Math.abs(Math.cos(angle)) * r;
        gCtx.strokeStyle = 'rgba(0, 240, 255, 0.16)';
        gCtx.lineWidth = 1;
        gCtx.beginPath(); gCtx.ellipse(cx, cy, rx, r, 0, 0, Math.PI * 2); gCtx.stroke();
    }
    [-0.5, 0, 0.5].forEach(lat => {
        const y = cy + lat * r;
        const rw = Math.sqrt(1 - lat * lat) * r;
        gCtx.beginPath(); gCtx.ellipse(cx, y, rw, rw * 0.25, 0, 0, Math.PI * 2); gCtx.stroke();
    });

    gCtx.save();
    gCtx.translate(cx, cy);
    gCtx.rotate(-0.42);
    gCtx.strokeStyle = '#b537f2';
    gCtx.lineWidth = 1.8;
    gCtx.beginPath(); gCtx.ellipse(0, 0, r * 1.25, r * 0.36, 0, 0, Math.PI * 2); gCtx.stroke();
    const satX = Math.cos(rot * 2) * (r * 1.25);
    const satY = Math.sin(rot * 2) * (r * 0.36);
    gCtx.fillStyle = '#00f0ff';
    gCtx.shadowColor = '#00f0ff';
    gCtx.shadowBlur = 10;
    gCtx.beginPath(); gCtx.arc(satX, satY, 4.5, 0, Math.PI * 2); gCtx.fill();
    gCtx.restore();

    if (intervalMs > 0) rot += 0.012;
    requestAnimationFrame(drawGlobe);
}
drawGlobe();

// Propulsion Chart.js
const ctx = document.getElementById('propulsionChart').getContext('2d');
const labels = Array.from({length: 18}, (_, i) => `T-${17 - i}m`);
const thrustData = [412, 415, 418, 414, 420, 425, 422, 428, 431, 427, 424, 429, 433, 430, 426, 422, 425, 424.6];
const fluxData = [380, 382, 385, 384, 388, 390, 392, 395, 394, 391, 389, 393, 396, 398, 395, 392, 393, 394.2];
const chart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: labels,
        datasets: [
            {
                label: 'Thrust (kN)',
                data: thrustData,
                borderColor: '#00f0ff',
                backgroundColor: 'rgba(0, 240, 255, 0.12)',
                borderWidth: 2.5,
                tension: 0.4,
                fill: true,
                pointRadius: 2
            },
            {
                label: 'Core Flux (K)',
                data: fluxData,
                borderColor: '#b537f2',
                borderWidth: 2,
                borderDash: [5, 5],
                tension: 0.4,
                pointRadius: 0
            }
        ]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
            x: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 10 } } },
            y: { grid: { color: 'rgba(255,255,255,0.04)' }, ticks: { color: '#64748b', font: { family: 'JetBrains Mono', size: 10 } }, min: 350, max: 450 }
        }
    }
});

// Live Telemetry Ticker
setInterval(() => {
    if (intervalMs === 0) return;
    const newThrust = +(424 + (Math.random() - 0.48) * 6).toFixed(1);
    const newFlux = +(394 + (Math.random() - 0.48) * 8).toFixed(1);
    const newAlt = +(542.8 + (Math.random() - 0.5) * 0.3).toFixed(2);
    const newVel = +(7.592 + (Math.random() - 0.5) * 0.006).toFixed(3);
    document.getElementById('kpiThrust').textContent = `${newThrust} kN`;
    document.getElementById('kpiAlt').textContent = `${newAlt} km`;
    document.getElementById('kpiVel').textContent = `${newVel} km/s`;
    chart.data.datasets[0].data.shift();
    chart.data.datasets[0].data.push(newThrust);
    chart.data.datasets[1].data.shift();
    chart.data.datasets[1].data.push(newFlux);
    chart.update('none');
}, 1400);
</script>
</body>
</html>
"""
components.html(dashboard_html, height=900, scrolling=True)
