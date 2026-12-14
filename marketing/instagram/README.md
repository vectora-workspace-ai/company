# Campanha Vectora — Instagram e LinkedIn

Fontes editáveis de dez posts verticais, cada um localizado para português e inglês. Cada SVG tem 1080 × 1350 px (4:5), usa a marca oficial embutida de `public/vectora.svg` e não exibe etiqueta de idioma. Os banners são independentes dos social cards de SEO em `public/social-cards/`.

## Estrutura

- `campanha-instagram-linkedin.md`: plano, cenas e legendas dos dez posts em português e inglês.
- `drafts/vectora-checkout/`: arquivos recebidos do antigo diretório `vectora/marketing`; ficam arquivados e não alimentam os banners ativos, pois os PNGs não seguem a direção de arte vigente.

- `banners/`: 20 SVGs editáveis e suas prévias PNG e WebP, com nomes `{post}-{pt|en}.{svg,png,webp}`.
- `assets/`: cinco ilustrações PNG geradas por IA, com transparência, usadas nos posts 1, 3, 5, 7 e 10.
- `screenshots/`: slots para recortes reais do Vectora usados nos posts 2, 4, 6, 8 e 9.
- `generate_banners.py`: gera SVG, PNG e WebP; executar com `python marketing/instagram/generate_banners.py` a partir da raiz. Requer `rsvg-convert` e `ffmpeg` com `libwebp`.

## Inserir capturas reais

Cada banner de captura já contém uma máscara irregular em SVG e referencia um arquivo com o mesmo nome no diretório `screenshots/`, por exemplo `screenshots/02-agent-task-pt.png`. Adicione ali um recorte real, higienizado e sem dados sensíveis. O SVG aplica `preserveAspectRatio="xMidYMid slice"` e a máscara desenhada no próprio banner. O texto de espaço reservado fica atrás da captura e desaparece quando a imagem é adicionada. Não recrie a interface nem altere a captura para sugerir capacidades que não foram mostradas pelo produto.

Depois de adicionar ou trocar capturas, execute `python marketing/instagram/generate_banners.py` novamente. O gerador mantém as fontes SVG com referências relativas e incorpora temporariamente os PNGs ligados durante a conversão; `rsvg-convert` produz PNGs de 1080 × 1350 e `ffmpeg` converte cada resultado para WebP. Assim, os SVGs continuam editáveis, e os arquivos raster ficam prontos para visualização e publicação. Mantenha as pastas `assets/` e `screenshots/` junto de `banners/`.

## Direção visual e autoria

As cinco ilustrações são assets originais feitos com geração de imagem por IA em 13/12/2026 e selecionados para esta campanha: mesa de trabalho; pastas e rascunhos; conexão de ferramentas; caderno de projeto; colegas compartilhando um projeto. A linguagem usa pintura editorial em guache e lápis de cor, textura de papel, luz natural e objetos familiares. Não há tela de produto simulada nem texto incorporado nas imagens. A composição dos SVGs mantém azul-marinho e azul-celeste da identidade oficial, áreas de leitura claras e ornamentos discretos, conforme `docs/brand/direcao-de-arte.md`. Consulte `assets/ASSET-PROMPTS.md` para origem, temas e síntese dos prompts usados.

Os posts de arte e os posts com captura seguem o calendário e as legendas da campanha de lançamento. O conteúdo visual é separado por idioma para publicação em contas distintas.
