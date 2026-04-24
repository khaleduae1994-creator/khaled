const fs = require('fs');
const path = require('path');

const outputDir = path.join(__dirname, 'gym_images');
if (!fs.existsSync(outputDir)) fs.mkdirSync(outputDir);

// ─── 1. Dumbbell ─────────────────────────────────────────────────────────────
const dumbbell = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200" width="400" height="200">
  <defs>
    <linearGradient id="bg1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1a1a2e"/>
      <stop offset="100%" style="stop-color:#16213e"/>
    </linearGradient>
    <linearGradient id="metal" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#c0c0c0"/>
      <stop offset="50%" style="stop-color:#808080"/>
      <stop offset="100%" style="stop-color:#404040"/>
    </linearGradient>
    <linearGradient id="plate" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#e94560"/>
      <stop offset="100%" style="stop-color:#a01030"/>
    </linearGradient>
  </defs>
  <!-- Background -->
  <rect width="400" height="200" fill="url(#bg1)" rx="16"/>
  <!-- Title -->
  <text x="200" y="30" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="18" fill="#e94560" font-weight="bold" letter-spacing="3">STRENGTH TRAINING</text>

  <!-- Left plates -->
  <rect x="32"  y="68"  width="28" height="64" rx="5" fill="url(#plate)" stroke="#600020" stroke-width="2"/>
  <rect x="62"  y="76"  width="18" height="48" rx="4" fill="url(#plate)" stroke="#600020" stroke-width="2"/>

  <!-- Bar -->
  <rect x="80" y="93" width="240" height="14" rx="7" fill="url(#metal)" stroke="#303030" stroke-width="1"/>

  <!-- Right plates -->
  <rect x="320" y="76" width="18" height="48" rx="4" fill="url(#plate)" stroke="#600020" stroke-width="2"/>
  <rect x="340" y="68" width="28" height="64" rx="5" fill="url(#plate)" stroke="#600020" stroke-width="2"/>

  <!-- Collar bolts -->
  <circle cx="85"  cy="100" r="5" fill="#e0e0e0"/>
  <circle cx="315" cy="100" r="5" fill="#e0e0e0"/>

  <!-- Label -->
  <text x="200" y="175" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#aaaaaa">💪 Free Weights</text>
</svg>`;

// ─── 2. Barbell ──────────────────────────────────────────────────────────────
const barbell = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 220" width="500" height="220">
  <defs>
    <linearGradient id="bg2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0f3460"/>
      <stop offset="100%" style="stop-color:#16213e"/>
    </linearGradient>
    <linearGradient id="bar2" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#d4d4d4"/>
      <stop offset="50%" style="stop-color:#888"/>
      <stop offset="100%" style="stop-color:#333"/>
    </linearGradient>
    <linearGradient id="pl2" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#f5a623"/>
      <stop offset="100%" style="stop-color:#c07800"/>
    </linearGradient>
    <linearGradient id="pl3" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#4ecdc4"/>
      <stop offset="100%" style="stop-color:#1a8078"/>
    </linearGradient>
  </defs>
  <rect width="500" height="220" fill="url(#bg2)" rx="16"/>
  <text x="250" y="32" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="20" fill="#f5a623" font-weight="bold" letter-spacing="2">BARBELL STATION</text>

  <!-- Outer plates left -->
  <rect x="20"  y="60" width="32" height="100" rx="6" fill="url(#pl2)" stroke="#806000" stroke-width="2"/>
  <rect x="54"  y="72" width="22" height="76"  rx="5" fill="url(#pl3)" stroke="#0a4040" stroke-width="2"/>
  <rect x="78"  y="82" width="16" height="56"  rx="4" fill="url(#pl2)" stroke="#806000" stroke-width="2"/>

  <!-- Bar -->
  <rect x="94" y="104" width="312" height="12" rx="6" fill="url(#bar2)" stroke="#222" stroke-width="1"/>

  <!-- Outer plates right -->
  <rect x="406" y="82" width="16" height="56" rx="4" fill="url(#pl2)" stroke="#806000" stroke-width="2"/>
  <rect x="424" y="72" width="22" height="76" rx="5" fill="url(#pl3)" stroke="#0a4040" stroke-width="2"/>
  <rect x="448" y="60" width="32" height="100" rx="6" fill="url(#pl2)" stroke="#806000" stroke-width="2"/>

  <!-- Weight labels on big plates -->
  <text x="36"  y="115" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="10" fill="white" font-weight="bold">45</text>
  <text x="464" y="115" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="10" fill="white" font-weight="bold">45</text>

  <text x="250" y="190" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#aaaaaa">🏋️ Olympic Barbell — 225 lbs</text>
</svg>`;

