import React from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const C = {
  bg: "#0A0E1A",
  panel: "#121A29",
  panel2: "#182235",
  white: "#F7FAFC",
  muted: "#8E9AAF",
  cyan: "#00D4FF",
  blue: "#3B82F6",
  green: "#00FF88",
  orange: "#FF6B35",
};

const clamp = (n: number) => Math.max(0, Math.min(1, n));

const enter = (frame: number, delay = 0, duration = 18) =>
  clamp((frame - delay) / duration);

const FadeUp: React.FC<{
  delay?: number;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ delay = 0, children, style }) => {
  const frame = useCurrentFrame();
  const p = enter(frame, delay);
  const opacity = interpolate(p, [0, 1], [0, 1]);
  const y = interpolate(p, [0, 1], [45, 0]);

  return (
    <div
      style={{
        opacity,
        transform: `translateY(${y}px)`,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

const Grid: React.FC = () => (
  <AbsoluteFill
    style={{
      opacity: 0.18,
      backgroundImage: `
        linear-gradient(rgba(0,212,255,.12) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,212,255,.12) 1px, transparent 1px)
      `,
      backgroundSize: "70px 70px",
      maskImage:
        "linear-gradient(to bottom, transparent, black 20%, black 80%, transparent)",
    }}
  />
);

const Glow: React.FC<{
  x: number;
  y: number;
  color: string;
  size: number;
}> = ({ x, y, color, size }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      width: size,
      height: size,
      borderRadius: "50%",
      background: color,
      filter: "blur(100px)",
      opacity: 0.18,
    }}
  />
);

const Label: React.FC<{
  text: string;
  color?: string;
}> = ({ text, color = C.cyan }) => (
  <div
    style={{
      color,
      fontSize: 26,
      fontWeight: 800,
      letterSpacing: 5,
      textTransform: "uppercase",
      fontFamily: "Inter, Arial, sans-serif",
      marginBottom: 24,
    }}
  >
    {text}
  </div>
);

const Title: React.FC<{
  children: React.ReactNode;
  size?: number;
}> = ({ children, size = 78 }) => (
  <div
    style={{
      color: C.white,
      fontSize: size,
      lineHeight: 1.12,
      fontWeight: 800,
      letterSpacing: -2.5,
      fontFamily: "Inter, Arial, sans-serif",
    }}
  >
    {children}
  </div>
);

const Body: React.FC<{
  children: React.ReactNode;
}> = ({ children }) => (
  <div
    style={{
      color: C.muted,
      fontSize: 35,
      lineHeight: 1.65,
      fontWeight: 500,
      marginTop: 28,
      fontFamily: "Inter, Arial, sans-serif",
    }}
  >
    {children}
  </div>
);

const BrainJar: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pulse = Math.sin((frame / fps) * 4) * 0.08 + 1;

  return (
    <div
      style={{
        width: 470,
        height: 570,
        position: "relative",
        marginTop: 70,
      }}
    >
      <div
        style={{
          position: "absolute",
          left: 95,
          top: 20,
          width: 280,
          height: 500,
          borderRadius: 150,
          border: `3px solid ${C.cyan}`,
          background:
            "linear-gradient(180deg, rgba(0,212,255,.08), rgba(0,212,255,.02))",
          boxShadow: `0 0 70px rgba(0,212,255,.22)`,
        }}
      />

      <div
        style={{
          position: "absolute",
          left: 150,
          top: 150,
          width: 170,
          height: 170,
          borderRadius: "48%",
          background:
            "radial-gradient(circle at 35% 30%, #8BE9FF, #00A8CC 45%, #006C82 100%)",
          boxShadow: "0 0 80px rgba(0,212,255,.65)",
          transform: `scale(${pulse})`,
        }}
      >
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <div
            key={i}
            style={{
              position: "absolute",
              width: 18,
              height: 18,
              borderRadius: "50%",
              background: C.white,
              left: 28 + ((i * 41) % 110),
              top: 35 + ((i * 53) % 90),
              boxShadow: `0 0 20px ${C.white}`,
            }}
          />
        ))}
      </div>

      <div
        style={{
          position: "absolute",
          left: 180,
          bottom: 0,
          width: 110,
          height: 25,
          borderRadius: 20,
          background: C.cyan,
          boxShadow: `0 0 35px ${C.cyan}`,
        }}
      />
    </div>
  );
};

