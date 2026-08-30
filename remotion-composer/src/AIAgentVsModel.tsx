import React from "react";
import {
  AbsoluteFill,
  Easing,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const BG = "#060912";
const WHITE = "#F7F9FC";
const MUTED = "#8C96AA";
const CYAN = "#36D9FF";
const BLUE = "#628BFF";
const GREEN = "#43E6A2";
const PURPLE = "#9B7BFF";
const ORANGE = "#FF9B5E";
const RED = "#FF6B7A";
const PANEL = "rgba(255,255,255,0.055)";
const BORDER = "rgba(255,255,255,0.11)";

const clamp = {
  extrapolateLeft: "clamp" as const,
  extrapolateRight: "clamp" as const,
};

const fi = (f: number, s: number, d = 18) =>
  interpolate(f, [s, s + d], [0, 1], {
    ...clamp,
    easing: Easing.out(Easing.cubic),
  });

const fo = (f: number, s: number, d = 18) =>
  interpolate(f, [s, s + d], [1, 0], {
    ...clamp,
    easing: Easing.in(Easing.cubic),
  });

const su = (f: number, s: number, distance = 70) =>
  interpolate(f, [s, s + 20], [distance, 0], {
    ...clamp,
    easing: Easing.out(Easing.cubic),
  });

const scale = (f: number, s: number, from = 0.84) =>
  interpolate(f, [s, s + 22], [from, 1], {
    ...clamp,
    easing: Easing.out(Easing.back(1.15)),
  });

const move = (
  f: number,
  s: number,
  d: number,
  from: number,
  to: number
) =>
  interpolate(f, [s, s + d], [from, to], {
    ...clamp,
    easing: Easing.inOut(Easing.cubic),
  });

const Glass: React.FC<{
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ children, style }) => (
  <div
    style={{
      background: PANEL,
      border: `1px solid ${BORDER}`,
      borderRadius: 28,
      backdropFilter: "blur(22px)",
      boxShadow: "0 35px 100px rgba(0,0,0,.38)",
      ...style,
    }}
  >
    {children}
  </div>
);

const Label: React.FC<{
  children: React.ReactNode;
  color?: string;
}> = ({ children, color = MUTED }) => (
  <div
    style={{
      color,
      fontSize: 19,
      fontWeight: 700,
      letterSpacing: 2,
      direction: "ltr",
    }}
  >
    {children}
  </div>
);

const Pill: React.FC<{
  children: React.ReactNode;
  color: string;
}> = ({ children, color }) => (
  <div
    style={{
      display: "inline-flex",
      alignItems: "center",
      padding: "10px 18px",
      borderRadius: 999,
      border: `1px solid ${color}55`,
      background: `${color}12`,
      color,
      fontSize: 18,
      fontWeight: 700,
    }}
  >
    {children}
  </div>
);

const Dot: React.FC<{
  x: number;
  y: number;
  color: string;
  size?: number;
}> = ({ x, y, color, size = 10 }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      width: size,
      height: size,
      borderRadius: "50%",
      background: color,
      boxShadow: `0 0 28px ${color}`,
    }}
  />
);

const Connector: React.FC<{
  x: number;
  y: number;
  width: number;
  color: string;
  progress: number;
}> = ({ x, y, width, color, progress }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      width,
      height: 3,
      transformOrigin: "left center",
      transform: `scaleX(${progress})`,
      opacity: progress,
      background: `linear-gradient(90deg, transparent, ${color})`,
    }}
  >
    <div
      style={{
        position: "absolute",
        right: -2,
        top: -5,
        width: 0,
        height: 0,
        borderTop: "6px solid transparent",
        borderBottom: "6px solid transparent",
        borderLeft: `10px solid ${color}`,
      }}
    />
  </div>
);

