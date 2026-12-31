import base64
import os

OUT_DIR = "artifacts/file_generation/ttl=63d/intermediate/motion_ad"
os.makedirs(OUT_DIR, exist_ok=True)

def img_b64(path):
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")

CONCERT_IMG = img_b64("user_uploaded_files/ttl=63d/tool_generated/watermarked_img_8817511840606433631.jpg")
CINEMA_IMG = img_b64("user_uploaded_files/ttl=63d/tool_generated/watermarked_img_4810945231702052628.jpg")

HTML = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1920px;
    overflow: hidden;
    background: #0B0F17;
    font-family: 'DejaVu Sans', 'Liberation Sans', system-ui, sans-serif;
    color: #FFFFFF;
  }}
  #stage {{
    position: relative;
    width: 1080px;
    height: 1920px;
    overflow: hidden;
    background: #0B0F17;
  }}
  .scene {{
    position: absolute;
    inset: 0;
    width: 1080px;
    height: 1920px;
    display: none;
    visibility: hidden;
    overflow: hidden;
  }}
  .bg-photo {{
    position: absolute;
    inset: -60px;
    width: 1200px;
    height: 2040px;
    object-fit: cover;
    will-change: transform;
  }}
  .vignette {{
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(11,15,23,0.82) 0%, rgba(11,15,23,0.52) 45%, rgba(11,15,23,0.88) 100%);
  }}
  .sunburst {{
    position: absolute;
    top: 50%;
    left: 50%;
    width: 1800px;
    height: 1800px;
    margin-left: -900px;
    margin-top: -900px;
    background: repeating-conic-gradient(from 0deg, rgba(0,214,127,0.12) 0deg 10deg, transparent 10deg 22deg);
    border-radius: 50%;
  }}
  .safe {{
    position: absolute;
    top: 280px;
    left: 100px;
    width: 880px;
    height: 1120px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
  }}
  .mask-wrap {{
    overflow: hidden;
    display: block;
    width: 100%;
  }}
  .badge {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    padding: 14px 30px;
    border-radius: 999px;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }}
  .badge-lime {{ background: #B8FF3B; color: #0B0F17; }}
  .badge-red {{ background: #FF3B30; color: #FFFFFF; }}
  .badge-emerald {{ background: rgba(0,214,127,0.18); border: 3px solid #00D67F; color: #00D67F; }}
  .h1 {{
    font-size: 86px;
    font-weight: 900;
    line-height: 1.03;
    text-align: center;
    letter-spacing: -2px;
  }}
  .h2 {{
    font-size: 64px;
    font-weight: 900;
    line-height: 1.08;
    text-align: center;
    letter-spacing: -1.2px;
  }}
  .lime {{ color: #B8FF3B; }}
  .emerald {{ color: #00D67F; }}
  .red {{ color: #FF4D4D; }}
  .marquee-bar {{
    position: absolute;
    left: 0;
    width: 2400px;
    background: #B8FF3B;
    color: #0B0F17;
    font-size: 28px;
    font-weight: 900;
    letter-spacing: 2px;
    padding: 18px 0;
    white-space: nowrap;
  }}
  /* 3D Card Rig (Phase 3 compliant: no overflow/opacity/filter on preserve-3d) */
  .flip-stage {{
    perspective: 1400px;
    width: 720px;
    height: 440px;
    margin-top: 44px;
  }}
  .flip-rig {{
    width: 100%;
    height: 100%;
    position: relative;
    transform-style: preserve-3d;
  }}
  .flip-face {{
    position: absolute;
    inset: 0;
    border-radius: 36px;
    padding: 42px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .card-front {{
    background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
    border: 4px solid rgba(255,255,255,0.22);
    transform: translateZ(2px);
  }}
  .card-back {{
    background: linear-gradient(135deg, #059669 0%, #00D67F 55%, #047857 100%);
    border: 4px solid #B8FF3B;
    transform: rotateY(180deg) translateZ(2px);
  }}
  /* Venetian Panels */
  .venetian-left, .venetian-right {{
    position: absolute;
    top: 0;
    bottom: 0;
    width: 540px;
    background: #0B0F17;
    z-index: 40;
    display: none;
  }}
  .venetian-left {{ left: 0; border-right: 6px solid #00D67F; }}
  .venetian-right {{ right: 0; border-left: 6px solid #B8FF3B; }}
  /* Split Curtain Doors */
  .curtain-top, .curtain-bottom {{
    position: absolute;
    left: 0;
    right: 0;
    height: 960px;
    background: #0B0F17;
    z-index: 40;
    display: none;
  }}
  .curtain-top {{ top: 0; border-bottom: 6px solid #B8FF3B; }}
  .curtain-bottom {{ bottom: 0; border-top: 6px solid #00D67F; }}
  /* Color Inversion Circle Wipe */
  #invCircle {{
    position: absolute;
    left: 540px;
    top: 960px;
    width: 100px;
    height: 100px;
    margin-left: -50px;
    margin-top: -50px;
    border-radius: 50%;
    background: #B8FF3B;
    z-index: 45;
    display: none;
  }}
  /* Captions bar (Punchline Hold) */
  #captionBox {{
    position: absolute;
    left: 72px;
    width: 790px;
    bottom: 460px;
    z-index: 50;
    text-align: center;
    pointer-events: none;
  }}
  .cap-pill {{
    display: inline-block;
    background: rgba(11, 15, 23, 0.88);
    border: 3px solid rgba(184, 255, 59, 0.55);
    border-radius: 24px;
    padding: 18px 34px;
    font-size: 40px;
    font-weight: 800;
    line-height: 1.22;
    color: #FFFFFF;
  }}
  .cap-punch {{
    color: #B8FF3B;
    display: inline-block;
  }}
</style>
</head>
<body>
<div id="stage">

  <!-- BEAT 1: HOOK (0.00 - 3.37s) -->
  <div id="s1" class="scene">
    <img id="s1bg" class="bg-photo" src="{CONCERT_IMG}" alt="" />
    <div class="vignette"></div>
    <div id="s1sun" class="sunburst"></div>
    <div id="s1marquee" class="marquee-bar" style="top: 230px;">
      INTEIRA É O DOBRO • PAGUE 50% EM SHOWS E CINEMAS • LEI 12.933/2013 • INTEIRA É O DOBRO • PAGUE 50% EM SHOWS E CINEMAS • LEI 12.933/2013 •
    </div>
    <div class="safe" style="top: 330px;">
      <div id="s1badge" class="badge badge-red" style="margin-bottom: 38px;">PARE DE PAGAR O DOBRO</div>
      <div class="mask-wrap"><div id="s1l1" class="h1">AINDA PAGA</div></div>
      <div class="mask-wrap"><div id="s1l2" class="h1 lime">INTEIRA EM SHOW</div></div>
      <div class="mask-wrap"><div id="s1l3" class="h1">E CINEMA?</div></div>

      <!-- Ticket price shock visual -->
      <div id="s1card" style="margin-top: 64px; width: 780px; background: rgba(11,15,23,0.92); border: 4px solid #00D67F; border-radius: 34px; padding: 38px 42px; display: flex; justify-content: space-between; align-items: center;">
        <div>
          <div style="font-size: 26px; font-weight: 700; color: #94A3B8; text-transform: uppercase;">Ingresso Show</div>
          <div style="font-size: 62px; font-weight: 900; color: #FF4D4D; text-decoration: line-through;">R$ 800</div>
        </div>
        <div style="font-size: 56px; font-weight: 900; color: #B8FF3B;">→</div>
        <div style="text-align: right;">
          <div style="font-size: 26px; font-weight: 800; color: #00D67F; text-transform: uppercase;">Com Meia-Entrada</div>
          <div style="font-size: 72px; font-weight: 900; color: #B8FF3B;">R$ 400</div>
        </div>
      </div>
    </div>
  </div>

  <!-- BEAT 2: PRICE SHOCK & LEGALITY (2.93 - 9.24s) -->
  <div id="s2" class="scene">
    <img id="s2bg" class="bg-photo" src="{CINEMA_IMG}" alt="" />
    <div class="vignette"></div>
    <div id="s2sun" class="sunburst"></div>
    <div class="safe" style="top: 300px;">
      <div id="s2badge" class="badge badge-lime" style="margin-bottom: 34px;">100% DENTRO DA LEI 12.933/2013</div>
      <div class="mask-wrap"><div id="s2l1" class="h2">VOCÊ RASGA DINHEIRO</div></div>
      <div class="mask-wrap"><div id="s2l2" class="h2 lime">PAGANDO VALOR CHEIO</div></div>

      <!-- Comparison Cards -->
      <div style="margin-top: 52px; width: 840px; display: flex; gap: 26px;">
        <div id="s2c1" style="flex: 1; background: rgba(255,59,48,0.16); border: 4px solid #FF3B30; border-radius: 30px; padding: 34px;">
          <div style="font-size: 24px; font-weight: 800; color: #FCA5A5;">PAGANDO INTEIRA</div>
          <div style="font-size: 62px; font-weight: 900; color: #FFFFFF; margin-top: 14px;">R$ 1.856</div>
          <div style="font-size: 24px; color: #CBD5E1; margin-top: 10px;">gastos por ano</div>
        </div>
        <div id="s2c2" style="flex: 1; background: rgba(0,214,127,0.2); border: 4px solid #B8FF3B; border-radius: 30px; padding: 34px;">
          <div style="font-size: 24px; font-weight: 800; color: #B8FF3B;">COM MEIAFÁCIL</div>
          <div style="font-size: 62px; font-weight: 900; color: #B8FF3B; margin-top: 14px;">+R$ 928</div>
          <div style="font-size: 24px; color: #ECFDF5; margin-top: 10px;">economizados/ano</div>
        </div>
      </div>
    </div>
  </div>

  <!-- BEAT 3: IFRS 40H+ & 3D CARD FLIP (8.80 - 14.59s) -->
  <div id="s3" class="scene" style="background: radial-gradient(circle at 50% 25%, #0F2922 0%, #0B0F17 70%);">
    <div id="s3sun" class="sunburst"></div>
    <div class="safe" style="top: 290px;">
      <div id="s3badge" class="badge badge-emerald" style="margin-bottom: 30px;">MESMO JÁ FORMADO · TODO BRASIL</div>
      <div class="mask-wrap"><div id="s3l1" class="h2">CURSO GRATUITO 40H+</div></div>
      <div class="mask-wrap"><div id="s3l2" class="h2 emerald">EM INSTITUTO FEDERAL</div></div>

      <!-- Functional 3D Flip 180: Enrollment PDF -> Official CIE/DNE Card -->
      <div class="flip-stage">
        <div id="s3flipRig" class="flip-rig">
          <div id="s3front" class="flip-face card-front">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="background:#00D67F; color:#0B0F17; font-size:24px; font-weight:900; padding:10px 22px; border-radius:14px;">IFRS · MOODLE OFICIAL</span>
              <span style="font-size:26px; font-weight:800; color:#B8FF3B;">40 HORAS · R$ 0</span>
            </div>
            <div>
              <div style="font-size:44px; font-weight:900; color:#FFFFFF;">COMPROVANTE DE INSCRIÇÃO</div>
              <div style="font-size:28px; color:#94A3B8; margin-top:10px;">Administração Estratégica · PDF liberado na hora</div>
            </div>
            <div style="font-size:24px; font-weight:700; color:#00D67F;">✓ Aceito em todos os estados do Brasil</div>
          </div>

          <div id="s3back" class="flip-face card-back">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="background:#0B0F17; color:#B8FF3B; font-size:26px; font-weight:900; padding:10px 24px; border-radius:14px;">CIE · DNE 2026</span>
              <span style="font-size:28px; font-weight:900; color:#0B0F17;">50% OFF OFICIAL</span>
            </div>
            <div>
              <div style="font-size:46px; font-weight:900; color:#FFFFFF;">CARTEIRINHA DIGITAL</div>
              <div style="font-size:28px; color:#ECFDF5; margin-top:8px;">QR Code Ativo · Shows, Cinemas & Eventos</div>
            </div>
            <div style="font-size:26px; font-weight:800; color:#0B0F17; background:rgba(255,255,255,0.85); padding:10px 20px; border-radius:14px; align-self:flex-start;">
              DIGITAL LIBERADA NO MESMO DIA
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- BEAT 4: WEB APP MEIAFACIL + SVG CONNECTORS (14.15 - 20.36s) -->
  <div id="s4" class="scene" style="background: linear-gradient(160deg, #0B0F17 0%, #0D1F1B 100%);">
    <div id="s4sun" class="sunburst"></div>
    <div class="safe" style="top: 280px;">
      <div id="s4badge" class="badge badge-lime" style="margin-bottom: 26px;">TUDO PRONTO NO CELULAR</div>
      <div class="mask-wrap"><div id="s4l1" class="h2">WEB APP <span class="emerald">MEIAFÁCIL</span></div></div>

      <!-- 3-step App Cards + SVG Draw-On Connector -->
      <div style="position: relative; width: 840px; margin-top: 44px; display: flex; flex-direction: column; gap: 28px;">
        <svg width="840" height="580" style="position:absolute; top:0; left:0; pointer-events:none; z-index:1;">
          <line id="s4line" x1="76" y1="75" x2="76" y2="500" stroke="#B8FF3B" stroke-width="8" stroke-linecap="round" stroke-dasharray="430" stroke-dashoffset="430" />
        </svg>

        <div id="s4item1" style="position:relative; z-index:2; display:flex; align-items:center; gap:28px; background:rgba(255,255,255,0.07); border:3px solid rgba(0,214,127,0.45); border-radius:28px; padding:30px 34px;">
          <div style="width:84px; height:84px; border-radius:22px; background:#00D67F; color:#0B0F17; font-size:40px; font-weight:900; display:flex; align-items:center; justify-content:center; flex-shrink:0;">1</div>
          <div>
            <div style="font-size:36px; font-weight:900; color:#FFFFFF;">Cursos 40h+ Filtrados</div>
            <div style="font-size:25px; color:#CBD5E1; margin-top:4px;">Sem Informática · Zero risco de recusa</div>
          </div>
        </div>

        <div id="s4item2" style="position:relative; z-index:2; display:flex; align-items:center; gap:28px; background:rgba(255,255,255,0.07); border:3px solid rgba(184,255,59,0.55); border-radius:28px; padding:30px 34px;">
          <div style="width:84px; height:84px; border-radius:22px; background:#B8FF3B; color:#0B0F17; font-size:40px; font-weight:900; display:flex; align-items:center; justify-content:center; flex-shrink:0;">2</div>
          <div>
            <div style="font-size:36px; font-weight:900; color:#FFFFFF;">Estúdio Foto 3x4 Embutido</div>
            <div style="font-size:25px; color:#CBD5E1; margin-top:4px;">Enquadre sua selfie e baixe pronta em 10s</div>
          </div>
        </div>

        <div id="s4item3" style="position:relative; z-index:2; display:flex; align-items:center; gap:28px; background:rgba(255,255,255,0.07); border:3px solid rgba(0,214,127,0.45); border-radius:28px; padding:30px 34px;">
          <div style="width:84px; height:84px; border-radius:22px; background:#00D67F; color:#0B0F17; font-size:40px; font-weight:900; display:flex; align-items:center; justify-content:center; flex-shrink:0;">3</div>
          <div>
            <div style="font-size:36px; font-weight:900; color:#FFFFFF;">Checklist & Campos Copiáveis</div>
            <div style="font-size:25px; color:#CBD5E1; margin-top:4px;">Copie e cole na emissora oficial sem errar</div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- BEAT 5: PRICE ANCHOR OFFER (19.92 - 25.04s) -->
  <div id="s5" class="scene">
    <img id="s5bg" class="bg-photo" src="{CONCERT_IMG}" alt="" />
    <div class="vignette" style="background: rgba(11,15,23,0.82);"></div>
    <div id="s5sun" class="sunburst"></div>
    <div class="safe" style="top: 310px;">
      <div id="s5badge" class="badge badge-lime" style="margin-bottom: 34px;">1 ÚNICO SHOW PAGA TUDO COM SOBRA</div>
      <div class="mask-wrap"><div id="s5l1" class="h2">ACESSO VITALÍCIO</div></div>

      <div id="s5priceBox" style="margin-top: 52px; width: 780px; background: #FFFFFF; color: #0B0F17; border-radius: 40px; padding: 54px 48px; text-align: center; border: 8px solid #B8FF3B;">
        <div style="font-size: 32px; font-weight: 800; color: #64748B; text-decoration: line-through;">DE R$ 67,00</div>
        <div style="font-size: 132px; font-weight: 900; line-height: 1; color: #0B0F17; margin: 14px 0; letter-spacing: -4px;">R$ 27,90</div>
        <div style="font-size: 28px; font-weight: 800; color: #059669;">PAGAMENTO ÚNICO · PIX OU CARTÃO</div>
        <div style="font-size: 22px; color: #475569; margin-top: 16px;">Garantia de 7 dias · Taxa da emissora paga à parte à entidade</div>
      </div>
    </div>
  </div>

  <!-- BEAT 6: END-CARD CTA + FLAT LOGO (24.60 - 29.00s) -->
  <div id="s6" class="scene" style="background: #0B0F17;">
    <div id="s6sun" class="sunburst"></div>
    <div class="safe" style="top: 360px;">
      <!-- 100% Flat Geometric Brand Logo -->
      <div id="s6logo" style="display:flex; align-items:center; gap:24px; margin-bottom: 48px;">
        <div style="width:112px; height:112px; border-radius:28px; background:#00D67F; display:flex; align-items:center; justify-content:center;">
          <svg width="68" height="68" viewBox="0 0 24 24" fill="none">
            <rect x="2" y="5" width="20" height="14" rx="3" fill="#0B0F17"/>
            <rect x="6" y="8.5" width="5" height="6.5" rx="1" fill="#00D67F"/>
            <rect x="13" y="9" width="5" height="2" rx="1" fill="#B8FF3B"/>
            <rect x="13" y="12.5" width="3.5" height="2" rx="1" fill="#00D67F"/>
          </svg>
        </div>
        <div style="font-size: 86px; font-weight: 900; letter-spacing: -2px;">Meia<span class="emerald">Fácil</span></div>
      </div>

      <div class="mask-wrap"><div id="s6h1" class="h1">PARE DE PAGAR</div></div>
      <div class="mask-wrap"><div id="s6h2" class="h1 lime">INTEIRA HOJE</div></div>

      <div id="s6cta" style="margin-top: 64px; background: #00D67F; color: #0B0F17; font-size: 46px; font-weight: 900; padding: 34px 72px; border-radius: 28px; letter-spacing: 1px;">
        TOQUE EM SAIBA MAIS ↓
      </div>

      <div style="margin-top: 38px; font-size: 26px; font-weight: 700; color: #94A3B8;">
        Acesso imediato · R$ 27,90 · Lei 12.933/2013
      </div>
    </div>
  </div>

  <!-- Transition Overlays -->
  <div id="vLeft" class="venetian-left"></div>
  <div id="vRight" class="venetian-right"></div>
  <div id="cTop" class="curtain-top"></div>
  <div id="cBot" class="curtain-bottom"></div>
  <div id="invCircle"></div>

  <!-- Punchline Hold Captions -->
  <div id="captionBox">
    <div id="capPill" class="cap-pill"></div>
  </div>
</div>

<script>
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const easeOut = x => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
  const easeInOut = x => {{
    x = clamp(x, 0, 1);
    return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  }};
  const springOut = x => {{
    x = clamp(x, 0, 1);
    if (x === 0 || x === 1) return x;
    const c4 = (2 * Math.PI) / 3;
    return Math.pow(2, -9 * x) * Math.sin((x * 9 - 0.75) * c4) + 1;
  }};

  // Punchline Hold Caption Cue Sheet (locked to real WAV pauses)
  const CAPS = [
    [0.00, 3.10, 'Ainda paga o dobro em ', 'SHOW E CINEMA?'],
    [3.20, 5.55, 'Enquanto você rasga dinheiro na ', 'INTEIRA...'],
    [5.65, 8.95, 'Milhares pagam metade — ', '100% NA LEI'],
    [9.08, 14.30, 'Curso grátis de 40h no ', 'INSTITUTO FEDERAL'],
    [14.42, 20.05, 'App MeiaFácil: cursos + foto 3x4 ', 'SEM RECUSA'],
    [20.18, 22.48, 'Um único show já ', 'PAGA TUDO'],
    [22.58, 24.75, 'Acesso vitalício por ', 'R$ 27,90'],
    [24.90, 28.90, 'Toque em Saiba Mais ', 'HOJE MESMO']
  ];

  function showScene(id, show) {{
    const el = document.getElementById(id);
    if (show) {{
      el.style.display = 'block';
      el.style.visibility = 'visible';
    }} else {{
      el.style.display = 'none';
      el.style.visibility = 'hidden';
    }}
  }}

  window.renderAt = function(t) {{
    // Reset transition overlays
    document.getElementById('vLeft').style.display = 'none';
    document.getElementById('vRight').style.display = 'none';
    document.getElementById('cTop').style.display = 'none';
    document.getElementById('cBot').style.display = 'none';
    document.getElementById('invCircle').style.display = 'none';

    // Scene active windows (with 0.44s overlaps)
    const a1 = t < 3.40;
    const a2 = t >= 2.90 && t < 9.28;
    const a3 = t >= 8.76 && t < 14.62;
    const a4 = t >= 14.12 && t < 20.38;
    const a5 = t >= 19.88 && t < 25.08;
    const a6 = t >= 24.58;

    showScene('s1', a1);
    showScene('s2', a2);
    showScene('s3', a3);
    showScene('s4', a4);
    showScene('s5', a5);
    showScene('s6', a6);

    // ---- BEAT 1 (0.00 - 3.37) + T1 Diagonal Slice Whip-Pan (2.93 - 3.37) ----
    if (a1) {{
      const s1 = document.getElementById('s1');
      s1.style.zIndex = 10;
      const pT1 = clamp((t - 2.93) / 0.44, 0, 1);
      const eT1 = easeInOut(pT1);
      s1.style.transform = pT1 > 0
        ? `translate3d(${{-1150 * eT1}}px, 0, 0) skewX(${{-10 * Math.sin(Math.PI * pT1)}}deg)`
        : 'translate3d(0,0,0)';

      document.getElementById('s1bg').style.transform = `scale(${{1.05 + 0.08 * (t / 3.4)}}) translateY(${{-20 * (t / 3.4)}}px)`;
      document.getElementById('s1sun').style.transform = `rotate(${{t * 14}}deg)`;
      document.getElementById('s1marquee').style.transform = `translate3d(${{-t * 240}}px, 0, 0)`;

      const p1 = springOut(t / 0.55);
      document.getElementById('s1badge').style.transform = `scale(${{0.7 + 0.3 * p1}})`;
      document.getElementById('s1l1').style.transform = `translateY(${{(1 - easeOut(t / 0.38)) * 110}}px)`;
      document.getElementById('s1l2').style.transform = `translateY(${{(1 - easeOut((t - 0.12) / 0.42)) * 110}}px)`;
      document.getElementById('s1l3').style.transform = `translateY(${{(1 - easeOut((t - 0.24) / 0.42)) * 110}}px)`;
      const pc = springOut((t - 0.45) / 0.65);
      document.getElementById('s1card').style.transform = `scale(${{0.78 + 0.22 * pc}}) translateY(${{(1 - pc) * 60}}px)`;
    }}

    // ---- BEAT 2 (2.93 - 9.24) + T2 Venetian Split Slide (8.80 - 9.24) ----
    if (a2) {{
      const s2 = document.getElementById('s2');
      s2.style.zIndex = 12;
      const pT1 = clamp((t - 2.93) / 0.44, 0, 1);
      const eT1 = easeInOut(pT1);
      s2.style.transform = pT1 < 1
        ? `translate3d(${{1150 * (1 - eT1)}}px, 0, 0) skewX(${{-8 * Math.sin(Math.PI * pT1)}}deg)`
        : 'translate3d(0,0,0)';

      const lt = Math.max(0, t - 3.05);
      document.getElementById('s2bg').style.transform = `scale(${{1.04 + 0.08 * (lt / 6.2)}})`;
      document.getElementById('s2sun').style.transform = `rotate(${{-t * 12}}deg)`;
      document.getElementById('s2l1').style.transform = `translateY(${{(1 - easeOut(lt / 0.45)) * 100}}px)`;
      document.getElementById('s2l2').style.transform = `translateY(${{(1 - easeOut((lt - 0.15) / 0.45)) * 100}}px)`;
      const c1 = springOut((lt - 0.4) / 0.6);
      const c2 = springOut((lt - 2.3) / 0.65);
      document.getElementById('s2c1').style.transform = `scale(${{0.8 + 0.2 * c1}})`;
      document.getElementById('s2c2').style.transform = `scale(${{0.75 + 0.25 * c2}})`;
    }}

    // T2 Venetian Split Slide overlay (8.80 - 9.24)
    if (t >= 8.80 && t <= 9.24) {{
      const p = (t - 8.80) / 0.44;
      const closed = p < 0.5 ? easeInOut(p * 2) : easeInOut((1 - p) * 2);
      const vl = document.getElementById('vLeft');
      const vr = document.getElementById('vRight');
      vl.style.display = 'block';
      vr.style.display = 'block';
      vl.style.transform = `translate3d(${{-540 * (1 - closed)}}px, 0, 0)`;
      vr.style.transform = `translate3d(${{540 * (1 - closed)}}px, 0, 0)`;
    }}

    // ---- BEAT 3 (9.02 - 14.59): IFRS 40h+ + 3D Card Flip 180 ----
    if (a3) {{
      const s3 = document.getElementById('s3');
      s3.style.zIndex = t >= 9.02 ? 15 : 8;
      const lt = Math.max(0, t - 9.02);
      document.getElementById('s3sun').style.transform = `rotate(${{t * 15}}deg)`;
      document.getElementById('s3l1').style.transform = `translateY(${{(1 - easeOut(lt / 0.42)) * 100}}px)`;
      document.getElementById('s3l2').style.transform = `translateY(${{(1 - easeOut((lt - 0.14) / 0.42)) * 100}}px)`;

      // Functional 3D Flip 0 -> 180deg between lt=2.2s and lt=3.2s
      const fp = easeInOut(clamp((lt - 2.1) / 1.0, 0, 1));
      const deg = fp * 180;
      document.getElementById('s3flipRig').style.transform = `rotateY(${{deg}}deg)`;
      const showBack = deg >= 90;
      document.getElementById('s3front').style.visibility = showBack ? 'hidden' : 'visible';
      document.getElementById('s3back').style.visibility = showBack ? 'visible' : 'hidden';
    }}

    // ---- BEAT 4 (14.15 - 20.36) with T3 Card Portal + Iris Reveal (14.15 - 14.59) ----
    if (a4) {{
      const s4 = document.getElementById('s4');
      s4.style.zIndex = 20;
      const pT3 = clamp((t - 14.15) / 0.44, 0, 1);
      const r = 4 + 135 * easeInOut(pT3);
      s4.style.clipPath = pT3 < 1 ? `circle(${{r}}% at 50% 48%)` : 'none';

      const lt = Math.max(0, t - 14.30);
      document.getElementById('s4sun').style.transform = `rotate(${{-t * 12}}deg)`;
      document.getElementById('s4l1').style.transform = `translateY(${{(1 - easeOut(lt / 0.4)) * 100}}px)`;

      // SVG Draw-On Connector + staggered cards
      const lineP = easeOut(clamp((lt - 0.35) / 2.8, 0, 1));
      document.getElementById('s4line').setAttribute('stroke-dashoffset', String(430 * (1 - lineP)));

      const i1 = springOut((lt - 0.25) / 0.6);
      const i2 = springOut((lt - 1.65) / 0.6);
      const i3 = springOut((lt - 3.05) / 0.6);
      document.getElementById('s4item1').style.transform = `translateX(${{(1 - i1) * 140}}px) scale(${{0.9 + 0.1 * i1}})`;
      document.getElementById('s4item2').style.transform = `translateX(${{(1 - i2) * 140}}px) scale(${{0.9 + 0.1 * i2}})`;
      document.getElementById('s4item3').style.transform = `translateX(${{(1 - i3) * 140}}px) scale(${{0.9 + 0.1 * i3}})`;
    }}

    // T4 Split Curtain Doors overlay (19.92 - 20.36)
    if (t >= 19.92 && t <= 20.36) {{
      const p = (t - 19.92) / 0.44;
      const closed = p < 0.5 ? easeInOut(p * 2) : easeInOut((1 - p) * 2);
      const ct = document.getElementById('cTop');
      const cb = document.getElementById('cBot');
      ct.style.display = 'block';
      cb.style.display = 'block';
      ct.style.transform = `translate3d(0, ${{-960 * (1 - closed)}}px, 0)`;
      cb.style.transform = `translate3d(0, ${{960 * (1 - closed)}}px, 0)`;
    }}

    // ---- BEAT 5 (20.14 - 25.04): Price Anchor R$ 27,90 ----
    if (a5) {{
      const s5 = document.getElementById('s5');
      s5.style.zIndex = t >= 20.14 ? 25 : 18;
      const lt = Math.max(0, t - 20.14);
      document.getElementById('s5bg').style.transform = `scale(${{1.05 + 0.08 * (lt / 5.0)}})`;
      document.getElementById('s5sun').style.transform = `rotate(${{t * 16}}deg)`;
      document.getElementById('s5l1').style.transform = `translateY(${{(1 - easeOut(lt / 0.4)) * 100}}px)`;
      const pb = springOut((lt - 0.35) / 0.7);
      const pulse = 1 + 0.025 * Math.sin(lt * 6);
      document.getElementById('s5priceBox').style.transform = `scale(${{(0.72 + 0.28 * pb) * pulse}})`;
    }}

    // T5 Color-Inversion Circle (24.60 - 25.04)
    if (t >= 24.60 && t <= 25.04) {{
      const p = (t - 24.60) / 0.44;
      const sc = p < 0.5 ? easeInOut(p * 2) * 26 : easeInOut((1 - p) * 2) * 26;
      const ic = document.getElementById('invCircle');
      ic.style.display = 'block';
      ic.style.transform = `scale(${{Math.max(0.1, sc)}})`;
    }}

    // ---- BEAT 6 (24.82 - 29.00): End-Card CTA + Flat Logo ----
    if (a6) {{
      const s6 = document.getElementById('s6');
      s6.style.zIndex = t >= 24.82 ? 30 : 22;
      const lt = Math.max(0, t - 24.82);
      document.getElementById('s6sun').style.transform = `rotate(${{t * 14}}deg)`;
      const lg = springOut(lt / 0.65);
      document.getElementById('s6logo').style.transform = `scale(${{0.75 + 0.25 * lg}})`;
      document.getElementById('s6h1').style.transform = `translateY(${{(1 - easeOut((lt - 0.1) / 0.42)) * 110}}px)`;
      document.getElementById('s6h2').style.transform = `translateY(${{(1 - easeOut((lt - 0.22) / 0.42)) * 110}}px)`;
      const ctaPulse = 1 + 0.04 * Math.sin(lt * 7.5);
      const ctaIn = springOut((lt - 0.4) / 0.65);
      document.getElementById('s6cta').style.transform = `scale(${{(0.7 + 0.3 * ctaIn) * ctaPulse}})`;
    }}

    // ---- Punchline Hold Captions ----
    const capPill = document.getElementById('capPill');
    let activeCap = null;
    for (const c of CAPS) {{
      if (t >= c[0] && t <= c[1]) {{ activeCap = c; break; }}
    }}
    if (activeCap) {{
      capPill.style.display = 'inline-block';
      const punchT = (t - activeCap[0]) / Math.max(0.2, activeCap[1] - activeCap[0]);
      const punchScale = punchT > 0.45 ? (1 + 0.08 * Math.sin(clamp((punchT - 0.45) / 0.25, 0, 1) * Math.PI)) : 1;
      capPill.innerHTML = `${{activeCap[2]}}<span class="cap-punch" style="transform:scale(${{punchScale}})">${{activeCap[3]}}</span>`;
    }} else {{
      capPill.style.display = 'none';
    }}
  }};

  window.renderAt(0);
</script>
</body>
</html>
"""

out_html = os.path.join(OUT_DIR, "scene.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(HTML)
print("Wrote", out_html, f"({len(HTML)/1024:.1f} KB)")