const AgentFigure: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const rotate = Math.sin((frame / fps) * 2.5) * 4;

  return (
    <div
      style={{
        width: 500,
        height: 580,
        position: "relative",
        marginTop: 50,
      }}
    >
      <div
        style={{
          position: "absolute",
          left: 150,
          top: 100,
          width: 200,
          height: 200,
          borderRadius: "50%",
          border: `4px solid ${C.green}`,
          background: "rgba(0,255,136,.06)",
          boxShadow: "0 0 80px rgba(0,255,136,.35)",
        }}
      >
        <div
          style={{
            position: "absolute",
            width: 45,
            height: 45,
            borderRadius: "50%",
            background: C.green,
            left: 42,
            top: 72,
            boxShadow: `0 0 25px ${C.green}`,
          }}
        />
        <div
          style={{
            position: "absolute",
            width: 45,
            height: 45,
            borderRadius: "50%",
            background: C.green,
            right: 42,
            top: 72,
            boxShadow: `0 0 25px ${C.green}`,
          }}
        />
      </div>

      <div
        style={{
          position: "absolute",
          left: 185,
          top: 305,
          width: 130,
          height: 160,
          borderRadius: "30px 30px 50px 50px",
          border: `4px solid ${C.green}`,
          background: "rgba(0,255,136,.05)",
        }}
      />

      <div
        style={{
          position: "absolute",
          left: 75,
          top: 310,
          width: 150,
          height: 24,
          borderRadius: 20,
          background: C.green,
          transformOrigin: "right center",
          transform: `rotate(${-28 + rotate}deg)`,
          boxShadow: `0 0 25px ${C.green}`,
        }}
      />

      <div
        style={{
          position: "absolute",
          right: 75,
          top: 310,
          width: 150,
          height: 24,
          borderRadius: 20,
          background: C.cyan,
          transformOrigin: "left center",
          transform: `rotate(${28 - rotate}deg)`,
          boxShadow: `0 0 25px ${C.cyan}`,
        }}
      />

      {["API", "FILES", "CODE"].map((tool, i) => (
        <div
          key={tool}
          style={{
            position: "absolute",
            left: 20 + i * 155,
            bottom: 25,
            padding: "18px 20px",
            borderRadius: 16,
            border: `1px solid ${i === 1 ? C.cyan : C.green}`,
            background: "rgba(255,255,255,.04)",
            color: C.white,
            fontSize: 18,
            fontWeight: 800,
            letterSpacing: 1,
          }}
        >
          {tool}
        </div>
      ))}
    </div>
  );
};

