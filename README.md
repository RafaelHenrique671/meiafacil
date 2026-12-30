# MeiaFácil — Página de Vendas, Web App & Criativo Motion 9:16

Repositório completo do produto digital **MeiaFácil — Assistente da Carteirinha de Estudante**, pronto para deploy em 1 clique na **Vercel**, integrado ao checkout da **Cakto (R$ 27,90)** e acompanhado do criativo **Motion Design 9:16** pronto para **Meta Ads (Reels & Stories)**.

---

## Estrutura de Arquivos

| Arquivo | Função |
| --- | --- |
| `index.html` | **Página de Vendas oficial** (App Motion + copy direta, R$ 27,90, integrada ao checkout ativo da Cakto). |
| `app.html` | **Web App MeiaFácil** (entregue ao comprador via Cakto Members: cursos 40h+ IFRS filtrados, Estúdio Foto 3x4, Checklist Anti-Recusa e Calculadora de Economia). |
| `vercel.json` | Configuração de rotas da Vercel (`/` → `index.html`, `/app` → `app.html`). |
| `central_ads.html` | Central interativa de Meta Ads (3 mockups de Reels copiáveis, simulador de ROI de R$ 30 a R$ 200/dia e guia anti-bloqueio). |
| `roteiros_e_lancamento.md` | 3 roteiros completos de criativos + checklist passo a passo de lançamento. |
| `meiafacil_ad_motion_9x16.mp4` | **Criativo Motion 9:16 pronto para subir no Meta Ads** (`1080×1920`, 30fps, 29s, `-14.0 LUFS`). |
| `meiafacil_preview_4x4.png` | Grade visual 4×4 dos 16 momentos-chave do criativo. |
| `meiafacil_transitions.png` | Strip de inspeção das 5 transições sobrepostas. |
| `motion_build_scene.py` | Gerador da cena HTML/CSS determinística (`window.renderAt(t)`) do criativo motion. |
| `motion_master_audio.py` | Masterização broadcast do áudio (locução Leda pt-BR + trilha 120 BPM + sidechain ducking + SFX + `-14 LUFS`). |
| `motion_render_cdp.py` | Renderizador determinístico via Chromium CDP + FFmpeg (H.264 High, BT.709, AAC 192k). |
| `motion_qa_and_previews.py` | Script de auditoria automatizada (OpenCV MAD, `freezedetect`, `ebur128`, `ffprobe` e geração das tiras de preview). |

---

## 1. Página de Vendas (`index.html`)

- **Preço configurado:** **R$ 27,90** (pagamento único, Pix ou Cartão, já cobrindo as taxas da Cakto).
- **Checkout Cakto ativo:** `https://pay.cakto.com.br/cgur7co_1583414`
- **Compliance Meta Ads:** copy agressiva e direta, 100% dentro da Lei 12.933/2013 (meia-entrada em shows, cinemas, teatros e eventos culturais — sem prometer transporte público e com aviso transparente da taxa da emissora paga à parte).
- **Como atualizar o Pixel da Meta:** abra `index.html`, localize o `<head>` e cole o snippet do seu Meta Pixel antes de `</head>`.

