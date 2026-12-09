# Animation patterns

Read the row relevant to the task, then the implementation notes for its technology.

| Component | Motion strategy | Behavior to preserve and verify |
| --- | --- | --- |
| Sidebar / drawer | Translate panel, fade backdrop; presence exit | Dialog primitive, Escape, focus trap/restore, inert background, scroll lock |
| Accordion / expanding menu | FLIP/layout or clipped inner reveal | aria-expanded/controls, hidden content unfocusable; prefer instant height + animated contents over per-frame layout |
| Modal / dialog / popover | Short fade/scale, persistent presence owner | Existing primitive handles focus and dismissal; exiting content must not become interactive |
| Page transition | Router-compatible keyed content with short fade | Navigation semantics, focus/title, scroll restoration; do not force remount of app state |
| Dropdown / tooltip | Anchored fade/translate | Correct positioning, keyboard and touch; tooltip is not interactive navigation |
| Cards / lists / tables | Stable keys, small stagger, layout transforms | Semantic table markup, virtualization, preserved selection; do not animate thousands of rows |
| Button / microinteraction | Spring press/hover transform | Native button, focus-visible and disabled state; hover must not be the only cue |
| Tabs / selection | Scoped layoutId indicator | Unique LayoutGroup per instance; roving focus and active panel semantics |
| Skeleton / loader | Subtle opacity loop or existing progress | aria-busy; static reduced-motion fallback; do not repeatedly announce each frame |
| Icon / notification | Presence, short transform/opacity | Live-region announcement independent of exit; dismissal and timeout remain operable |
| Drag / swipe / gestures | Constrained drag, velocity threshold | Pointer cancel, touch-action, scroll coexistence, keyboard buttons for equivalent action |
| Scroll | In-view reveal or scroll-linked transform | Content readable without JS; avoid scroll hijacking and reduced-motion parallax |
| State / entry / exit | Variants from current state, stable presence keys | Rapid reversal, no stale callbacks; reduced-motion completion independent of timers |
| Shared components | layout/layoutId + LayoutGroup | Stable identifiers, scroll offsets, simultaneous copies/crossfade, interrupted navigation |
| Vector animations | Rive state machine / Lottie segments | Real licensed local asset, static fallback, pause offscreen, bounded loops |

## React / Next.js / Motion

Reuse project variants and MotionConfig first. A typical reversible state uses declarative `animate` targets; stable keys prevent unnecessary remounts. Keep AnimatePresence mounted outside the conditional child; nested exits and `mode="wait"` affect coordination. Check supported APIs in the installed version rather than pasting latest examples blindly. `layout` measures layout and transforms between snapshots; it is not a free solution for continuous layout writes. Scope `layoutId` per repeated widget. In Next.js keep data/server components on the server; only motion interactions need a client component, and server/client initial output must agree.

`useReducedMotion()` can select immediate spatial targets with zero duration, plus a restrained opacity cue when appropriate. Disable auto-playing decorative loops, smooth scrolling and parallax. Reduced motion should retain visible state and all functionality.

## CSS / Tailwind / WAAPI

Reuse existing utilities/tokens; avoid `transition-all`. Tailwind arbitrary utilities must be statically discoverable. Use media queries for reduced motion, including disabling decorative keyframes and zeroing spatial transition durations. For WAAPI, feature-detect `Element.animate`, keep one animation handle per element, reverse or retarget from the current state, handle cancelled `finished` promises, and cancel/clean listeners on unmount. Subscribe to `matchMedia('(prefers-reduced-motion: reduce)')` changes when controlling imperative effects; guard SSR browser access. Do not replace semantic DOM with canvas.

## Rive / Lottie

Use the runtime already installed; lazy-load heavy runtimes only when visible and reserve dimensions to avoid layout shift. With Rive, document the asset path, artboard, state machine and inputs, and use supported runtime pause/dispose behavior. With Lottie, bound loops/segments and release runtime resources. Supply a text/static icon equivalent for informative content, hide decorative canvas/SVG from assistive technology, pause hidden-tab/offscreen playback and offer a static reduced-motion state. Never claim an absent placeholder asset is a finished vector animation.
