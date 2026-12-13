# Vectora Company

Aplicação web institucional e de conta da Vectora, publicada em `vectora.company`. O repositório contém a experiência pública do produto e as telas autenticadas de conta, assinatura e billing. A API de identidade, licença e billing é consumida remotamente pelo serviço `services.vectora.company`; este app não acessa os bancos de dados desse serviço diretamente.

Este é um repositório independente do aplicativo Vectora. O código e os serviços comerciais permanecem proprietários.

## O que existe

- Páginas públicas de apresentação, recursos, downloads, FAQ, suporte, roadmap e informações legais.
- Fluxos de login, cadastro e autorização de dispositivo.
- Dashboard de conta, licença, billing e chaves de API.
- Suporte por e-mail e issues no GitHub do projeto.
- Renderização web com TanStack Start, React e Vite; funções de servidor validam entradas com Zod e encaminham chamadas autenticadas à API.

As páginas e integrações podem mudar conforme a versão publicada. O código desta branch é a fonte para o comportamento implementado.

## Arquitetura

```mermaid
flowchart LR
  Browser[Browser] --> Web[Company web app\nTanStack Start + React]
  Web -->|server functions\nZod + HttpOnly session| Services[Services API\nservices.vectora.company]
  Services --> Identity[Identity, license, billing\nand account operations]
```

O cookie de sessão é HttpOnly e o cliente de serviços fica centralizado em `src/lib/services/client.ts`. Chamadas a APIs privadas devem permanecer em funções de servidor; segredos não podem ser expostos em variáveis `VITE_*`.

## Desenvolvimento local

Requisitos: Node.js 24, pnpm 11 e `uv` para utilitários e testes Python auxiliares.

```bash
pnpm install --frozen-lockfile
cp .env.example .env.local
pnpm dev
```

Configure em `.env.local` apenas os valores necessários para o ambiente local. Nunca versione esse arquivo. Para desenvolvimento autenticado, configure `SERVICES_URL` para uma instância disponível da API.

## Verificações

```bash
pnpm run check
pnpm run lint
pnpm run typecheck
pnpm run test
pnpm run build
pre-commit run --all-files
```

## SEO e prévias sociais

As páginas públicas usam metadados localizados em sete idiomas, URLs canônicas,
alternates `hreflang`, dados estruturados JSON-LD, sitemap e `robots.txt`. Cada
rota pública e idioma tem um card social próprio em
`public/social-cards/{pagina}-{idioma}.png`; o mesmo card é usado em Open Graph e
Twitter. Os SVGs são fontes editáveis desses arquivos. Após alterar as mensagens
de SEO ou o conjunto de páginas, gere os cards com `pnpm seo:assets` (requer
`rsvg-convert`). Cada página usa uma ilustração PNG própria em
`public/social-cards/art/`; a marca nos cards e nos dados estruturados vem do
símbolo oficial `public/vectora.svg`. Mantenha as ilustrações sem texto ou
logotipo para que o gerador possa combiná-las com o conteúdo de cada idioma.
Após alterar as mensagens de SEO, as ilustrações ou o conjunto de páginas,
gere os cards e valide as rotas com `pnpm test` e `pnpm build`.

O sitemap em `/sitemap.xml` e os cards correspondem às páginas públicas
registradas em `src/lib/seo.ts`. Páginas autenticadas e endpoints privados não
entram no sitemap e são sinalizados para não indexação.

## Direção de arte

Materiais visuais da marca, banners e ilustrações devem seguir o guia de
[direção de arte da Vectora](docs/brand/direcao-de-arte.md). O guia preserva a
logo oficial, distingue campanhas dos cards de SEO e documenta o uso de capturas
reais do produto. As peças localizadas da campanha de Instagram e LinkedIn estão
em [marketing/instagram](marketing/instagram/README.md), com fontes SVG 4:5,
exports PNG/WebP, assets PNG originais e slots para capturas reais.

O workflow `Company` valida cada PR e, após merge em `master` ou `main`, publica na Vercel pelo alvo de produção SCons. O deploy exige `VERCEL_TOKEN` no Environment `Production`.

## Deploy e versões

Não há milestones ou automação Release Please. Cada PR passa pelas validações;
merges nas branches `master` ou `main` publicam automaticamente a versão
validada na Vercel. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e
[`.github/DEPLOYMENT.md`](.github/DEPLOYMENT.md).

## Segurança e licença

Reporte vulnerabilidades em privado seguindo [SECURITY.md](SECURITY.md). Este código é proprietário e não concede licença de uso, cópia, modificação ou redistribuição; consulte [LICENSE](LICENSE).