// ─── 3. Kettlebell ───────────────────────────────────────────────────────────
const kettlebell = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 320" width="300" height="320">
  <defs>
    <linearGradient id="bg3" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1b1b2f"/>
      <stop offset="100%" style="stop-color:#2a1a4e"/>
    </linearGradient>
    <linearGradient id="kb" x1="20%" y1="0%" x2="80%" y2="100%">
      <stop offset="0%" style="stop-color:#555"/>
      <stop offset="40%" style="stop-color:#222"/>
      <stop offset="100%" style="stop-color:#111"/>
    </linearGradient>
    <radialGradient id="shine" cx="35%" cy="30%" r="50%">
      <stop offset="0%" style="stop-color:#888;stop-opacity:0.8"/>
      <stop offset="100%" style="stop-color:#111;stop-opacity:0"/>
    </radialGradient>
  </defs>
  <rect width="300" height="320" fill="url(#bg3)" rx="16"/>
  <text x="150" y="34" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="16" fill="#9b59b6" font-weight="bold" letter-spacing="2">KETTLEBELL</text>

  <!-- Handle arc -->
  <path d="M 100 130 Q 100 70 150 70 Q 200 70 200 130" stroke="url(#kb)" stroke-width="22" fill="none" stroke-linecap="round"/>
  <path d="M 100 130 Q 100 70 150 70 Q 200 70 200 130" stroke="url(#shine)" stroke-width="22" fill="none" stroke-linecap="round" opacity="0.4"/>

  <!-- Body -->
  <ellipse cx="150" cy="195" rx="72" ry="78" fill="url(#kb)"/>
  <ellipse cx="150" cy="195" rx="72" ry="78" fill="url(#shine)" opacity="0.3"/>

  <!-- Flat bottom -->
  <ellipse cx="150" cy="262" rx="55" ry="12" fill="#1a1a1a"/>

  <!-- Connecting neck -->
  <rect x="114" y="125" width="72" height="22" rx="4" fill="url(#kb)"/>

  <!-- Weight text -->
  <text x="150" y="205" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="26" fill="white" font-weight="bold">24</text>
  <text x="150" y="225" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#aaa">kg</text>

  <text x="150" y="295" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#aaaaaa">🔥 Functional Training</text>
</svg>`;

// ─── 4. Treadmill ────────────────────────────────────────────────────────────
const treadmill = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 280" width="460" height="280">
  <defs>
    <linearGradient id="bg4" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0d1117"/>
      <stop offset="100%" style="stop-color:#1a2332"/>
    </linearGradient>
    <linearGradient id="frame" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#3a3a3a"/>
      <stop offset="100%" style="stop-color:#111"/>
    </linearGradient>
    <linearGradient id="belt" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#2c2c2c"/>
      <stop offset="50%" style="stop-color:#1a1a1a"/>
      <stop offset="100%" style="stop-color:#0a0a0a"/>
    </linearGradient>
    <linearGradient id="screen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#001a33"/>
      <stop offset="100%" style="stop-color:#003366"/>
    </linearGradient>
  </defs>
  <rect width="460" height="280" fill="url(#bg4)" rx="16"/>
  <text x="230" y="30" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="18" fill="#00d4ff" font-weight="bold" letter-spacing="3">CARDIO ZONE</text>

  <!-- Handles / uprights -->
  <rect x="100" y="55" width="12" height="130" rx="6" fill="url(#frame)"/>
  <rect x="348" y="55" width="12" height="130" rx="6" fill="url(#frame)"/>

  <!-- Handlebar -->
  <rect x="100" y="55" width="260" height="12" rx="6" fill="url(#frame)"/>
  <rect x="100" y="105" width="260" height="8" rx="4" fill="#2a2a2a"/>

  <!-- Display console -->
  <rect x="165" y="58" width="130" height="68" rx="8" fill="url(#screen)" stroke="#00d4ff" stroke-width="2"/>
  <text x="230" y="82" text-anchor="middle" font-family="monospace" font-size="10" fill="#00d4ff">SPEED: 10.5 km/h</text>
  <text x="230" y="96" text-anchor="middle" font-family="monospace" font-size="10" fill="#00ff88">TIME:  00:32:14</text>
  <text x="230" y="110" text-anchor="middle" font-family="monospace" font-size="10" fill="#ffaa00">CALS:  320 kcal</text>

  <!-- Belt platform -->
  <rect x="72" y="175" width="316" height="48" rx="10" fill="url(#belt)" stroke="#333" stroke-width="2"/>
  <!-- Belt stripes -->
  <line x1="110" y1="175" x2="110" y2="223" stroke="#333" stroke-width="2"/>
  <line x1="155" y1="175" x2="155" y2="223" stroke="#333" stroke-width="2"/>
  <line x1="200" y1="175" x2="200" y2="223" stroke="#333" stroke-width="2"/>
  <line x1="245" y1="175" x2="245" y2="223" stroke="#333" stroke-width="2"/>
  <line x1="290" y1="175" x2="290" y2="223" stroke="#333" stroke-width="2"/>
  <line x1="335" y1="175" x2="335" y2="223" stroke="#333" stroke-width="2"/>
  <!-- Rollers -->
  <ellipse cx="82"  cy="199" rx="12" ry="26" fill="#444" stroke="#666" stroke-width="2"/>
  <ellipse cx="378" cy="199" rx="12" ry="26" fill="#444" stroke="#666" stroke-width="2"/>

  <!-- Feet / base -->
  <rect x="65"  y="220" width="40" height="14" rx="5" fill="#222"/>
  <rect x="355" y="220" width="40" height="14" rx="5" fill="#222"/>

  <text x="230" y="258" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#aaaaaa">🏃 Treadmill — Cardio Machine</text>
</svg>`;

