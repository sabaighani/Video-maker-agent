import React from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const BG = "#080A12";
const WHITE = "#F8FAFC";
const MUTED = "#8B93A7";
const ACCENT = "#7C3AED";
const CYAN = "#22D3EE";
const PINK = "#EC4899";

const ease = (frame: number, start: number, end: number) =>
  interpolate(frame, [start, end], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

const fade = (frame: number, start: number, end: number) =>
  interpolate(frame, [start, end], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

const GlassCard: React.FC<{
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ children, style }) => (
  <div
    style={{
      background: "rgba(255,255,255,0.055)",
      border: "1px solid rgba(255,255,255,0.10)",
      borderRadius: 28,
      backdropFilter: "blur(18px)",
      boxShadow: "0 24px 80px rgba(0,0,0,0.28)",
      ...style,
    }}
  >
    {children}
  </div>
);

export const PersianDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const t = frame / fps;

  // ------------------------------------------------------------
  // Scene 1 — Hook: 0–3 sec
  // ------------------------------------------------------------
  const hookProgress = spring({
    frame,
    fps,
    config: { damping: 14, stiffness: 120, mass: 0.8 },
  });

  const hookY = interpolate(hookProgress, [0, 1], [90, 0]);
  const hookOpacity = interpolate(hookProgress, [0, 1], [0, 1]);

  // ------------------------------------------------------------
  // Scene 2 — Feed / reward loop: 3–6 sec
  // ------------------------------------------------------------
  const scene2 = ease(frame, 90, 110);
  const scene2Out = 1 - ease(frame, 170, 185);

  // ------------------------------------------------------------
  // Scene 3 — Brain loop: 6–9 sec
  // ------------------------------------------------------------
  const scene3 = ease(frame, 180, 200);
  const scene3Out = 1 - ease(frame, 260, 275);

  // ------------------------------------------------------------
  // Scene 4 — Punchline: 9–12 sec
  // ------------------------------------------------------------
  const scene4 = ease(frame, 270, 290);

  const pulse = 1 + Math.sin(frame / 7) * 0.018;
  const orbit = frame * 1.6;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: BG,
        color: WHITE,
        fontFamily:
          "Tahoma, 'Segoe UI', Arial, sans-serif",
        overflow: "hidden",
        direction: "rtl",
      }}
    >
      {/* Background grid */}
      <AbsoluteFill
        style={{
          opacity: 0.16,
          backgroundImage:
            "linear-gradient(rgba(255,255,255,0.055) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.055) 1px, transparent 1px)",
          backgroundSize: "72px 72px",
          transform: `translateY(${-(frame % 72)}px)`,
        }}
      />

      {/* Ambient glow */}
      <div
        style={{
          position: "absolute",
          width: 760,
          height: 760,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${ACCENT}45 0%, transparent 68%)`,
          filter: "blur(50px)",
          left: -260,
          top: 180,
          opacity: 0.65,
        }}
      />

      <div
        style={{
          position: "absolute",
          width: 620,
          height: 620,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${CYAN}32 0%, transparent 68%)`,
          filter: "blur(60px)",
          right: -250,
          bottom: 120,
          opacity: 0.55,
        }}
      />

      {/* Top label */}
      <div
        style={{
          position: "absolute",
          top: 74,
          right: 70,
          left: 70,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          opacity: 0.72,
          fontSize: 24,
          letterSpacing: 1,
        }}
      >
        <span>BEHAVIOR / 001</span>
        <span style={{ color: CYAN }}>●</span>
      </div>

      {/* ========================================================
          SCENE 1
         ======================================================== */}
      {t < 3.25 && (
        <div
          style={{
            position: "absolute",
            inset: 0,
            opacity: hookOpacity,
            transform: `translateY(${hookY}px)`,
            display: "flex",
            flexDirection: "column",
            justifyContent: "center",
            alignItems: "center",
            padding: 70,
            textAlign: "center",
          }}
        >
          <div
            style={{
              fontSize: 28,
              color: CYAN,
              marginBottom: 34,
              fontWeight: 700,
            }}
          >
            یه سؤال ساده...
          </div>

          <div
            style={{
              fontSize: 78,
              lineHeight: 1.18,
              fontWeight: 900,
              maxWidth: 900,
            }}
          >
            چرا نمی‌تونی
            <br />
            <span
              style={{
                color: WHITE,
                background:
                  "linear-gradient(90deg, #22D3EE, #7C3AED, #EC4899)",
                WebkitBackgroundClip: "text",
                WebkitTextFillColor: "transparent",
              }}
            >
              اسکرول کردن
            </span>
            <br />
            رو متوقف کنی؟
          </div>

          <div
            style={{
              marginTop: 55,
              width: 230,
              height: 6,
              borderRadius: 20,
              background:
                "linear-gradient(90deg, #22D3EE, #7C3AED, #EC4899)",
              transform: `scaleX(${interpolate(
                hookProgress,
                [0, 1],
                [0, 1]
              )})`,
            }}
          />
        </div>
      )}

      {/* ========================================================
          SCENE 2 — PHONE / FEED
         ======================================================== */}
      {t >= 2.75 && t < 6.25 && (
        <div
          style={{
            position: "absolute",
            inset: 0,
            opacity: scene2 * scene2Out,
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 230,
              left: 100,
              fontSize: 26,
              color: MUTED,
            }}
          >
            01 / THE LOOP
          </div>

          <div
            style={{
              position: "absolute",
              top: 360,
              left: "50%",
              transform: "translateX(-50%)",
              width: 520,
              height: 920,
              borderRadius: 55,
              border: "3px solid rgba(255,255,255,0.16)",
              background: "#0D101A",
              boxShadow:
                "0 40px 120px rgba(0,0,0,0.55)",
              overflow: "hidden",
            }}
          >
            <div
              style={{
                height: 80,
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                padding: "0 30px",
                borderBottom:
                  "1px solid rgba(255,255,255,0.08)",
                color: MUTED,
                fontSize: 21,
              }}
            >
              <span>9:41</span>
              <span>● ● ●</span>
            </div>

            <div
              style={{
                padding: 24,
                transform: `translateY(${-(frame % 105) * 1.6}px)`,
              }}
            >
              {[0, 1, 2, 3, 4].map((i) => (
                <GlassCard
                  key={i}
                  style={{
                    height: 210,
                    marginBottom: 22,
                    padding: 22,
                  }}
                >
                  <div
                    style={{
                      height: 105,
                      borderRadius: 18,
                      background:
                        i % 2 === 0
                          ? "linear-gradient(135deg,#7C3AED,#EC4899)"
                          : "linear-gradient(135deg,#0E7490,#22D3EE)",
                    }}
                  />
                  <div
                    style={{
                      marginTop: 16,
                      height: 14,
                      width: `${65 + i * 5}%`,
                      borderRadius: 10,
                      background: "rgba(255,255,255,0.16)",
                    }}
                  />
                  <div
                    style={{
                      marginTop: 10,
                      height: 10,
                      width: "42%",
                      borderRadius: 10,
                      background: "rgba(255,255,255,0.08)",
                    }}
                  />
                </GlassCard>
              ))}
            </div>
          </div>

          <div
            style={{
              position: "absolute",
              right: 80,
              bottom: 300,
              width: 350,
              fontSize: 48,
              lineHeight: 1.25,
              fontWeight: 800,
            }}
          >
            مغزت دنبال
            <br />
            <span style={{ color: CYAN }}>پاداش بعدیه.</span>
          </div>
        </div>
      )}

      {/* ========================================================
          SCENE 3 — REWARD LOOP
         ======================================================== */}
      {t >= 6 && t < 9.25 && (
        <div
          style={{
            position: "absolute",
            inset: 0,
            opacity: scene3 * scene3Out,
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 250,
              right: 80,
              fontSize: 25,
              color: MUTED,
            }}
          >
            02 / REWARD LOOP
          </div>

          <div
            style={{
              position: "absolute",
              inset: 0,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            <div
              style={{
                position: "relative",
                width: 720,
                height: 720,
              }}
            >
              {/* orbit */}
              <div
                style={{
                  position: "absolute",
                  inset: 30,
                  border:
                    "2px dashed rgba(255,255,255,0.14)",
                  borderRadius: "50%",
                  transform: `rotate(${orbit}deg)`,
                }}
              />

              {[
                ["اسکرول", CYAN, 0],
                ["انتظار", ACCENT, 90],
                ["پاداش", PINK, 180],
                ["دوباره", "#F59E0B", 270],
              ].map(([label, color, angle], i) => {
                const a = (Number(angle) * Math.PI) / 180;
                const x = Math.cos(a) * 270;
                const y = Math.sin(a) * 270;

                return (
                  <div
                    key={i}
                    style={{
                      position: "absolute",
                      left: "50%",
                      top: "50%",
                      width: 190,
                      height: 190,
                      marginLeft: -95,
                      marginTop: -95,
                      transform: `translate(${x}px, ${y}px)`,
                    }}
                  >
                    <GlassCard
                      style={{
                        width: "100%",
                        height: "100%",
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        fontSize: 30,
                        fontWeight: 800,
                        borderColor: `${color}66`,
                        boxShadow: `0 0 50px ${color}18`,
                      }}
                    >
                      {label}
                    </GlassCard>
                  </div>
                );
              })}

              <div
                style={{
                  position: "absolute",
                  left: "50%",
                  top: "50%",
                  width: 240,
                  height: 240,
                  marginLeft: -120,
                  marginTop: -120,
                  borderRadius: "50%",
                  background:
                    "radial-gradient(circle, rgba(124,58,237,0.42), rgba(8,10,18,0.9) 68%)",
                  border:
                    "1px solid rgba(255,255,255,0.14)",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  textAlign: "center",
                  fontSize: 27,
                  fontWeight: 800,
                  transform: `scale(${pulse})`,
                }}
              >
                مغز
                <br />
                دوباره می‌خواد
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ========================================================
          SCENE 4 — PUNCHLINE
         ======================================================== */}
      {t >= 8.9 && (
        <div
          style={{
            position: "absolute",
            inset: 0,
            opacity: scene4,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            textAlign: "center",
            padding: 70,
          }}
        >
          <div
            style={{
              fontSize: 25,
              color: CYAN,
              marginBottom: 42,
              letterSpacing: 2,
            }}
          >
            THE TRICK
          </div>

          <div
            style={{
              fontSize: 82,
              lineHeight: 1.2,
              fontWeight: 900,
              maxWidth: 900,
              transform: `scale(${interpolate(
                scene4,
                [0, 1],
                [0.88, 1]
              )})`,
            }}
          >
            مشکل
            <span style={{ color: PINK }}> اراده </span>
            نیست.
            <br />
            <span
              style={{
                color: WHITE,
                background:
                  "linear-gradient(90deg,#22D3EE,#7C3AED)",
                WebkitBackgroundClip: "text",
                WebkitTextFillColor: "transparent",
              }}
            >
              طراحی شده‌ای که ادامه بدی.
            </span>
          </div>

          <div
            style={{
              marginTop: 65,
              fontSize: 24,
              color: MUTED,
            }}
          >
            و این دقیقاً همان چیزی است که الگوریتم می‌خواهد.
          </div>
        </div>
      )}

      {/* Bottom progress */}
      <div
        style={{
          position: "absolute",
          bottom: 52,
          left: 70,
          right: 70,
          height: 4,
          background: "rgba(255,255,255,0.08)",
          borderRadius: 10,
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${(frame / 360) * 100}%`,
            background:
              "linear-gradient(90deg,#22D3EE,#7C3AED,#EC4899)",
            borderRadius: 10,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};
