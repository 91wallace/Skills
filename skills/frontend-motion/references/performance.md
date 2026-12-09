# Performance and accessibility

## Rendering budget

- Prefer transform/opacity. GPU acceleration depends on browser, layers and effect; clip-path can repaint. Profile rather than claiming guaranteed GPU execution.
- Batch layout reads before writes. Avoid animating geometry per frame; FLIP uses discrete measurements and transforms. Measure only relevant elements.
- Keep blur, shadows and gradients static while animating a wrapper when possible. Limit large translucent layers and expensive masks on mobile.
- Motion values, CSS keyframes or WAAPI avoid per-frame React renders. Memoize only when measurements or existing conventions justify it. Clean observers, RAFs, listeners and animation handles on teardown.
- Use will-change briefly and sparingly; permanent layer promotion consumes memory. Bound staggers and concurrent effects; preserve list virtualization.
- Pause decorative animations offscreen and in hidden tabs. Lazy-load vector runtimes, optimize assets and reserve their dimensions. Verify on a narrow viewport and modest hardware when available.

## Accessible behavior

- Preserve semantic buttons, dialogs, menus, tablists and table markup. Prefer existing accessible primitives to reimplementing focus management.
- Preserve keyboard navigation, Escape/dismissal and focus-visible. Drag/swipe actions need a non-gesture alternative. Hover is optional enhancement.
- Exiting or clipped content must not remain focusable; manage inert/hidden through the existing primitive. Restore focus without relying only on delayed animation callbacks. Keep live-region announcements independent of visual presence.
- Honor prefers-reduced-motion and dynamic changes. Disable spatial/vestibular effects, parallax, auto-scroll and decorative loops; communicate state immediately. Avoid flashing and provide pause/stop controls for prolonged nonessential motion where required.
- Cancellation/reversal is a normal path: rapid open-close-open, route replacement, pointer cancellation, unmount and disabled controls must leave correct state and clean resources.

## Validation proportional to change

Run relevant repository checks. Test observable outcomes: rapid toggles settle to requested state, dismissed overlays return focus, exiting items are unfocusable, keyboard actions match pointer actions, reduced motion retains feedback, hydration succeeds. Reuse existing test/browser tools; do not add a new framework for a trivial reversible interaction. When browser access exists, inspect layout shifts, repeated rendering, dropped frames, layer/paint cost and mobile interaction. Report actual commands and observations, distinguishing code review from runtime verification. Do not claim universal 60 FPS, zero layout cost or successful tests on unavailable devices.
