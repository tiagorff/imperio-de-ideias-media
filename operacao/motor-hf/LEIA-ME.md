# Motor HyperFrames (principal desde 28/11/2026)

Testado em 27/11 na nuvem: Node 22, Chromium do sistema, ffmpeg 6.1. Render "looks" ≈ 3,5 s de máquina por segundo de vídeo, ou seja, ~3,5 min para 57 s.

## Arquivos
- `base.html`: moldura fixa (tokens de cor, fontes locais, grão animado, vinheta, barra de progresso, capítulos, faixa e estilo das legendas na área segura).
- `build_hf.py`: gera `<producao>/hf/index.html` a partir de `timing.json`, `words.json` e do módulo de cenas do dia. As legendas saem dos CHUNKS (`*trecho*` = dourado).
- `exemplo_ep05.py`: exemplo real com 4 cenas do EP05 (capa com marca, cartão com tarja, nome letra a letra, contador de ano). Copie a estrutura.
- `grain.png`: textura do grão.

## Passo a passo do dia
```bash
export DO_NOT_TRACK=1
P=episodios/AAAA-MM-DD_tema/producao
cp operacao/motor-hf/exemplo_ep05.py $P/cenas_hf.py      # reescreva CHAPTERS, CHUNKS, CSS e SCENES (uma função por fala)
python3 operacao/motor-hf/build_hf.py $P $P/cenas_hf.py   # FONTDIR=/home/claude/fonts por padrão
cd $P/hf
npx -y hyperframes@0.9.104 check --json                  # zero erros
npx -y hyperframes@0.9.104 snapshot --at 0,1.5,10,20,30,40,50   # olhar .hyperframes/artifacts/snapshots/*/contact-sheet.jpg
npx -y hyperframes@0.9.104 render --quality looks -o ../video_mudo.mp4
cd ..; python3 trilha.py   # music.wav
# mixagem e codificação final (igual ao EP05):
ffmpeg -y -i narracao.mp3 -i music.wav -filter_complex "[0:a]aresample=48000,apad[v];[1:a]aresample=48000,volume=0.16[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:<TOTAL>,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -c:a pcm_s16le mix.wav
ffmpeg -y -i video_mudo.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart -shortest ../video.mp4
```
Não versione `hf/.hyperframes/`, `hf/assets/fonts` nem `video_mudo.mp4` (há um .gitignore).

## Contrato (resumo de `operacao/skills/hyperframes/SKILL.md`)
- Todo elemento temporizado: `class="clip"`, `data-start`, `data-duration` (s) e um `id`. Use `ctx.clip(...)`.
- Uma timeline pausada (`tl`); nada de `Math.random()` sem semente, `Date.now()`, timers ou `repeat:-1`.
- Não anime `display`/`visibility` de um `.clip`: anime um filho. Não ponha `transform` CSS num elemento que o GSAP transforma: use `rotate:` numa div externa, como no exemplo.
- Traço técnico que se desenha: SVG com `pathLength="1"` e tween `strokeDasharray:1, strokeDashoffset 1→0`.
- Contadores: tween de um objeto `{v}` com `onUpdate` que só troca o texto.
- `ctx.wt("palavra", depois_de)` dá o tempo de uma palavra falada; `ctx.L[i]` dá (início, fim) da fala i.

## MODO FILME (padrão desde 04/12/2026, pedido do Tiago)
O Tiago achou o visual "títulos sobre fundo preto" com cara de IA e pediu vídeo "como se fosse um filme". Aprovado o caminho **híbrido**: imagens de época geradas por IA + câmera virtual no HyperFrames. Exemplo funcional: `exemplo_filme.py` (protótipo de 17 s do EP11, em `prototipo-filme/`).