### Deploy na Vercel (1 clique)
1. Acesse [vercel.com/new](https://vercel.com/new) e conecte sua conta GitHub.
2. Importe este repositório (`meiafacil`) com as configurações padrão (**Framework Preset: Other**).
3. Clique em **Deploy**.
4. Sua página de vendas ficará no ar em `https://SEU-DOMINIO.vercel.app/` e o Web App em `https://SEU-DOMINIO.vercel.app/app`.

---

## 2. Web App MeiaFácil (`app.html`)

Entregue este link (`https://SEU-DOMINIO.vercel.app/app`) dentro da área de membros da Cakto (**Cakto Members V3**).

### Configuração obrigatória antes do tráfego (Link de Afiliado)
Abra `app.html`, procure por `APP_CONFIG` no `<script>` e substitua o placeholder pelo seu link de afiliado da emissora (FESN / Monetizze):

```js
const APP_CONFIG = {
  affiliateUrl: "https://SEU-LINK-DE-AFILIADO-AQUI.com.br"
};
```

### Recursos do Web App
- **Curadoria de 9 cursos gratuitos 40h+ do IFRS** (excluindo cursos da área de Informática para evitar recusa na emissão).
- **Estúdio de Foto 3×4 embutido** (HTML5 Canvas: envia selfie, enquadra no molde 3×4 e baixa pronta em segundos).
- **Checklist Anti-Recusa** com botões de copiar dados e conferência passo a passo.
- **Calculadora de Economia Anual** (shows + cinemas).

---

## 3. Criativo Motion 9:16 (`meiafacil_ad_motion_9x16.mp4`)

Pronto para upload direto no **Gerenciador de Anúncios da Meta** (posicionamentos Reels e Stories).

### Especificações Técnicas & QA Medido
- **Resolução e FPS:** `1080×1920` (9:16), `30 fps`, `29,0s` (`870` frames), `10,87 MB`
- **Codec de Vídeo:** H.264 High (`yuv420p`, `bt709`, `+faststart`)
- **Áudio Masterizado:** AAC `192 kbps`, `48 kHz` estéreo, **`-14.0 LUFS`**, `LRA 1.6 LU`, pico `-1.6 dBFS`
- **QA Automatizado:** `0` congelamentos (`freezedetect`), `hook_mean_mad = 2.95`, `p95_mad = 6.89`, `max_mad = 144.22`

### Estrutura dos 6 Beats e 5 Transições
1. **Beat 1 (Hook 0s–3.15s):** *"Ainda paga o dobro em show e cinema?"* (`R$ 800 → R$ 400`) → *Diagonal Slice Whip-Pan*
2. **Beat 2 (Dor/Economia 3.15s–9.02s):** *"Você rasga dinheiro pagando valor cheio"* (`R$ 1.856/ano` vs `+R$ 928 economizados`) → *Venetian Split Slide*
3. **Beat 3 (Mecanismo Legal 9.02s–14.37s):** Curso gratuito 40h+ IFRS + flip 3D do Comprovante para Carteirinha Digital CIE/DNE → *Card Portal + Iris Reveal*
4. **Beat 4 (Demonstração do App 14.37s–20.14s):** Web App MeiaFácil (Cursos filtrados, Estúdio Foto 3×4, Checklist) → *Split Curtain Doors*
5. **Beat 5 (Oferta 20.14s–24.82s):** Acesso vitalício por **R$ 27,90** (pagamento único, garantia 7 dias) → *Color-Inversion Circle*
6. **Beat 6 (CTA 24.82s–29.0s):** Logo MeiaFácil + *"Toque em Saiba Mais hoje mesmo"*

### Como re-renderizar localmente (opcional)
Requer Python 3.11+, FFmpeg, OpenCV (`opencv-python`), Pillow, NumPy e Chromium instalado:

```bash
python3 motion_build_scene.py
python3 motion_render_cdp.py
python3 motion_qa_and_previews.py
```

---

## 4. Checklist de Lançamento (Meta Ads — R$ 30/dia)

1. **Vercel:** importar este repositório e copiar a URL publicada (`https://...vercel.app`).
2. **App (`app.html`):** inserir seu `affiliateUrl` e colocar a URL `/app` na área de membros da Cakto.
3. **Meta Ads Manager:**
   - Objetivo: **Vendas** (Conversão no site / Compra ou Iniciar Finalização de Compra).
   - Orçamento: **R$ 30,00/dia** (público aberto Brasil, 18–40 anos, posicionamentos Reels e Stories).
   - Criativo: subir `meiafacil_ad_motion_9x16.mp4` + copy da `central_ads.html` ou `roteiros_e_lancamento.md`.
   - URL de destino: URL da página de vendas na Vercel.
4. **Recarga:** adicionar **R$ 30,00** na conta de anúncios e ativar a campanha.
