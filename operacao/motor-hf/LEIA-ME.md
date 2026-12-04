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