**Imagens (8–12 por episódio, uma por fala ou por par de falas):**
- Conector ElevenLabs, `creative_generate_image`, modelo `krea-3` (~150 créditos por imagem), `generations_count` 1, todas no mesmo flow. Antes da primeira, chame `creative_get_model_schema(image-generation, krea-3)` e deixe o nó em **9:16 e na maior resolução** (`creative_update_node` + `creative_run_flow_nodes`): escrever "vertical" no prompt não basta, o padrão sai 16:9 1360×768. Se não conseguir 9:16, use 16:9 e faça panorâmica lateral (como o protótipo), pré-escalando com lanczos + unsharp.
- Prompt em inglês, sempre: "cinematic film still", época e lugar exatos, lente (35mm/anamorphic), luz motivada, grão de filme, paleta, "documentary realism", **"no text, no logos, no recognizable faces"**. Pessoas de costas, fora de foco ou só mãos. **Nunca** gerar rosto de pessoa real (Silvio, Ford etc.) nem logotipo; objetos, lugares e ambientes sim. Mostre "DRAMATIZAÇÃO" pequeno na primeira cena.
- Baixe `media[].master_url` (PNG) para `<producao>/img/<nome>.png`, pré-escale com `ffmpeg -vf "scale=-1:2112:flags=lanczos,unsharp=5:5:0.6"` (ou a altura certa para 9:16) para `<producao>/img/<nome>.jpg`. O `build_hf.py` copia `img/` para `hf/assets/img/`.

**Linguagem de câmera (ver `exemplo_filme.py`):** cada cena é um plano com movimento motivado (`move()`: travelling, dolly-in, pull-back revelando, panorâmica), cortes de enquadramento dentro da cena (`cut_in()` para um close no momento da palavra-chave), whip pan com desfoque de movimento na entrada, foco que se ajusta (blur → nítido), luz que pisca, flash de 0,18 s e vazamento de luz laranja na troca de cena, gate weave (tremor sutil de projetor), sombra de leitura em cima e embaixo. Ritmo: troca de imagem ou de enquadramento a cada 1,5–3 s.

**Texto:** só nos momentos-chave (marca no gancho, nome/lugar/ano, número, revelação), Bebas grande sobre a imagem com sombra forte; legendas normais na base. A âncora de marca continua obrigatória no quadro 0 (ex.: "ANTES DO / SBT / SILVIO SANTOS VENDIA NA RUA"). Cartões de documento e tarjas continuam valendo para o loop aberto, agora flutuando sobre a cena.

**Voz:** Adam Borges (`ZqE9vIHPcrC35dZv0Svu`, biblioteca ElevenLabs), `eleven_v4`, direção mais viva: `[animado, contando um segredo]`, `[intrigado]`, `[tenso, mais rápido]`, `[surpreso]`, `[revelando]`, `[reflexivo]`. A voz Flavio Francisco foi considerada "morta" pelo Tiago (04/12).

**Custo diário estimado:** ~10 imagens × 150 + voz ~1.000 ≈ 2.500 créditos ElevenLabs.

## MODO FILME v2 — imagens GPT Image 2.6 + movimento real (padrão desde 09/12/2026, pedido do Tiago)
O Tiago aprovou o GPT Image 2.6 e pediu que as imagens "saiam no vídeo com essa qualidade e em movimento". Diagnóstico do modo filme v1: imagens krea-3 a 1K (768×1360) ampliadas ~1,5× na pré-escala e mais 1,1–1,75× pela câmera virtual (≈ 2–2,7× no total, fica mole), cobertas por sombra forte (até 0,96 de preto), `brightness(.55–.8)` e vinheta. A imagem boa ficava escura e borrada.

