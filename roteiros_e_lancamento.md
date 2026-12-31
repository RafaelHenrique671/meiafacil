# MeiaFácil — Roteiros de Criativos (Meta/TikTok Ads) e Checklist de Lançamento

## Regras de Ouro para Não Levar Bloqueio em Tráfego Pago
- **Nunca usar:** "jeitinho", "burlar", "falsa", "sem estudar", "hack da lei", "meia garantida sem ser estudante".
- **Sempre usar:** "curso online gratuito em Instituto Federal (40h+)", "matrícula regular", "Lei da Meia-Entrada (12.933/2013)", "assistente para evitar recusa", "foto 3x4 no padrão".

---

## Criativo 1 — Gancho "Show de R$ 800 / Conta Rápida" (UGC Direto, 35–45s)
**Formato:** 9:16, pessoa falando para a câmera segurando o celular (estilo do vídeo de referência, alta retenção).

- **00:00–00:04 (Gancho visual + fala):**
  - *Texto na tela:* **PAGAR INTEIRA EM SHOW? NUNCA MAIS.**
  - *Fala:* "Se você já terminou a escola ou a faculdade e acha que não pode mais pagar meia em show e cinema, para tudo."
- **00:04–00:15 (Mecanismo 100% legal):**
  - *Visual:* Gravação de tela mostrando o Web App MeiaFácil aberto no celular (aba Cursos 40h+).
  - *Fala:* "Institutos Federais liberam cursos online gratuitos de 40 horas para qualquer estado do Brasil. Com a matrícula ativa, você já pode pedir sua Carteirinha pela Lei da Meia-Entrada (sujeita à análise da entidade emissora)."
- **00:15–00:28 (Quebra de objeção + demonstração do App):**
  - *Visual:* Mostra o Estúdio de Foto 3x4 ajustando uma selfie e o checklist anti-recusa.
  - *Fala:* "O problema é que muita gente escolhe o curso errado, manda foto fora do padrão ou cai em link que recusa. Por isso criamos o MeiaFácil: ele filtra os cursos aceitos, recorta sua foto 3x4 na hora e te entrega o passo a passo exato."
- **00:28–00:38 (CTA):**
  - *Texto na tela:* **Web App MeiaFácil · R$ 27,90 (acesso vitalício · taxa da emissora à parte)**
  - *Fala:* "Um único ingresso de show já paga tudo com sobra. Toca em Saiba Mais agora e libera seu acesso no celular."

---

## Criativo 2 — Gancho "Os 3 Erros que Reprovam sua Carteirinha" (Educativo / Curiosidade, 35s)
**Formato:** 9:16, cortes rápidos + gravação de tela do app.

- **00:00–00:05 (Gancho):**
  - *Texto na tela:* **3 ERROS QUE REPROVAM A CARTEIRINHA**
  - *Fala:* "Se você tentou tirar a carteirinha de estudante com curso online gratuito e deu recusado, quase certeza que foi por um desses 3 erros."
- **00:05–00:22 (Corpo):**
  - *Fala:* "Erro 1: escolher curso de Informática ou abaixo de 40 horas — a triagem barra na hora. Erro 2: mandar selfie sem padrão 3x4. Erro 3: preencher a modalidade errada no formulário da emissora."
- **00:22–00:35 (Solução + CTA):**
  - *Visual:* Tela do MeiaFácil mostrando os botões "Copiar" e o filtro de cursos.
  - *Fala:* "No Web App MeiaFácil já está tudo mastigado: lista de cursos 40h+ aceitos, estúdio de foto 3x4 e campos prontos para copiar e colar. Clica no botão abaixo e faz o seu hoje."

---

## Criativo 3 — Gancho "Calculadora de Economia" (Visual / Tela do App, 30s)
**Formato:** 9:16, tela do celular gravada em primeiro plano usando o simulador de economia do app.

- **00:00–00:04 (Gancho):**
  - *Texto na tela:* **QUANTO VOCÊ PERDE POR ANO PAGANDO INTEIRA?**
  - *Fala:* "Olha essa conta rápida: dois shows de R$ 400 no ano + duas idas ao cinema por mês."
- **00:04–00:15 (Demonstração):**
  - *Visual:* Dedo mexendo nos sliders da calculadora do MeiaFácil mostrando R$ 928 economizados/ano.
  - *Fala:* "São quase mil reais que você deixa na mesa todo ano só por não ter a carteirinha oficial."
- **00:15–00:30 (Oferta + CTA):**
  - *Fala:* "Com o MeiaFácil você organiza sua matrícula gratuita de 40h+ no IFRS, gera sua foto 3x4 no padrão e recebe o caminho certo para emitir sua carteirinha digital ainda hoje. Clica em Saiba Mais."

---

## Checklist Técnico de Lançamento (Do Zero às Primeiras Vendas)

### 1. Configurar Links nos 2 Arquivos HTML
- No arquivo `meiafacil_app.html`: localize `APP_CONFIG.affiliateUrl` (linha ~362) e cole o seu **link de afiliado da entidade emissora** (ex: produto da FESN na Monetizze).
- No arquivo `meiafacil_pagina_vendas.html`: localize `LP_CONFIG.checkoutUrl` (linha ~223) e cole o link do seu **checkout próprio** (Cakto, Kiwify ou Kirvano).

### 2. Hospedagem Gratuita e Rápida (5 minutos)
- Suba os dois arquivos no **Cloudflare Pages**, **Vercel** ou **Netlify** (custo R$ 0, HTTPS automático e carregamento instantâneo no 4G).
  - Domínio principal (`meiafacil.com.br`) → `meiafacil_pagina_vendas.html` (renomear para `index.html`).
  - Subdomínio ou pasta restrita (`app.meiafacil.com.br`) → `meiafacil_app.html` (enviar o link automaticamente no e-mail de entrega do checkout).

### 3. Configuração do Checkout (Esteira D0)
- **Produto Principal:** Web App MeiaFácil — **R$ 27,90** (ou teste A/B com **R$ 19,90**).
- **Order Bump 1:** Guia VIP de Benefícios Estudantis — **R$ 9,90** (ativado no checkout).
- **Order Bump 2 (opcional):** Suporte Prioritário de Revisão no WhatsApp — **R$ 14,90**.
- **Meios de pagamento:** Pix (com desconto opcional ou liberação imediata) + Cartão de Crédito.

### 4. Estrutura Inicial de Tráfego Pago (Teste de Validação)
- **Plataforma:** Meta Ads (Instagram Reels + Stories + Feed) ou TikTok Ads.
- **Objetivo:** Conversão (Compra / Purchase) com Pixel + API de Conversões (CAPI) instalados no checkout.
- **Orçamento de teste:** R$ 50 a R$ 80/dia em 1 campanha ABO ou CBO com **1 conjunto aberto** (Brasil, 18–45 anos, sem interesses restritivos) + os **3 criativos** acima.
- **Métrica de corte (regra simples):**
  - CPA alvo no front-end: até **R$ 22–R$ 25** (empata ou lucra no D0 com o Order Bump, e a comissão de afiliado da emissora vira **lucro líquido**).
  - Se um criativo gastar R$ 35–R$ 40 sem venda e CTR < 1,2%, pause e suba nova variação de gancho.
