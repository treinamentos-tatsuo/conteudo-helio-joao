# J483 · Motion "O imposto do marketplace" (perfil Tatsuo Academy)

**Formato:** vídeo em motion 9:16, 1080x1920, 31 s, mesmo motor do J414 (`cena.html` + `render.js`), com narração (voz neural pt-BR-AntonioNeural, não é a voz do Hélio) e trilha original baixa.
**Perfil:** @tatsuo.academy
**Inspiração (só estrutura e mecânica, nunca voz):** reel do @ludificando "Vem aí mais um imposto" (instagram.com/reel/DgxQp9nKesL, 89 s): bonecos de manequim num cenário de marketplace, eyebrow mono, pílula por cena, etiquetas com linha guia, legenda palavra a palavra, CTA "Comenta LÚDICO".
**O que muda em relação à referência:**
- Lá a pergunta final é "quem paga, o site ou você?", olhando pro consumidor. Aqui a peça é pro **dono de PME que vende no marketplace**: a conta chega na margem dele.
- Lá tem 89 s e enquadramento político ("o governo Lula quer cobrar"). Aqui fica em ~33 s (o J414 tem 15 s) e sem partido: o fato é a Câmara aprovar, a lição vale passe ou não passe no Senado.
**Pilar:** Lucratividade (margem por canal).

## Fatos (conferidos na matéria inteira)
- InvestNews, 09/12/2026, Raquel Brandão: a Câmara aprovou na noite de 09/12 a Cide-Digital, 5% sobre receitas de serviços digitais, entre elas as **comissões dos marketplaces** e a publicidade. Vai ao Senado.
- No e-commerce os 5% caem sobre a comissão da plataforma, não sobre a venda do lojista.
- O Mercado Livre diz que vai **repassar parte do custo aos lojistas** se o texto passar como está; estima até **R$ 1,5 bilhão** a mais em tributos em 2027; ainda não calculou o reajuste das tarifas.
- BTG: numa plataforma com R$ 15 de comissão e R$ 2 de publicidade a cada R$ 100 vendidos, o custo novo é de R$ 0,85. Shopee já subiu a tarifa fixa em outubro (R$ 4 pra R$ 4,50 abaixo de R$ 80) e a Amazon subiu o Mais Vantagens de 1,5% pra 2,5%.

## Roteiro (fala = legenda na tela)

| # | Tempo | Pílula | Cena | Fala / legenda |
|---|---|---|---|---|
| 1 | 0,2–4,5 s | NOVO IMPOSTO | Fachada "MARKETPLACE" ao fundo; boneco lojista no balcão com caixas. Uma placa "5%" desce e trava em cima do balcão. Etiqueta: "CIDE-DIGITAL · 5%" | A Câmara aprovou um imposto novo de 5% sobre os marketplaces. |
| 2 | 4,6–9,0 s | ONDE PEGA | O lojista entrega uma caixa ao cliente; da moeda que volta sai uma fatia que vai pra plataforma. A placa "5%" cai sobre a fatia. Etiquetas: "SUA VENDA" e "COMISSÃO DA PLATAFORMA" | Ele cai na comissão que a plataforma cobra de quem vende lá. |
| 3 | 9,1–13,6 s | O REPASSE | O boneco da plataforma empurra a placa "5%" pelo balcão até o lado do lojista. Etiqueta: "MERCADO LIVRE · ATÉ R$ 1,5 BI EM 2027" | E o Mercado Livre já avisou: parte dessa conta vai pro lojista. |
| 4 | 13,7–18,2 s | A MARGEM | Barra do preço do produto em blocos (CUSTO, COMISSÃO, FRETE, SOBRA). A comissão engrossa e empurra a sobra até ficar fininha. | Se a taxa sobe e o preço fica, quem paga é a sua margem. |
| 5 | 18,3–23,0 s | O ERRO | O lojista enche o carrinho (contador de pedidos subindo) enquanto a pilha de moedas ao lado diminui. Etiqueta: "VENDE MAIS · GANHA MENOS" | Tem dono vendendo mais todo mês e ganhando menos em cada venda. |
| 6 | 23,1–28,4 s | A LIÇÃO | Três balcões lado a lado: LOJA, SITE, MARKETPLACE, cada um com a sua barra de sobra de tamanho diferente. Pílula central: "PILAR LUCRATIVIDADE" | Cada canal tem a sua margem. Quem não conhece a sua trabalha pra plataforma. |
| 7 | 28,5–33,0 s | COMENTA | Cartela final: "COMENTA **MARGEM**" com a pergunta em cima, bonecos parados ao fundo. | Você sabe quanto sobra de cada venda no marketplace? |

Marca d'água @TATSUO.ACADEMY no chão, eyebrow "TATSUO · MBV", fundo carmim do layout da Academy, bonecos brancos como no J414. Sem logo de marca real: "MARKETPLACE" genérico na fachada; o Mercado Livre aparece só escrito na etiqueta, como fonte do fato.

## Legenda do post

A Câmara aprovou na quarta (9) um imposto novo de 5% sobre as receitas dos grandes serviços digitais. Nos marketplaces, ele cai sobre a comissão que a plataforma cobra de quem vende lá. O projeto ainda vai ao Senado.

O Mercado Livre já avisou: se passar como está, parte desse custo vai pro lojista. E as tarifas já vinham subindo. Em outubro, a Shopee aumentou a tarifa fixa e a Amazon aumentou a taxa do programa Mais Vantagens.

Pra quem vende no marketplace, a pergunta não é se o imposto é justo. É quanto sobra.

Se a comissão sobe e o preço fica, a diferença sai da margem. E o dono que olha só o faturamento não percebe: vende mais todo mês e ganha menos em cada venda.

No pilar Lucratividade do MBV, cada canal tem a sua conta. Loja física, site e marketplace têm custos diferentes, e por isso margens diferentes. Preço igual pra todos os canais quase sempre quer dizer que um deles está pagando a conta dos outros.

Você sabe a margem de contribuição de cada venda que faz no marketplace?

A próxima turma do MBV, o treinamento de gestão do Hélio Tatsuo pra donos de pequenas e médias empresas, é em janeiro, e lucratividade é o primeiro pilar. Comenta MARGEM que a gente te manda o link.

Seja Bem-Vindo ao Fim do Analfabetismo Empresarial.

Fontes: InvestNews (09/12/2026) e BTG Pactual.

## Arquivos
- `motion/cena.html`: a animação (7 cenas, função `renderAt(t)`), no motor do J414.
- `motion/render.js`: `node render.js previa 1,4,9` e `node render.js video saida.mp4`, rodando da raiz do repositório.
- `motion/audio/n1–n7.mp3`: falas (edge-tts, pt-BR-AntonioNeural, rate +8%). Cada fala entra no início da legenda: 0,24 / 4,54 / 7,94 / 11,89 / 15,54 / 19,04 / 23,74 s. A 7ª fecha com "Comenta margem", junto da cartela (27,45 s).
- `motion/musica.py`: trilha original de 31 s (mesma do J414, ciclo de 16,8 s). Mixagem em `motion/audio/mix.wav`: voz +4 dB, trilha a 0,11.
- `motion/J483_imposto-marketplace-v1.mp4`: v1 com narração e trilha.

## Status
Roteiro aprovado pelo João em 10/12/2026. v1 entregue em 10/12/2026 em `Desktop/POSTS/Video Motion Tatsuo Academy/NP J483_motion-imposto-marketplace/`. Aguardando revisão. Manychat novo pra palavra MARGEM na hora de postar. Postar enquanto a notícia está quente (o projeto ainda está no Senado).