**Novo fluxo por episódio (tudo pelo conector ElevenLabs, mesmo flow da narração):**
1. **Imagens:** skill `operacao/skills/imagens-gpt26/SKILL.md` — `gpt-image-2.6-sunburst`, 9:16, 2K, quality high (≈ 454 créditos cada; saída 1152×2048). Uma imagem por fala (11–14). Prompt pelas regras da skill (céu/alto do quadro mais escuro e calmo para os títulos).
2. **Movimento:** cada imagem vira um clipe de 5 s com `kling-2.6-pro` (≈ 3.500 créditos cada; saída 1080×1920, 24 fps, sem áudio). `creative_add_flow_node` (node_type `video-generation`, model_id `kling-2.6-pro`, `connect_from: [node_id da imagem]` → porta `start_frame`, `model_parameters: {"aspect_ratio":"9:16","duration_secs":5,"generate_audio":false}`), depois **um único** `creative_run_flow_nodes` com todos os nós de vídeo (`estimate_only` antes). Leva ~5–6 min em paralelo. Prompt do clipe: descreva só o MOVIMENTO (câmera + uma ação contínua), não a imagem; termine com "Maintain exact appearance and lighting from the start frame, faces stay hidden, consistent characters, no deformation, no drift, no morphing, no new text, no modern objects."
3. Baixe os MP4 (`media[].master_url` com a query inteira) para `<producao>/vid/<nome>.mp4` (≈ 14 MB cada: `vid/` e `hf/assets/vid/` ficam fora do git pelo .gitignore; registre o flow_id do ElevenLabs em `fontes.md`, onde os clipes continuam guardados) e as imagens para `<producao>/img/` (o `build_hf.py` copia `vid/` para `hf/assets/vid/`).
4. **Cenas:** use `vclip()` de `exemplo_video.py`. A função de cena retorna `(html, js, media)`: o `<video>` fica na raiz, por baixo da cena (o HyperFrames recusa `<video>` temporizado dentro de outro elemento temporizado). Câmera: só um push lento no wrapper (`#x-cam`, scale 1.0→1.06); o próprio clipe já se move. **Nada de filtro CSS no vídeo** (regra 11 do HyperFrames): para escurecer, use a `.shade`.
5. **Grade clara:** `.shade` nova (0,62 no topo → 0 no meio → 0,82 na base), sem `brightness()` nas imagens. Falas com mais de 5 s: depois do fim do clipe, corte para a imagem parada do mesmo plano (`shot()` + `cut_in`) com um push curto, ou para o clipe da fala seguinte; não esticar nem congelar o vídeo.
6. Com vídeo de verdade o MP4 final fica maior: se passar de 50 MB em CRF 21, recodifique em CRF 23–24.
7. Imagens paradas (cartões, carimbos, capa) continuam como antes; o `check` precisa zerar os erros. Render "looks" com 14 vídeos: medir e registrar (o teste de 4,6 s levou ~40 s).

**Custo por episódio (estimado):** voz ~1.000 + 14 imagens × 454 ≈ 6.400 + 14 clipes × 3.500 ≈ 49.000 → **≈ 56.000 créditos ElevenLabs**. Saldo em 09/12/2026: plano anual com 33.010.000 créditos (renova em 30/11/2027), excedente cobrado: US$ 0.

**REGRA DE CUSTO (pedido do Tiago, 09/12/2026): só créditos da ElevenLabs.**
- Antes das gerações pagas, chame `account_get_usage` e some os `estimate_only`. Se créditos restantes (`character_limit − character_count`) não cobrirem o episódio, ou se `current_overage` for diferente de 0, NÃO gere os clipes: faça o episódio com as imagens paradas (modo filme v1, câmera virtual) e avise. Nunca compre créditos, nunca ative cobrança por uso, nunca mude de plano.
- Não use Higgsfield, Metricool, HeyGen (TTS, música, cloud render, Studio Pro), nenhuma API paga nem nenhum outro serviço que cobre. Buffer (plano gratuito), GitHub e HyperFrames local são gratuitos.
- Seedance 2.5 em 1080p custa ~51.700 créditos por clipe de 5 s (720p ~23.100): não usar. Kling 2.6 Pro é o padrão.

**Render longo (aprendido no EP19, 11/12/2026):** com 14 clipes o render "looks" leva ≈ 11 min, mais que o limite de 10 min de uma chamada de shell. Em segundo plano comum o HyperFrames se cancela (`render_cancelled_parent_exited`). Use:
`setsid bash -c "DO_NOT_TRACK=1 HYPERFRAMES_RENDER_DETACHED=1 ~/.npm/_npx/<hash>/node_modules/.bin/hyperframes render --quality looks -o ../video_mudo.mp4 > /tmp/render.log 2>&1; echo EXIT \$? >> /tmp/render.log" < /dev/null > /dev/null 2>&1 & disown` e acompanhe o log até aparecer `EXIT 0`.

**Ajustes do EP24 (16/12/2026), ver `episodios/2026-12-16_encol/producao/cenas_hf.py`:** (1) base do quadro mais clara (`.shade`, `#vig` e `#capband` sobrescritos no CSS do episódio): a sombra antiga escondia a ação na metade de baixo; (2) falas acima de 4,9 s continuam no último quadro do próprio clipe (`img/<nome>_fim.jpg`), sem salto de luz; (3) `mk_timing.py` recua o fim das falas que antecedem uma pausa inserida, para a legenda não invadir a fala seguinte.
