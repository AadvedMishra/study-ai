import runpy
import streamlit as st

# Execute the existing app on every Streamlit rerun, then add a subtle
# pointer-following light overlay above the full app page.
runpy.run_path("app.py")

st.html(
    """
    <div id="studymuse-cursor-glow" aria-hidden="true"></div>
    <style>
      #studymuse-cursor-glow {
        position: fixed;
        z-index: 9999;
        pointer-events: none;
        width: 440px;
        height: 440px;
        left: 0;
        top: 0;
        transform: translate(-50%, -50%);
        border-radius: 50%;
        background: radial-gradient(circle, rgba(151, 119, 255, .17) 0%, rgba(80, 175, 220, .09) 34%, rgba(80, 175, 220, 0) 72%);
        mix-blend-mode: screen;
        opacity: 0;
        transition: opacity .2s ease;
        will-change: left, top;
      }
      @media (prefers-reduced-motion: reduce) {
        #studymuse-cursor-glow { transition: none; }
      }
    </style>
    <script>
      (() => {
        const attach = () => {
          const glow = document.getElementById('studymuse-cursor-glow');
          if (!glow || glow.dataset.attached === 'true') return;
          glow.dataset.attached = 'true';
          window.addEventListener('pointermove', (event) => {
            glow.style.left = `${event.clientX}px`;
            glow.style.top = `${event.clientY}px`;
            glow.style.opacity = '1';
          }, { passive: true });
          window.addEventListener('pointerleave', () => { glow.style.opacity = '0'; });
        };
        attach();
        setTimeout(attach, 250);
      })();
    </script>
    """,
    unsafe_allow_javascript=True,
)
