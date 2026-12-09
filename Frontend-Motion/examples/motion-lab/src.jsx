import React, { useEffect, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { AnimatePresence, LayoutGroup, motion, useIsPresent, useReducedMotion } from 'motion/react';
import './style.css';

const spring = { type: 'spring', stiffness: 300, damping: 24 };
const sections = ['Inspect', 'Animate', 'Validate'];
const copy = [
  ['Understand the component.', 'Reuse its stack, semantics and motion conventions.'],
  ['Make the transition belong.', 'Adapt the interaction. Preserve the existing design.'],
  ['Verify the actual behavior.', 'Keyboard, reduced motion and rapid interruption.'],
];

function useLiveReducedMotion() {
  const initial = useReducedMotion();
  const [preference, setPreference] = useState(null);
  useEffect(() => {
    const media = window.matchMedia('(prefers-reduced-motion: reduce)');
    const update = () => setPreference(media.matches);
    update();
    media.addEventListener('change', update);
    return () => media.removeEventListener('change', update);
  }, []);
  return preference ?? initial;
}

function Drawer({ onClose, reduced }) {
  const isPresent = useIsPresent();
  const closeRef = useRef(null);
  useEffect(() => { closeRef.current?.focus({ preventScroll: true }); }, []);
  return (
    <motion.aside id="details-panel" aria-label="Animation details" inert={!isPresent}
      initial={{ x: reduced ? 0 : '105%', opacity: 0 }}
      animate={{ x: 0, opacity: 1 }} exit={{ x: reduced ? 0 : '105%', opacity: 0 }}
      transition={reduced ? { duration: 0 } : spring} className="drawer">
      <div className="drawer-heading"><span>Animation details</span><button ref={closeRef} aria-label="Close details" onClick={onClose}>×</button></div>
      <span className="small-label">MOTION REACT</span>
      <h3>A spring.<br />A clear state.</h3>
      <dl><div><dt>Stiffness</dt><dd>300</dd></div><div><dt>Damping</dt><dd>24</dd></div><div><dt>Interruptible</dt><dd>Yes</dd></div></dl>
      <p>Transform + opacity.<br />Keyboard and reduced motion included.</p>
    </motion.aside>
  );
}

function App() {
  const reduced = useLiveReducedMotion();
  const [open, setOpen] = useState(false);
  const [tab, setTab] = useState(0);
  const [saved, setSaved] = useState(false);
  const triggerRef = useRef(null);
  const transition = reduced ? { duration: 0 } : spring;
  function close() { setOpen(false); triggerRef.current?.focus({ preventScroll: true }); }
  useEffect(() => {
    if (!open) return;
    const handle = (event) => { if (event.key === 'Escape') close(); };
    window.addEventListener('keydown', handle);
    return () => window.removeEventListener('keydown', handle);
  }, [open]);
  return (
    <main>
      <header><a className="wordmark" href="#lab" aria-label="Frontend Motion lab"><span className="mark" aria-hidden="true">↗</span> frontend-motion<span className="wordmark-muted"> / implementation lab</span></a><span className="runtime">REACT + MOTION</span></header>
      <div className="intro"><div><span className="small-label">SMALL INTERACTIONS. DELIBERATE BEHAVIOR.</span><h1>State, in motion.</h1></div><p>Real components. Reversible transitions.<br />The interface stays yours.</p></div>
      <section id="lab" className="lab" aria-label="Animation demonstrations">
        <div className="workspace">
          <div className="case-title"><span>01 / SHARED SELECTION</span><span className="tag">layoutId</span></div>
          <LayoutGroup id="workflow">
            <div role="tablist" aria-label="Workflow" className="tabs">
              {sections.map((name, i) => <button role="tab" id={`tab-${i}`} key={name} aria-selected={tab === i} aria-controls={`panel-${i}`} tabIndex={tab === i ? 0 : -1}
                onKeyDown={(event) => {
                  let next;
                  if (event.key === 'ArrowRight') next = (i + 1) % sections.length;
                  if (event.key === 'ArrowLeft') next = (i + sections.length - 1) % sections.length;
                  if (event.key === 'Home') next = 0;
                  if (event.key === 'End') next = sections.length - 1;
                  if (next !== undefined) { event.preventDefault(); setTab(next); document.getElementById(`tab-${next}`).focus(); }
                }} onClick={() => setTab(i)}>
                {tab === i && <motion.span className="selection" layoutId="active-tab" transition={transition} />}
                <span>{name}</span>
              </button>)}
            </div>
          </LayoutGroup>
          <div role="tabpanel" tabIndex={0} aria-labelledby={`tab-${tab}`} id={`panel-${tab}`} className="tab-content"><h2>{copy[tab][0]}</h2><p>{copy[tab][1]}</p></div>
          <div className="case-title lower"><span>02 / STATE FEEDBACK</span><span className="tag">spring</span></div>
          <div className="feedback"><motion.button className="save" whileTap={reduced ? undefined : { scale: 0.96 }} transition={transition} onClick={() => setSaved(!saved)}>{saved ? 'Reset example' : 'Save interaction'}<span aria-hidden="true">↗</span></motion.button><span role="status">{saved ? '✓ Interaction saved' : 'Ready to test'}</span></div>
        </div>
        <div className="drawer-stage">
          <div className="case-title"><span>03 / REVERSIBLE DRAWER</span></div>
          <div className="empty-state"><div className="state-glyph" aria-hidden="true">⇄</div><p>Every transition<br />has a way back.</p><button ref={triggerRef} className="open" aria-expanded={open} aria-controls={open ? 'details-panel' : undefined} onClick={() => setOpen(v => !v)}>{open ? 'Hide details' : 'Open details'} <span aria-hidden="true">→</span></button></div>
          <AnimatePresence initial={false}>{open && <Drawer key="details" reduced={reduced} onClose={close} />}</AnimatePresence>
        </div>
      </section>
      <footer><span>Spring physics · shared layout · presence</span><span data-testid="motion-preference">{reduced ? 'Reduced motion: on' : 'Reduced motion: follows system'}</span></footer>
    </main>
  );
}

createRoot(document.getElementById('root')).render(<App />);