// ─── 5. Pull-up Bar ──────────────────────────────────────────────────────────
const pullupBar = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="400" height="300">
  <defs>
    <linearGradient id="bg5" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0a0a0a"/>
      <stop offset="100%" style="stop-color:#1a1a2e"/>
    </linearGradient>
    <linearGradient id="steel" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#c8c8c8"/>
      <stop offset="45%" style="stop-color:#888"/>
      <stop offset="100%" style="stop-color:#333"/>
    </linearGradient>
    <linearGradient id="body" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#e8c97a"/>
      <stop offset="100%" style="stop-color:#c8a050"/>
    </linearGradient>
  </defs>
  <rect width="400" height="300" fill="url(#bg5)" rx="16"/>
  <text x="200" y="32" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="17" fill="#f0c040" font-weight="bold" letter-spacing="2">PULL-UP STATION</text>

  <!-- Left upright -->
  <rect x="50" y="60" width="18" height="200" rx="9" fill="url(#steel)"/>
  <!-- Right upright -->
  <rect x="332" y="60" width="18" height="200" rx="9" fill="url(#steel)"/>

  <!-- Horizontal bar -->
  <rect x="50" y="60" width="300" height="18" rx="9" fill="url(#steel)"/>

  <!-- Angled braces -->
  <line x1="68"  y1="78"  x2="68"  y2="140" stroke="#666" stroke-width="6" stroke-linecap="round"/>
  <line x1="332" y1="78"  x2="332" y2="140" stroke="#666" stroke-width="6" stroke-linecap="round"/>

  <!-- Athlete silhouette (stick figure hanging) -->
  <!-- Hands -->
  <circle cx="145" cy="80" r="7" fill="#e8c97a" stroke="#c8a050" stroke-width="2"/>
  <circle cx="255" cy="80" r="7" fill="#e8c97a" stroke="#c8a050" stroke-width="2"/>
  <!-- Arms -->
  <line x1="145" y1="87" x2="155" y2="115" stroke="url(#body)" stroke-width="6" stroke-linecap="round"/>
  <line x1="255" y1="87" x2="245" y2="115" stroke="url(#body)" stroke-width="6" stroke-linecap="round"/>
  <!-- Torso -->
  <line x1="155" y1="115" x2="245" y2="115" stroke="url(#body)" stroke-width="7" stroke-linecap="round"/>
  <line x1="200" y1="115" x2="200" y2="185" stroke="url(#body)" stroke-width="7" stroke-linecap="round"/>
  <!-- Head -->
  <circle cx="200" cy="103" r="14" fill="url(#body)" stroke="#c8a050" stroke-width="2"/>
  <!-- Legs -->
  <line x1="200" y1="185" x2="178" y2="230" stroke="url(#body)" stroke-width="6" stroke-linecap="round"/>
  <line x1="200" y1="185" x2="222" y2="230" stroke="url(#body)" stroke-width="6" stroke-linecap="round"/>

  <text x="200" y="272" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#aaaaaa">💪 Bodyweight Training</text>
