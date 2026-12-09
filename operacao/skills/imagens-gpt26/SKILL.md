---
name: imagens-gpt26
description: Gera as imagens de época do MODO FILME do Império de Ideias com o GPT Image 2.6 (OpenAI) pelo conector ElevenLabs, sem OAuth do ChatGPT, sem proxy e sem chave de API. Adaptada em 09/12/2026 da skill gpt-image2-ratos (canal Ratos de IA), mantendo as regras de prompt dela e trocando o caminho de geração. Usar no passo de imagens do episódio, no lugar ou ao lado do krea-3.
---

# imagens-gpt26 — imagens do modo filme com GPT Image 2.6

## Origem e por que foi adaptada

O Tiago enviou em 09/12/2026 a skill `gpt-image2-ratos`. Ela gera pelo plano ChatGPT usando o login do Codex (`~/.codex/auth.json`) e um proxy de terceiro (`openai-oauth`). Isso **não roda na rotina diária**:

- a rotina roda na nuvem, num contêiner novo a cada execução, sem o login do Codex;
- `chatgpt.com` e `auth.openai.com` são bloqueados pelo proxy da nuvem (testado em 09/12: 403);
- o token do ChatGPT não pode ir para o repositório (é segredo).

O mesmo gerador (**Images 2.6** da OpenAI) está disponível no conector **ElevenLabs** que já usamos (modelos `gpt-image-2.6-sunburst` e `gpt-image-2.6-flare`). Esta skill usa esse caminho e aproveita da original o que vale para o nosso estilo: as regras de prompt. O estilo "Ratos" (pop-nerd, Lego, laboratório) **não** se aplica: o estilo aprovado é o premium/modo filme do `banco-de-historias.md`.

## Status

**APROVADA pelo Tiago em 09/12/2026 — é o padrão de imagens do modo filme** (substitui o krea-3). As imagens também viram clipes de 5 s com o Kling 2.6 Pro: fluxo completo e regra de custo em `operacao/motor-hf/LEIA-ME.md` (seção MODO FILME v2). Testes em `teste/` (mesma cena do EP16: krea-3 × GPT Image 2.6, clipe Kling e comparação em vídeo).

## Como gerar (ElevenLabs)

1. Use o mesmo flow do episódio (o da narração).
2. `creative_get_model_schema(image-generation, gpt-image-2.6-sunburst)` uma vez por execução.
3. Para cada cena: `creative_add_flow_node` com `node_type: image-generation`, `model_id: gpt-image-2.6-sunburst`, `label` = nome da imagem e
   `model_parameters: {"aspect_ratio": "9:16", "resolution": "2K", "quality": "high", "background": "opaque"}`.
   - O formato vai no parâmetro (diferente do plano ChatGPT, aqui `aspect_ratio`, `resolution` e `quality` funcionam). Mesmo assim, comece o prompt com "Vertical 9:16 cinematic film still."
4. Dispare todos os nós num único `creative_run_flow_nodes` com `generations_count: 1` (use antes `estimate_only: true` para ver o custo).
5. Consulte com `creative_get_flow_run_status` e baixe `media[].master_url` **com a query inteira** (a assinatura depende de `response-content-disposition`).
6. Pré-escale para a altura do motor: `ffmpeg -nostdin -i x.png -vf "scale=-1:2112:flags=lanczos,unsharp=5:5:0.4" -q:v 2 x.jpg` (largura resultante ≈ 1188; ajuste `IMG_W` em `cenas_hf.py`).

**Custo medido (09/12/2026):** 2K + quality high, 9:16 = ~454 créditos por imagem (krea-3 a 1K = ~249). 12 imagens ≈ 5.450 créditos. Para baratear: `resolution: 1K` ou `quality: medium` (medir antes com `estimate_only`).

**Flare × Sunburst:** os dois são do Images 2.6. Comece pelo `sunburst` (padrão do conector). Teste o `flare` se as imagens saírem "limpas demais" ou com cara de ilustração.

## Regras de prompt (herdadas da gpt-image2-ratos, adaptadas ao Império)

1. **Em inglês.** Direção técnica responde melhor em inglês.
2. **Formato primeiro:** "Vertical 9:16 cinematic film still."
3. **Lugar e época exatos:** "Amsterdam, around 1605, late afternoon", não "old Europe".
4. **Composição, não intenção:** plano (medium-wide, close-up, overhead), posição do sujeito, de onde vem a luz. "Low golden sun backlighting from the right" vale mais que "dramatic".
5. **Especificidade vence:** "heavy black wool coats, white linen collars, wide-brimmed hats" > "period clothes".
6. **Câmera e película concretas:** "35mm anamorphic lens at f/2.8, visible film grain, slight halation, Kodak Vision3 500T look". Referência de gênero ("prestige historical drama") em vez de "cinematic" genérico; não cite filmes, estúdios ou marcas.
7. **Espaço para o texto:** peça "upper third darker and calm for title text" (os títulos ficam em y 288–700).
8. **Negativos sempre:** "No readable text, no signs, no logos, no flags with symbols, no visible or recognizable faces, no modern objects, no illustration or painting look, no plastic AI skin, correct hands."
9. **Pessoas reais:** nunca o rosto de alguém real; de costas, na sombra, fora de foco ou só mãos.
10. **Texto na imagem:** não usamos (o texto entra pelo HyperFrames). Se um dia for preciso, ele vai entre aspas: `reads "texto"`.

## Referências da original (bom saber)

- Edição com referência existe no Images 2.6 (até várias imagens): no ElevenLabs, ligue um nó de imagem ao nó de geração (`connect_from`) e diga no prompt qual imagem é guia de estilo e qual é o conteúdo ("Image 1 is the STYLE GUIDE: copy ONLY its visual style..."). Útil para manter a mesma paleta entre as cenas de um episódio.
- Não gerar variações em lote sem necessidade: cada geração gasta créditos.

Fonte original: skill `gpt-image2-ratos` (canal Ratos de IA), enviada pelo Tiago em 09/12/2026. Não instalamos o proxy `openai-oauth` nem o fluxo de login do Codex.