const Scene: React.FC<{
  from: number;
  to: number;
  children: React.ReactNode;
}> = ({ from, to, children }) => {
  const frame = useCurrentFrame();

  const fadeIn = interpolate(frame, [from, from + 12], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const fadeOut = interpolate(frame, [to - 12, to], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  if (frame < from || frame > to) return null;

  return (
    <AbsoluteFill
      style={{
        opacity: Math.min(fadeIn, fadeOut),
        padding: "170px 80px 190px",
        justifyContent: "center",
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

export const AIAgentVsModelPro: React.FC = () => {
  const frame = useCurrentFrame();

  const scanY = (frame * 5) % 1920;

  return (
    <AbsoluteFill
      style={{
        background:
          "radial-gradient(circle at 50% 15%, #132B47 0%, #0A0E1A 42%, #060914 100%)",
        overflow: "hidden",
      }}
    >
      <Grid />

      <Glow x={-200} y={100} size={600} color={C.blue} />
      <Glow x={650} y={1200} size={600} color={C.green} />

      <div
        style={{
          position: "absolute",
          left: 0,
          top: scanY,
          width: "100%",
          height: 2,
          background: C.cyan,
          opacity: 0.18,
          boxShadow: `0 0 25px ${C.cyan}`,
        }}
      />

      {/* SCENE 1 — 0 to 6 sec */}
      <Scene from={0} to={180}>
        <FadeUp delay={8}>
          <Label text="Artificial Intelligence" />
        </FadeUp>

        <FadeUp delay={18}>
          <Title size={92}>
            AI Models
            <br />
            <span style={{ color: C.cyan }}>vs</span>
            <br />
            AI Agents
          </Title>
        </FadeUp>

        <FadeUp delay={40}>
          <Body>
            هر دو هوشمندند.
            <br />
            اما فقط یکی از آن‌ها می‌تواند واقعاً وارد عمل شود.
          </Body>
        </FadeUp>

        <FadeUp delay={70}>
          <div
            style={{
              marginTop: 70,
              width: 150,
              height: 5,
              borderRadius: 10,
              background: `linear-gradient(90deg, ${C.cyan}, ${C.green})`,
              boxShadow: `0 0 30px rgba(0,212,255,.5)`,
            }}
          />
        </FadeUp>
      </Scene>

      {/* SCENE 2 — 6 to 17 sec */}
      <Scene from={180} to={510}>
        <FadeUp delay={0}>
          <Label text="AI Model" color={C.cyan} />
        </FadeUp>

        <FadeUp delay={10}>
          <Title>
            مدل AI
            <br />
            <span style={{ color: C.cyan }}>فکر می‌کند.</span>
          </Title>
        </FadeUp>

        <FadeUp delay={30}>
          <Body>
            سؤال می‌پرسی.
            <br />
            اطلاعات را پردازش می‌کند.
            <br />
            و به تو پاسخ می‌دهد.
          </Body>
        </FadeUp>

        <FadeUp delay={55}>
          <div style={{ display: "flex", justifyContent: "center" }}>
            <BrainJar />
          </div>
        </FadeUp>

        <FadeUp delay={90}>
          <div
            style={{
              marginTop: 25,
              padding: "22px 28px",
              borderRadius: 20,
              background: "rgba(0,212,255,.07)",
              border: "1px solid rgba(0,212,255,.3)",
              color: C.cyan,
              fontSize: 27,
              textAlign: "center",
              fontWeight: 700,
            }}
          >
            THINK • REASON • RESPOND
          </div>
        </FadeUp>
      </Scene>

      {/* SCENE 3 — 17 to 28 sec */}
      <Scene from={510} to={840}>
        <FadeUp delay={0}>
          <Label text="The Limitation" color={C.orange} />
        </FadeUp>

        <FadeUp delay={12}>
          <Title>
            اما یک مدل،
            <br />
            <span style={{ color: C.orange }}>به تنهایی</span>
            <br />
            عمل نمی‌کند.
          </Title>
        </FadeUp>

        <FadeUp delay={35}>
          <div
            style={{
              marginTop: 70,
              padding: 42,
              borderRadius: 32,
              background: C.panel,
              border: "1px solid rgba(255,107,53,.3)",
            }}
          >
            {["Open a file", "Call an API", "Run a command"].map(
              (text, i) => (
                <div
                  key={text}
                  style={{
                    opacity: i === 0 ? 0.45 : i === 1 ? 0.25 : 0.15,
                    color: C.white,
                    fontSize: 34,
                    padding: "28px 0",
                    borderBottom:
                      i < 2 ? "1px solid rgba(255,255,255,.07)" : "none",
                    textDecoration: "line-through",
                    textDecorationColor: C.orange,
                    textDecorationThickness: 3,
                  }}
                >
                  ✕ {text}
                </div>
              )
            )}
          </div>
        </FadeUp>

        <FadeUp delay={75}>
          <Body>
            یک مغز فوق‌العاده است...
            <br />
            اما داخل یک ظرف.
          </Body>
        </FadeUp>
      </Scene>

      {/* SCENE 4 — 28 to 39 sec */}
      <Scene from={840} to={1170}>
        <FadeUp delay={0}>
          <Label text="AI Agent" color={C.green} />
        </FadeUp>

        <FadeUp delay={10}>
          <Title>
            Agent فقط
            <br />
            <span style={{ color: C.green }}>فکر نمی‌کند.</span>
          </Title>
        </FadeUp>

        <FadeUp delay={28}>
          <Body>
            تصمیم می‌گیرد،
            <br />
            ابزار انتخاب می‌کند،
            <br />
            و عمل می‌کند.
          </Body>
        </FadeUp>

        <FadeUp delay={50}>
          <div style={{ display: "flex", justifyContent: "center" }}>
            <AgentFigure />
          </div>
        </FadeUp>
      </Scene>

      {/* SCENE 5 — 39 to 50 sec */}
      <Scene from={1170} to={1500}>
        <FadeUp delay={0}>
          <Label text="The Difference" />
        </FadeUp>

        <div
          style={{
            display: "flex",
            gap: 24,
            marginTop: 45,
          }}
        >
          <FadeUp delay={15} style={{ flex: 1 }}>
            <div
              style={{
                minHeight: 620,
                padding: 38,
                borderRadius: 32,
                background: C.panel,
                border: "1px solid rgba(0,212,255,.25)",
              }}
            >
              <div
                style={{
                  color: C.cyan,
                  fontSize: 28,
                  fontWeight: 800,
                  letterSpacing: 3,
                }}
              >
                MODEL
              </div>

              <div
                style={{
                  color: C.white,
                  fontSize: 50,
                  fontWeight: 800,
                  marginTop: 35,
                  lineHeight: 1.2,
                }}
              >
                Input
                <br />
                ↓
                <br />
                Thinking
                <br />
                ↓
                <br />
                Answer
              </div>
            </div>
          </FadeUp>

          <FadeUp delay={35} style={{ flex: 1 }}>
            <div
              style={{
                minHeight: 620,
                padding: 38,
                borderRadius: 32,
                background:
                  "linear-gradient(180deg, rgba(0,255,136,.12), rgba(18,26,41,.9))",
                border: "1px solid rgba(0,255,136,.35)",
                boxShadow: "0 0 60px rgba(0,255,136,.08)",
              }}
            >
              <div
                style={{
                  color: C.green,
                  fontSize: 28,
                  fontWeight: 800,
                  letterSpacing: 3,
                }}
              >
                AGENT
              </div>

              <div
                style={{
                  color: C.white,
                  fontSize: 50,
                  fontWeight: 800,
                  marginTop: 35,
                  lineHeight: 1.2,
                }}
              >
                Goal
                <br />
                ↓
                <br />
                Think
                <br />
                ↓
                <br />
                Tools
                <br />
                ↓
                <span style={{ color: C.green }}>Action</span>
              </div>
            </div>
          </FadeUp>
        </div>
      </Scene>

      {/* SCENE 6 — 50 to 60 sec */}
      <Scene from={1500} to={1800}>
        <FadeUp delay={0}>
          <Label text="The Big Picture" color={C.green} />
        </FadeUp>

        <FadeUp delay={15}>
          <Title size={82}>
            Model =
            <br />
            <span style={{ color: C.cyan }}>the intelligence.</span>
          </Title>
        </FadeUp>

        <FadeUp delay={45}>
          <Title size={82}>
            Agent =
            <br />
            <span style={{ color: C.green }}>the ability to act.</span>
          </Title>
        </FadeUp>

        <FadeUp delay={80}>
          <div
            style={{
              marginTop: 80,
              padding: 40,
              borderRadius: 30,
              background:
                "linear-gradient(135deg, rgba(0,212,255,.14), rgba(0,255,136,.14))",
              border: "1px solid rgba(255,255,255,.15)",
            }}
          >
            <div
              style={{
                color: C.white,
                fontSize: 40,
                lineHeight: 1.55,
                fontWeight: 700,
              }}
            >
              AI Model + Tools + Memory + Planning
              <br />
              <span style={{ color: C.green, fontSize: 50 }}>
                = AI Agent
              </span>
            </div>
          </div>
        </FadeUp>
      </Scene>
    </AbsoluteFill>
  );
};