</svg>`;

// ─── 6. Gym Badge / Logo ─────────────────────────────────────────────────────
const gymBadge = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">
  <defs>
    <linearGradient id="bg6" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1a0533"/>
      <stop offset="100%" style="stop-color:#0d1117"/>
    </linearGradient>
    <linearGradient id="hexGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#e94560"/>
      <stop offset="100%" style="stop-color:#8b0000"/>
    </linearGradient>
    <linearGradient id="innerHex" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#2a0a44"/>
      <stop offset="100%" style="stop-color:#1a0533"/>
    </linearGradient>
  </defs>
  <rect width="300" height="300" fill="url(#bg6)" rx="16"/>

  <!-- Outer hexagon -->
  <polygon points="150,18 252,75 252,189 150,246 48,189 48,75" fill="url(#hexGrad)" stroke="#ff6b6b" stroke-width="3"/>
  <!-- Inner hexagon -->
  <polygon points="150,40 232,87 232,181 150,228 68,181 68,87" fill="url(#innerHex)" stroke="#e94560" stroke-width="2"/>

  <!-- Lightning bolt -->
  <polygon points="165,68 138,148 158,148 135,228 180,138 158,138 178,68" fill="#f5a623" stroke="#c07800" stroke-width="1.5"/>

  <!-- GYM text -->
  <text x="150" y="272" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="22" fill="#e94560" font-weight="bold" letter-spacing="6">IRON GYM</text>
</svg>`;

// ─── 7. Gym Schedule / Poster ────────────────────────────────────────────────
const gymPoster = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 520" width="420" height="520">
  <defs>
    <linearGradient id="bg7" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0a0a0a"/>
      <stop offset="100%" style="stop-color:#1c0030"/>
    </linearGradient>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#e94560"/>
      <stop offset="100%" style="stop-color:#f5a623"/>
    </linearGradient>
  </defs>
  <rect width="420" height="520" fill="url(#bg7)" rx="16"/>

  <!-- Header bar -->
  <rect x="0" y="0" width="420" height="80" rx="16" fill="url(#accent)"/>
  <rect x="0" y="60" width="420" height="20" fill="url(#accent)" opacity="0.5"/>
  <text x="210" y="48" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="28" fill="white" font-weight="bold" letter-spacing="4">IRON GYM</text>

  <!-- Tagline -->
  <text x="210" y="108" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#e94560" letter-spacing="3">NO LIMITS. NO EXCUSES.</text>

  <!-- Divider -->
  <rect x="30" y="120" width="360" height="3" rx="2" fill="url(#accent)"/>

  <!-- Class Schedule -->
  <text x="210" y="152" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="16" fill="white" letter-spacing="2">WEEKLY CLASS SCHEDULE</text>

  <!-- Days -->
  ${[
    ['MON', 'CrossFit HIIT',      '06:00 AM', '#e94560'],
    ['TUE', 'Powerlifting',       '07:00 AM', '#f5a623'],
    ['WED', 'Yoga & Stretch',     '06:30 AM', '#4ecdc4'],
    ['THU', 'Kettlebell Circuit', '07:00 AM', '#9b59b6'],
    ['FRI', 'Heavy Barbell',      '06:00 AM', '#e94560'],
    ['SAT', 'Bootcamp',           '08:00 AM', '#f5a623'],
    ['SUN', 'Active Recovery',    '09:00 AM', '#4ecdc4'],
  ].map(([day, cls, time, color], i) => {
    const y = 185 + i * 40;
    return `
  <rect x="30" y="${y}" width="360" height="34" rx="8" fill="${color}" fill-opacity="0.12" stroke="${color}" stroke-width="1"/>
  <text x="50"  y="${y+22}" font-family="Arial Black,sans-serif" font-size="12" fill="${color}" font-weight="bold">${day}</text>
  <text x="105" y="${y+22}" font-family="Arial,sans-serif" font-size="13" fill="white">${cls}</text>
  <text x="355" y="${y+22}" text-anchor="end" font-family="monospace" font-size="11" fill="#aaa">${time}</text>`;
  }).join('')}

  <!-- Footer -->
  <rect x="30" y="472" width="360" height="3" rx="2" fill="url(#accent)"/>
  <text x="210" y="496" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#888">📍 123 Fitness Ave  •  📞 (555) 987-6543</text>
  <text x="210" y="512" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="#555">www.irongym.com</text>
</svg>`;

// ─── Write all files ──────────────────────────────────────────────────────────
const images = [
  ['01_dumbbell.svg',    dumbbell],
  ['02_barbell.svg',     barbell],
  ['03_kettlebell.svg',  kettlebell],
  ['04_treadmill.svg',   treadmill],
  ['05_pullup_bar.svg',  pullupBar],
  ['06_gym_badge.svg',   gymBadge],
  ['07_gym_poster.svg',  gymPoster],
];

images.forEach(([name, content]) => {
  const filePath = path.join(outputDir, name);
  fs.writeFileSync(filePath, content, 'utf8');
  console.log(`✅  Created: ${filePath}`);
});

console.log(`\n🎉  All ${images.length} gym images saved to: ${outputDir}`);
