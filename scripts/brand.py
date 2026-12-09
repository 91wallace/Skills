#!/usr/bin/env python3
"""Generate original vector identity assets. No external fonts or third-party artwork."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def banner(title, subtitle, label, footer, motion=False):
    title_size = 100 if motion else 118
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640" role="img" aria-labelledby="title desc">
<title id="title">{title} — {subtitle}</title><desc id="desc">Original technical identity: warm graphite, cream typography, terracotta mark and a sequence of transitioning interface states.</desc>
<rect width="1280" height="640" fill="#191c19"/>
<path d="M800 0V640M1120 0V640M0 500H1280" stroke="#333a31"/>
<rect x="64" y="54" width="42" height="42" rx="8" fill="#dfa17a"/>
<path d="M77 83L93 67M79 67H93V81" fill="none" stroke="#1e211a" stroke-width="3"/>
<text x="122" y="82" font-family="Arial,sans-serif" font-size="18" fill="#d4d9cd">91W / OPEN ENGINEERING</text>
<text x="66" y="188" font-family="Consolas,monospace" font-size="13" letter-spacing="3" fill="#b0bba6">{label}</text>
<text x="60" y="310" font-family="Arial,sans-serif" font-size="{title_size}" font-weight="600" letter-spacing="-5" fill="#eeeee6">{title}</text>
<text x="66" y="371" font-family="Arial,sans-serif" font-size="25" fill="#bbc5b1">{subtitle}</text>
<text x="66" y="425" font-family="Consolas,monospace" font-size="14" fill="#929d89">{'React / Next.js / Motion / CSS / WAAPI' if motion else 'One collection. Independent skills. Shared tooling.'}</text>
<g transform="translate(856 160)">
<text x="0" y="-25" font-family="Consolas,monospace" font-size="11" letter-spacing="2" fill="#a6b39a">{'STATE → TRANSITION' if motion else 'CONTEXT → CAPABILITY'}</text>
<rect x="0" y="0" width="260" height="68" rx="7" fill="#22281f" stroke="#46513c"/>
<rect x="15" y="15" width="38" height="38" rx="5" fill="#697c56"/>
<path d="M72 25H212M72 41H172" stroke="#859577" stroke-width="5"/>
<rect x="20" y="91" width="260" height="68" rx="7" fill="#293025" stroke="#687b55"/>
<rect x="35" y="106" width="38" height="38" rx="5" fill="#9eae85"/>
<path d="M92 116H232M92 132H192" stroke="#9eae85" stroke-width="5"/>
<rect x="40" y="182" width="260" height="68" rx="7" fill="#c9d2b8"/>
<rect x="55" y="197" width="38" height="38" rx="5" fill="#273020"/>
<path d="M112 207H252M112 223H212" stroke="#536344" stroke-width="5"/>
</g>
<text x="66" y="552" font-family="Consolas,monospace" font-size="12" letter-spacing="1" fill="#d2a283">{footer}</text>
<text x="66" y="583" font-family="Arial,sans-serif" font-size="15" fill="#9ea994">MIT licensed · Agent Skills Standard · Evidence over claims</text>
</svg>'''


def main():
    targets = [
        (ROOT / 'docs/assets/banner.svg', banner('Skills', 'Reusable skills for AI-assisted development.', 'AI AGENT SKILLS / CROSS-AGENT BY DESIGN', 'CODEX   /   CLAUDE CODE   /   ANTIGRAVITY   /   OPENCODE   /   HERMES')),
        (ROOT / 'Frontend-Motion/assets/banner.svg', banner('Frontend Motion', 'Deliberate animation. Existing interfaces.', 'FRONTEND ANIMATION / IMPLEMENTATION SKILL', 'SPRING PHYSICS   /   SHARED LAYOUT   /   REDUCED MOTION', motion=True)),
    ]
    for path, content in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        print(path.relative_to(ROOT))


if __name__ == '__main__':
    main()
