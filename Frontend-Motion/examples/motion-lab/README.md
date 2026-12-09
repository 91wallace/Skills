# Frontend Motion implementation lab

[Português](README.pt-BR.md) · [Skill documentation](../../README.md)

A real React + Motion example used for the README recording. It implements a non-modal spring drawer, a shared `layoutId` tab indicator and button/status feedback. It includes arrow-key tab navigation, Escape/focus restoration, interruption, runtime reduced-motion changes and a narrow-screen layout.

## Run

Node 22.12+ and npm are required; the lockfile pins dependencies. Node 26 was used locally.

```sh
cd Frontend-Motion/examples/motion-lab
npm ci
npx playwright install chromium
npm run dev
```

Open the local address printed by Vite. The example runs independently; neither Node nor these frontend dependencies are needed to install/use the text skill.

## Verify

```sh
npm run build
npm test
```

Playwright starts Vite on `127.0.0.1:4173` and checks four actual behaviors: drawer reversal/focus, keyboard tabs/status, dynamic reduced motion and mobile overflow. Tests do not measure frame rate or constitute a complete accessibility audit. The drawer is non-modal, so background inertness/focus trapping is not part of its contract.

## Capture

In one terminal run `npm run dev -- --port 4173 --strictPort`. In another run `npm run capture`. This records real-time WebM video and captures 128 Chromium-rendered screenshots with a minimum 50 ms delay plus capture overhead. From the repository root, install optional media tooling with `python -m pip install -r scripts/requirements-media.txt`, then run `python scripts/render_media.py` to encode the GIF using measured sample intervals. Capture runs after tests because Playwright clears `test-results/` on a new test run.

Source: [src.jsx](src.jsx) · [Browser tests](tests/interactions.spec.js) · [Capture script](capture.mjs) · [Provenance](../../docs/demonstrations.md).

Original code is [MIT](../../LICENSE). Dependencies retain their own licenses; consult `package-lock.json` and package notices.