export const AIAgentVsModel: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  const pulse = 1 + Math.sin(frame * 0.11) * 0.025;

  /*
   * 0–5       HOOK
   * 5–17      MODEL
   * 17–29     AGENT
   * 29–43     REAL EXAMPLE
   * 43–57     LOOP
   * 57–69     COMPARISON
   * 69–80     CONCLUSION
   */

  return (
    <AbsoluteFill
      style={{
        background: BG,
        color: WHITE,
        overflow: "hidden",
        fontFamily:
          "'Vazirmatn', 'IRANSansX', Tahoma, 'Segoe UI', sans-serif",
        direction: "rtl",
      }}
    >
      {/* BACKGROUND */}

      <AbsoluteFill
        style={{
          opacity: 0.16,
          backgroundImage:
            "linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px)",
          backgroundSize: "90px 90px",
          transform: `translateY(${-(frame % 90)}px)`,
        }}
      />

      <div
        style={{
          position: "absolute",
          width: 900,
          height: 900,
          left: -500,
          top: -300,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${PURPLE}35, transparent 68%)`,
          filter: "blur(80px)",
        }}
      />

      <div
        style={{
          position: "absolute",
          width: 850,
          height: 850,
          right: -500,
          bottom: -350,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${CYAN}25, transparent 68%)`,
          filter: "blur(90px)",
        }}
      />

      {/* TOP UI */}

      <div
        style={{
          position: "absolute",
          top: 58,
          left: 60,
          right: 60,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          direction: "ltr",
          opacity: 0.6,
          fontSize: 18,
          letterSpacing: 2,
        }}
      >
        <span>AI / EXPLAINED</span>
        <span>02 — AGENTS</span>
      </div>

      {/* =========================================================
          SCENE 1 — HOOK
         ========================================================= */}

      {t < 5.2 && (
        <AbsoluteFill
          style={{
            opacity: fo(frame, 130, 16),
            transform: `translateY(${su(frame, 0, 80)}px)`,
            display: "flex",
            flexDirection: "column",
            justifyContent: "center",
            alignItems: "center",
            textAlign: "center",
            padding: 70,
          }}
        >
          <Pill color={CYAN}>THE IMPORTANT DIFFERENCE</Pill>

          <div
            style={{
              marginTop: 35,
              fontSize: 78,
              lineHeight: 1.15,
              fontWeight: 900,
              maxWidth: 940,
            }}
          >
            مدل‌های AI
            <br />
            <span
              style={{
                background: `linear-gradient(90deg,${CYAN},${PURPLE},${GREEN})`,
                WebkitBackgroundClip: "text",
                WebkitTextFillColor: "transparent",
              }}
            >
              فکر می‌کنند.
            </span>
          </div>

          <div
            style={{
              marginTop: 38,
              fontSize: 31,
              color: MUTED,
            }}
          >
            اما Agentها می‌توانند کاری انجام دهند.
          </div>

          <div
            style={{
              marginTop: 65,
              width: 240,
              height: 4,
              borderRadius: 10,
              background: `linear-gradient(90deg,${CYAN},${PURPLE},${GREEN})`,
              transform: `scaleX(${fi(frame, 35, 25)})`,
            }}
          />
        </AbsoluteFill>
      )}

      {/* =========================================================
          SCENE 2 — MODEL
         ========================================================= */}

      {t >= 4.5 && t < 17.5 && (
        <AbsoluteFill
          style={{
            opacity: Math.min(fi(frame, 135, 18), fo(frame, 510, 20)),
            transform: `scale(${scale(frame, 135, 0.94)})`,
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 210,
              right: 70,
            }}
          >
            <Label color={PURPLE}>01 / AI MODEL</Label>

            <div
              style={{
                marginTop: 18,
                fontSize: 48,
                fontWeight: 900,
              }}
            >
              یک مدل چه کار می‌کند؟
            </div>
          </div>

          {/* Input */}

          <Glass
            style={{
              position: "absolute",
              left: 65,
              top: 530,
              width: 255,
              height: 150,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              gap: 15,
              opacity: fi(frame, 155, 18),
              transform: `translateX(${move(
                frame,
                155,
                20,
                -80,
                0
              )}px)`,
            }}
          >
            <Label>INPUT</Label>
            <div style={{ fontSize: 28, fontWeight: 800 }}>
              سؤال شما
            </div>
          </Glass>

          {/* Model Core */}

          <div
            style={{
              position: "absolute",
              left: "50%",
              top: 605,
              transform: `translate(-50%,-50%) scale(${pulse})`,
              width: 310,
              height: 310,
              borderRadius: "50%",
              background:
                "radial-gradient(circle,#9B7BFF50,#111523 64%)",
              border: `1px solid ${PURPLE}70`,
              boxShadow: `0 0 130px ${PURPLE}35`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              textAlign: "center",
            }}
          >
            <div>
              <div
                style={{
                  color: PURPLE,
                  fontSize: 21,
                  letterSpacing: 3,
                }}
              >
                NEURAL CORE
              </div>

              <div
                style={{
                  fontSize: 45,
                  fontWeight: 900,
                  marginTop: 10,
                }}
              >
                MODEL
              </div>

              <div
                style={{
                  marginTop: 15,
                  color: MUTED,
                  fontSize: 18,
                }}
              >
                predicts the next step
              </div>
            </div>
          </div>

          {/* Output */}

          <Glass
            style={{
              position: "absolute",
              right: 65,
              top: 530,
              width: 255,
              height: 150,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              gap: 15,
              opacity: fi(frame, 195, 18),
              transform: `translateX(${move(
                frame,
                195,
                20,
                80,
                0
              )}px)`,
            }}
          >
            <Label>OUTPUT</Label>
            <div style={{ fontSize: 28, fontWeight: 800 }}>
              یک پاسخ
            </div>
          </Glass>

          <Connector
            x={325}
            y={605}
            width={180}
            color={CYAN}
            progress={fi(frame, 175, 18)}
          />

          <Connector
            x={575}
            y={605}
            width={180}
            color={PURPLE}
            progress={fi(frame, 205, 18)}
          />

          {/* Focus statement */}

          <div
            style={{
              position: "absolute",
              left: 0,
              right: 0,
              bottom: 260,
              textAlign: "center",
              fontSize: 48,
              fontWeight: 900,
              opacity: fi(frame, 225, 18),
              transform: `translateY(${su(frame, 225, 35)}px)`,
            }}
          >
            Model
            <span style={{ color: PURPLE }}> پاسخ می‌دهد.</span>
          </div>

          <div
            style={{
              position: "absolute",
              left: 0,
              right: 0,
              bottom: 200,
              textAlign: "center",
              fontSize: 22,
              color: MUTED,
              opacity: fi(frame, 245, 18),
            }}
          >
            ولی خودش به دنیای بیرون دسترسی ندارد.
          </div>
        </AbsoluteFill>
      )}

      {/* =========================================================
          SCENE 3 — AGENT
         ========================================================= */}

      {t >= 16.5 && t < 29.5 && (
        <AbsoluteFill
          style={{
            opacity: Math.min(fi(frame, 495, 18), fo(frame, 875, 18)),
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 210,
              right: 70,
            }}
          >
            <Label color={CYAN}>02 / AI AGENT</Label>

            <div
              style={{
                marginTop: 18,
                fontSize: 48,
                fontWeight: 900,
              }}
            >
              Agent چه چیزی اضافه می‌کند؟
            </div>
          </div>

          {/* Central brain */}

          <div
            style={{
              position: "absolute",
              left: "50%",
              top: 780,
              transform: "translate(-50%,-50%)",
              width: 285,
              height: 285,
              borderRadius: "50%",
              background:
                "radial-gradient(circle,#36D9FF50,#101621 64%)",
              border: `1px solid ${CYAN}80`,
              boxShadow: `0 0 130px ${CYAN}35`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              textAlign: "center",
              zIndex: 5,
            }}
          >
            <div>
              <div
                style={{
                  color: CYAN,
                  fontSize: 20,
                  letterSpacing: 3,
                }}
              >
                MODEL +
              </div>

              <div
                style={{
                  fontSize: 44,
                  fontWeight: 900,
                  marginTop: 8,
                }}
              >
                AGENT
              </div>

              <div
                style={{
                  color: MUTED,
                  fontSize: 17,
                  marginTop: 10,
                }}
              >
                decides + acts
              </div>
            </div>
          </div>

          {/* Orbit */}

          <div
            style={{
              position: "absolute",
              left: "50%",
              top: 780,
              width: 650,
              height: 650,
              transform: `translate(-50%,-50%) rotate(${
                frame * 0.7
              }deg)`,
              border: `1px dashed ${CYAN}35`,
              borderRadius: "50%",
            }}
          />

          {/* Tool card */}

          <Glass
            style={{
              position: "absolute",
              left: 55,
              top: 460,
              width: 285,
              height: 165,
              padding: 28,
              opacity: fi(frame, 525, 16),
              transform: `translateX(${move(
                frame,
                525,
                22,
                -100,
                0
              )}px)`,
            }}
          >
            <Label color={ORANGE}>TOOL</Label>
            <div
              style={{
                fontSize: 31,
                fontWeight: 900,
                marginTop: 15,
              }}
            >
              وب / API
            </div>
            <div
              style={{
                color: MUTED,
                marginTop: 8,
                fontSize: 17,
              }}
            >
              اطلاعات واقعی
            </div>
          </Glass>

          {/* Memory */}

          <Glass
            style={{
              position: "absolute",
              right: 55,
              top: 460,
              width: 285,
              height: 165,
              padding: 28,
              opacity: fi(frame, 550, 16),
              transform: `translateX(${move(
                frame,
                550,
                22,
                100,
                0
              )}px)`,
            }}
          >
            <Label color={PURPLE}>MEMORY</Label>
            <div
              style={{
                fontSize: 31,
                fontWeight: 900,
                marginTop: 15,
              }}
            >
              حافظه
            </div>
            <div
              style={{
                color: MUTED,
                marginTop: 8,
                fontSize: 17,
              }}
            >
              context + history
            </div>
          </Glass>

          {/* Action */}

          <Glass
            style={{
              position: "absolute",
              left: "50%",
              bottom: 270,
              transform: "translateX(-50%)",
              width: 300,
              height: 125,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              opacity: fi(frame, 590, 18),
            }}
          >
            <Label color={GREEN}>ACTION</Label>
            <div
              style={{
                fontSize: 29,
                fontWeight: 900,
                marginTop: 10,
              }}
            >
              انجام می‌دهد
            </div>
          </Glass>

          <Connector
            x={340}
            y={545}
            width={195}
            color={ORANGE}
            progress={fi(frame, 570, 18)}
          />

          <Connector
            x={545}
            y={545}
            width={195}
            color={PURPLE}
            progress={fi(frame, 585, 18)}
          />

          <div
            style={{
              position: "absolute",
              left: "50%",
              top: 925,
              width: 3,
              height: 95,
              transformOrigin: "top",
              transform: `scaleY(${fi(frame, 605, 18)})`,
              background: `linear-gradient(${GREEN},transparent)`,
            }}
          />
        </AbsoluteFill>
      )}

      {/* =========================================================
          SCENE 4 — REAL EXAMPLE
         ========================================================= */}

      {t >= 28.5 && t < 43.5 && (
        <AbsoluteFill
          style={{
            opacity: Math.min(fi(frame, 855, 18), fo(frame, 1290, 20)),
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 205,
              right: 70,
            }}
          >
            <Label color={ORANGE}>03 / REAL WORLD</Label>

            <div
              style={{
                marginTop: 18,
                fontSize: 47,
                fontWeight: 900,
              }}
            >
              یک مثال واقعی
            </div>
          </div>

          {/* Main request */}

          <Glass
            style={{
              position: "absolute",
              top: 380,
              left: 55,
              right: 55,
              minHeight: 230,
              padding: 40,
              opacity: fi(frame, 875, 18),
              transform: `translateY(${su(frame, 875, 45)}px)`,
            }}
          >
            <Label color={CYAN}>YOUR GOAL</Label>

            <div
              style={{
                marginTop: 22,
                fontSize: 34,
                lineHeight: 1.6,
                fontWeight: 800,
              }}
            >
              «بهترین لپ‌تاپ زیر ۱۵۰۰ دلار را پیدا کن
              <br />
              و نتیجه را در یک فایل ذخیره کن.»
            </div>
          </Glass>

          {/* Three cards */}

          <div
            style={{
              position: "absolute",
              top: 720,
              left: 55,
              right: 55,
              display: "flex",
              gap: 20,
              direction: "ltr",
            }}
          >
            {[
              ["01", "SEARCH", "جستجو در وب", CYAN],
              ["02", "COMPARE", "مقایسه نتایج", PURPLE],
              ["03", "SAVE", "ذخیره فایل", GREEN],
            ].map(([num, en, fa, color], i) => (
              <Glass
                key={num}
                style={{
                  flex: 1,
                  minHeight: 235,
                  padding: 28,
                  opacity: fi(frame, 930 + i * 22, 16),
                  transform: `translateY(${su(
                    frame,
                    930 + i * 22,
                    60
                  )}px)`,
                  borderColor: `${color}45`,
                }}
              >
                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                  }}
                >
                  <span
                    style={{
                      fontSize: 16,
                      color,
                      fontWeight: 800,
                    }}
                  >
                    {num}
                  </span>
                  <span
                    style={{
                      fontSize: 14,
                      color: MUTED,
                      letterSpacing: 2,
                    }}
                  >
                    {en}
                  </span>
                </div>

                <div
                  style={{
                    marginTop: 55,
                    fontSize: 25,
                    fontWeight: 800,
                    direction: "rtl",
                    textAlign: "right",
                  }}
                >
                  {fa}
                </div>
              </Glass>
            ))}
          </div>

          <div
            style={{
              position: "absolute",
              bottom: 220,
              left: 0,
              right: 0,
              textAlign: "center",
              color: MUTED,
              fontSize: 22,
              opacity: fi(frame, 1050, 18),
            }}
          >
            اینجا دیگر فقط «جواب دادن» کافی نیست.
          </div>
        </AbsoluteFill>
      )}

      {/* =========================================================
          SCENE 5 — AGENT LOOP
         ========================================================= */}

      {t >= 42.5 && t < 57.5 && (
        <AbsoluteFill
          style={{
            opacity: Math.min(fi(frame, 1275, 18), fo(frame, 1710, 18)),
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 205,
              right: 70,
            }}
          >
            <Label color={GREEN}>04 / THE LOOP</Label>

            <div
              style={{
                marginTop: 18,
                fontSize: 47,
                fontWeight: 900,
              }}
            >
              قدرت Agent از این حلقه می‌آید.
            </div>
          </div>

          {/* Center */}

          <div
            style={{
              position: "absolute",
              left: "50%",
              top: 790,
              transform: "translate(-50%,-50%)",
              width: 250,
              height: 250,
              borderRadius: "50%",
              border: `1px solid ${GREEN}60`,
              background:
                "radial-gradient(circle,#43E6A240,#0D1518 68%)",
              boxShadow: `0 0 110px ${GREEN}25`,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              textAlign: "center",
            }}
          >
            <div>
              <div
                style={{
                  fontSize: 17,
                  color: GREEN,
                  letterSpacing: 2,
                }}
              >
                AGENT
              </div>
              <div
                style={{
                  marginTop: 10,
                  fontSize: 31,
                  fontWeight: 900,
                }}
              >
                LOOP
              </div>
            </div>
          </div>

          {/* Steps */}

          {[
            ["GOAL", "هدف", CYAN, 540, 470],
            ["THINK", "تصمیم", PURPLE, 780, 340],
            ["TOOL", "ابزار", ORANGE, 950, 500],
            ["OBSERVE", "بررسی نتیجه", GREEN, 810, 960],
            ["RETRY", "اصلاح", RED, 530, 860],
          ].map(([en, fa, color, x, y], i) => (
            <Glass
              key={String(en)}
              style={{
                position: "absolute",
                left: Number(x),
                top: Number(y),
                width: 190,
                height: 115,
                padding: 18,
                textAlign: "center",
                borderColor: `${color}45`,
                opacity: fi(frame, 1330 + i * 18, 16),
                transform: `scale(${scale(
                  frame,
                  1330 + i * 18,
                  0.7
                )})`,
              }}
            >
              <div
                style={{
                  color: String(color),
                  fontSize: 14,
                  letterSpacing: 2,
                  fontWeight: 800,
                }}
              >
                {en}
              </div>

              <div
                style={{
                  fontSize: 24,
                  fontWeight: 800,
                  marginTop: 13,
                }}
              >
                {fa}
              </div>
            </Glass>
          ))}

          <div
            style={{
              position: "absolute",
              bottom: 215,
              left: 0,
              right: 0,
              textAlign: "center",
              fontSize: 28,
              fontWeight: 800,
              opacity: fi(frame, 1550, 18),
            }}
          >
            فکر → عمل → مشاهده → اصلاح → دوباره
          </div>
        </AbsoluteFill>
      )}

      {/* =========================================================
          SCENE 6 — COMPARISON
         ========================================================= */}

      {t >= 56.5 && t < 69.5 && (
        <AbsoluteFill
          style={{
            opacity: Math.min(fi(frame, 1695, 18), fo(frame, 2070, 18)),
          }}
        >
          <div
            style={{
              position: "absolute",
              top: 205,
              left: 0,
              right: 0,
              textAlign: "center",
            }}
          >
            <Label>THE DIFFERENCE</Label>

            <div
              style={{
                marginTop: 18,
                fontSize: 48,
                fontWeight: 900,
              }}
            >
              Model vs Agent
            </div>
          </div>

          {/* Model card */}

          <Glass
            style={{
              position: "absolute",
              left: 55,
              top: 390,
              width: 450,
              height: 700,
              padding: 38,
              borderColor: `${PURPLE}55`,
              transform: `translateX(${move(
                frame,
                1720,
                22,
                -120,
                0
              )}px)`,
            }}
          >
            <Label color={PURPLE}>MODEL</Label>

            <div
              style={{
                fontSize: 55,
                fontWeight: 900,
                marginTop: 25,
              }}
            >
              Think
            </div>

            {[
              "ورودی می‌گیرد",
              "پاسخ تولید می‌کند",
              "پیش‌بینی می‌کند",
              "خودش عمل نمی‌کند",
            ].map((x, i) => (
              <div
                key={x}
                style={{
                  marginTop: 48,
                  fontSize: 23,
                  color: i === 3 ? MUTED : WHITE,
                  opacity: fi(frame, 1770 + i * 15, 12),
                }}
              >
                {i === 3 ? "×" : "✓"} {x}
              </div>
            ))}
          </Glass>

          {/* Agent card */}

          <Glass
            style={{
              position: "absolute",
              right: 55,
              top: 390,
              width: 450,
              height: 700,
              padding: 38,
              borderColor: `${GREEN}55`,
              transform: `translateX(${move(
                frame,
                1720,
                22,
                120,
                0
              )}px)`,
            }}
          >
            <Label color={GREEN}>AGENT</Label>

            <div
              style={{
                fontSize: 55,
                fontWeight: 900,
                marginTop: 25,
              }}
            >
              Act
            </div>

            {[
              "هدف را دنبال می‌کند",
              "ابزار استفاده می‌کند",
              "نتیجه را بررسی می‌کند",
              "در صورت نیاز دوباره تلاش می‌کند",
            ].map((x, i) => (
              <div
                key={x}
                style={{
                  marginTop: 48,
                  fontSize: 23,
                  opacity: fi(frame, 1770 + i * 15, 12),
                }}
              >
                <span style={{ color: GREEN }}>✓</span> {x}
              </div>
            ))}
          </Glass>
        </AbsoluteFill>
      )}

      {/* =========================================================
          SCENE 7 — CONCLUSION
         ========================================================= */}

      {t >= 68.5 && (
        <AbsoluteFill
          style={{
            opacity: fi(frame, 2055, 22),
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            textAlign: "center",
            padding: 55,
          }}
        >
          <div
            style={{
              transform: `scale(${scale(frame, 2055, 0.88)})`,
            }}
          >
            <Pill color={CYAN}>THE SIMPLE VERSION</Pill>

            <div
              style={{
                marginTop: 38,
                fontSize: 68,
                lineHeight: 1.35,
                fontWeight: 900,
              }}
            >
              <span style={{ color: PURPLE }}>Model</span>
              <br />
              مغز است.
            </div>

            <div
              style={{
                marginTop: 25,
                fontSize: 68,
                lineHeight: 1.35,
                fontWeight: 900,
              }}
            >
              <span
                style={{
                  background: `linear-gradient(90deg,${CYAN},${GREEN})`,
                  WebkitBackgroundClip: "text",
                  WebkitTextFillColor: "transparent",
                }}
              >
                Agent
              </span>
              <br />
              مغز + ابزار + عمل است.
            </div>

            <div
              style={{
                marginTop: 45,
                fontSize: 25,
                color: MUTED,
              }}
            >
              و همین تفاوت، AI را از یک پاسخ‌دهنده
              <br />
              به یک سیستم انجام‌دهنده تبدیل می‌کند.
            </div>

            <div
              style={{
                marginTop: 55,
                width: 280,
                height: 5,
                marginLeft: "auto",
                marginRight: "auto",
                borderRadius: 10,
                background: `linear-gradient(90deg,${CYAN},${PURPLE},${GREEN})`,
                transform: `scaleX(${fi(frame, 2110, 22)})`,
              }}
            />
          </div>
        </AbsoluteFill>
      )}

      {/* TIMELINE */}

      <div
        style={{
          position: "absolute",
          left: 55,
          right: 55,
          bottom: 38,
          height: 3,
          background: "rgba(255,255,255,.08)",
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${Math.min(100, (frame / 2400) * 100)}%`,
            background: `linear-gradient(90deg,${CYAN},${PURPLE},${GREEN})`,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};