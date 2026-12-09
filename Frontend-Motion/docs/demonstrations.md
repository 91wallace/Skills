# Demonstration provenance

[Português](demonstrations.pt-BR.md) · [Skill](../README.md)

The README GIF is generated from [the committed React implementation](../examples/motion-lab/src.jsx), rendered in Chromium through Playwright. No external catalog animation or simulated UI image is used. The poster is a browser screenshot of the same implementation; banners are original static repository-native SVG graphics, not animation evidence.

Capture configuration: 960×600 viewport, 128 screenshots with a minimum 50 ms delay plus capture overhead, encoded to an 840×525 GIF using the measured sample intervals. The browser runs in real time so native Web Animations and Motion animations share the actual rendering timeline. A separate [WebM recording](../assets/motion-demo.webm) preserves the browser's video output. This produces a repeatable action sequence, not a frame-rate measurement. Actions select a tab, open and close the drawer, change tabs again and trigger/reset feedback. The implementation respects reduced motion in actual use; GitHub GIF playback has no application-level preference handling, so a [static alternative](../assets/demo-poster.png) is provided.

Reproduce with [the lab instructions](../examples/motion-lab/README.md), [capture.mjs](../examples/motion-lab/capture.mjs) and [render_media.py](../../scripts/render_media.py). Development output under `test-results/` is ignored; final media is committed under `assets/`.

The [capture metadata](../assets/capture.json) records the source SHA-256 and sample intervals. GIF encoders can merge repeated identical frames; the screenshot count therefore need not equal the number of encoded GIF frames. The WebM preserves actual video timing independently of GIF sampling.

Four Chromium tests cover drawer interruption/keyboard focus, tabs/status semantics, live reduced-motion preference changes and 390 px viewport overflow. Local execution passed after adding explicit `matchMedia` subscription: the installed Motion hook initializes the preference but does not itself rerender on later changes. This is a concrete integration decision supported by a failing-then-passing interaction test. Browser screenshots are visually reviewed at desktop and mobile sizes. This evidence does not certify every animation pattern or any unavailable agent.
