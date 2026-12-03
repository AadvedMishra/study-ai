import runpy
import streamlit as st

# Execute the existing app on every Streamlit rerun, then add a
# slowly following cursor light that fades smoothly into the dark.
runpy.run_path("app.py")

st.html(
    """
    <div id="studymuse-cursor-glow" aria-hidden="true"></div>
    <style>
      #studymuse-cursor-glow {
        position: fixed;
        z-index: 9999;
        pointer-events: none;
        width: 560px;
        height: 560px;
        left: 50%;
        top: 50%;
        transform: translate(-50%, -50%) scale(.96);
        border-radius: 50%;
        background: radial-gradient(circle, rgba(151, 119, 255, .16) 0%, rgba(98, 171, 220, .10) 28%, rgba(45, 116, 156, .04) 48%, rgba(45, 116, 156, 0) 72%);
        mix-blend-mode: screen;
        opacity: 0;
        filter: blur(12px);
        transition: opacity 1.8s cubic-bezier(.22, 1, .36, 1),
                    transform 1.8s cubic-bezier(.22, 1, .36, 1);
        will-change: left, top, opacity, transform;
      }
      #studymuse-cursor-glow.is-active {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1);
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

          let targetX = window.innerWidth / 2;
          let targetY = window.innerHeight / 2;
          let currentX = targetX;
          let currentY = targetY;
          let leaveTimer;

          window.addEventListener('pointermove', (event) => {
            clearTimeout(leaveTimer);
            targetX = event.clientX;
            targetY = event.clientY;
            glow.classList.add('is-active');
          }, { passive: true });

          window.addEventListener('pointerleave', () => {
            leaveTimer = setTimeout(() => glow.classList.remove('is-active'), 900);
          });

          const animate = () => {
            currentX += (targetX - currentX) * 0.055;
            currentY += (targetY - currentY) * 0.055;
            glow.style.left = `${currentX}px`;
            glow.style.top = `${currentY}px`;
            requestAnimationFrame(animate);
          };

          requestAnimationFrame(animate);
        };

        attach();
        setTimeout(attach, 250);
      })();
    </script>
    """,
    unsafe_allow_javascript=True,
)
