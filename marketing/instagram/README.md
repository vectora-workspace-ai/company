# Campanha Vectora — Instagram e LinkedIn

Fontes editáveis de dez posts verticais, cada um localizado para português e inglês. Cada SVG tem 1080 × 1350 px (4:5), usa a marca oficial embutida de `public/vectora.svg` e não exibe etiqueta de idioma. Os banners são independentes dos social cards de SEO em `public/social-cards/`.

## Estrutura

- `banners/`: 20 SVGs prontos para revisão e exportação, com nomes `{post}-{pt|en}.svg`.
- `assets/`: cinco ilustrações PNG geradas por IA, com transparência, usadas nos posts 1, 3, 5, 7 e 10.
- `screenshots/`: slots para recortes reais do Vectora usados nos posts 2, 4, 6, 8 e 9.
- `generate_banners.py`: fonte dos SVGs; executar com `python marketing/instagram/generate_banners.py` a partir da raiz.

## Inserir capturas reais

Cada banner de captura já contém uma máscara irregular em SVG e referencia um arquivo com o mesmo nome no diretório `screenshots/`, por exemplo `screenshots/02-agent-task-pt.png`. Adicione ali um recorte real, higienizado e sem dados sensíveis. O SVG aplica `preserveAspectRatio="xMidYMid slice"` e a máscara desenhada no próprio banner. O texto de espaço reservado fica atrás da captura e desaparece quando a imagem é adicionada. Não recrie a interface nem altere a captura para sugerir capacidades que não foram mostradas pelo produto.

Depois de adicionar ou trocar capturas, execute o gerador novamente se editar os dados dos posts; os arquivos SVG não precisam de conversão para continuarem editáveis. Para exportar um banner individual para PNG, use um renderizador ou navegador que carregue referências relativas a PNG. Mantenha as pastas `assets/` e `screenshots/` junto de `banners/`; `rsvg-convert` nesta máquina ignorou essas imagens externas e não deve ser usado para exportar estes banners sem antes incorporar as imagens ao SVG.

## Direção visual e autoria

As cinco ilustrações são assets originais feitos com geração de imagem por IA em 13/12/2026 e selecionados para esta campanha: mesa de trabalho; pastas e rascunhos; conexão de ferramentas; caderno de projeto; colegas compartilhando um projeto. A linguagem usa pintura editorial em guache e lápis de cor, textura de papel, luz natural e objetos familiares. Não há tela de produto simulada nem texto incorporado nas imagens. A composição dos SVGs mantém azul-marinho e azul-celeste da identidade oficial, áreas de leitura claras e ornamentos discretos, conforme `docs/brand/direcao-de-arte.md`. Consulte `assets/ASSET-PROMPTS.md` para origem, temas e síntese dos prompts usados.

Os posts de arte e os posts com captura seguem o calendário e as legendas da campanha de lançamento. O conteúdo visual é separado por idioma para publicação em contas distintas.
