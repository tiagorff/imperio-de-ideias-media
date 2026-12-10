# EP18 — Airbnb: salvo por cereal (10/12/2026)

Motor: HyperFrames 0.9.104, MODO FILME v2 — 13 imagens GPT Image 2.6 (`gpt-image-2.6-sunburst`, 9:16, 2K, high) animadas com 13 clipes Kling 2.6 Pro de 5 s (sem áudio). Dramatização; sem rostos de pessoas reais nem logotipos. Voz: Adam Borges (eleven_v4, 1 geração), 57,4 s brutos acelerados 1,04× + pausas de 0,4 s (re-gancho) e 0,3 s (clímax). Vídeo 57,65 s, 155 palavras faladas, −14 LUFS, 42 MB (CRF 21).

**ElevenLabs:** flow `MOqDEYdEtaCooKP0sGE7` (clipes guardados lá; `vid/` fica fora do git). Créditos gastos ≈ 53.750: voz 989 + 16 imagens × 454 (13 + 3 refeitas) = 7.264 + 13 clipes × 3.500 = 45.500 + transcrição 0. Saldo antes: 32.929.345 créditos restantes, excedente US$ 0.

**Imagens refeitas (QC):** `montagem` (a TV ao fundo mostrava um rosto parecido com o de um candidato real), `graham` (rostos de dois jovens visíveis ao fundo) e `investimento` (laptop com logotipo). O clipe `bolsa` mostra números no laptop no fim: usado só nos primeiros 2,2 s, depois a imagem parada.

**Ajuste técnico:** no 1º render, 3 clipes ficaram pretos no início da cena (o vídeo demorava a aparecer no render). Correção: clipes recodificados a 30 fps com GOP 15 e um quadro parado (`-ph`, a imagem original) por baixo de cada `<video>`. 2º render sem nenhum quadro preto.

Âncora de marca: "O Airbnb" são as duas primeiras palavras (0,16 s); AIRBNB grande na tela desde o quadro 0, com "QUASE MORREU EM 2008 / SALVO POR CEREAL". Loop: "o motivo coube numa frase de um investidor" (cartão tarjado) → pago aos 64%: a frase de Paul Graham (segundo Chesky).

| Fato | Fontes |
|---|---|
| Out/2007, São Francisco: Chesky e Gebbia alugam 3 colchões de ar no apartamento a participantes de uma conferência de design; US$ 80/noite | Penguin (trecho de *The Airbnb Story*, Leigh Gallagher); NZ Herald (trecho de *How I Built This*, Guy Raz); Fortune (05/04/2011) |
| Sem dinheiro para o aluguel | Penguin; NZ Herald; Fortune ("strapped for rent") |
| Investidores recusaram | CNBC (18/04/2023); Fortune (19/04/2023); NZ Herald ("Zero invested in us") |
| Cartões de crédito estourados | Inc. (Tess Townsend, citando Gebbia: "Visa after Visa…"); NZ Herald ("a binder full of credit cards") |
| Eleição de 2008: Obama O's e Cap'n McCain's | Inc.; Business Insider |
| US$ 40 a caixa | Inc.; CNBC; Fortune |
| ~US$ 30 mil, segundo Chesky | CNBC; Fortune |
| Frase de Paul Graham ("If you can convince people to pay $40 for $4 boxes of cereal, maybe, just maybe, you can convince strangers to live with each other"), atribuída a ele segundo Chesky | CNBC; Fortune |
| YC: US$ 20 mil por 6% | Fortune; CNBC (citando Crunchbase) |
| IPO em 10/12/2020 na Nasdaq; fechamento a US$ 144,71, valor de mercado ~US$ 86,5 bi | CNBC (10/12/2020); Fortune (cita ~US$ 100 bi totalmente diluído) |

Decisões de integridade: o número de caixas não entrou (500 × 1.000, fontes divergem); o cereal-base (Cheerios/Cap'n Crunch) não entrou (fonte única); "baratas" de Graham não entrou (fonte única); a data de entrada na YC não aparece (2008 × jan/2009); o valor da estreia usa o fechamento da CNBC (86 bi) e não os 100 bi diluídos. A frase de Graham vem da lembrança de Chesky e está atribuída assim na tela e na narração. "Quase morreu" é interpretação apoiada em dívidas e recusas (Inc. fala em "trough of sorrow").
Checagem de reputação: história de empresa; sem bloqueio.

Links:
- https://www.cnbc.com/2023/04/18/airbnb-ceo-says-he-wooed-first-investors-with-boxes-of-cereal.html
- https://fortune.com/2023/04/19/airbnb-ceo-cereal-box-investors-changed-everything-billion-dollar-company/
- https://www.inc.com/tess-townsend/airbnb-gebbia-trough-of-sorrow-npr.html
- https://www.businessinsider.in/how-a-box-of-cereal-and-acting-like-a-cockroach-helped-airbnb-become-a-billion-dollar-business/amp_articleshow/21270791.cms
- https://www.cnbc.com/amp/2020/12/10/airbnb-ipo-abnb-starts-trading-on-the-nasdaq.html
- https://www.penguin.co.uk/articles/2017/02/the-air-bnb-story
- https://nzherald.co.nz/business/how-airbnb-was-built-it-started-as-air-beds-on-the-floor-for-a-conference/MRDCZ3E6VBGNU4CVSTJ5PXJOTE
- https://fortune.com/2011/04/05/airbnb-changing-where-backpackers-and-billionaires-sleep-away/
