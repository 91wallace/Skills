#!/usr/bin/env python3
"""Render repo-native branding to social PNG; encode real captured browser frames."""
from pathlib import Path
import json
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1280, 'height': 640}, device_scale_factor=1)
        for source, target in [
            ('docs/assets/banner.svg', 'docs/assets/social-preview.png'),
            ('Frontend-Motion/assets/banner.svg', 'Frontend-Motion/assets/social-preview.png'),
        ]:
            page.goto((ROOT / source).as_uri())
            page.screenshot(path=str(ROOT / target))
            image = Image.open(ROOT / target)
            assert image.size == (1280, 640)
            assert (ROOT / target).stat().st_size < 1_000_000
            print(target)
        browser.close()
    capture = ROOT / 'Frontend-Motion/examples/motion-lab/test-results/capture'
    files = sorted(capture.glob('*.png'))
    if files:
        frames = [Image.open(path).convert('RGB').resize((840, 525)).quantize(colors=128) for path in files]
        target = ROOT / 'Frontend-Motion/assets/motion-demo.gif'
        timings = json.loads((capture / 'capture.json').read_text())['durations']
        frames[0].save(target, save_all=True, append_images=frames[1:], duration=timings, loop=0, optimize=False)
        print(f'{target.relative_to(ROOT)}: {len(frames)} real browser frames, {target.stat().st_size} bytes')


if __name__ == '__main__':
    main()
