# selani.dev

- `docs/`: o site publicado em https://selani.dev (GitHub Pages, pasta `/docs`
  do `main`). Gerado por
  `python3 tools/build.py docs ~/Projects/eve-apps/apps` (página e textos legais
  de cada app: Lua e Astros em `/luaeastros/`, Nandatte! em `/nandatte/`).
- `brand/`: marca da Selani Dev, guardada aqui mas fora do site: ícone, cabeçalho
  da página de desenvolvedor na Play, banner e marca-d'água do YouTube
  (`python3 brand/draw.py brand`) e os textos de cada lugar (`play.md`, `youtube.md`).
- `cv/`: meu currículo em Markdown (veio do antigo repo `curriculum_vitae`, com o
  histórico), em três versões (mobile, fullstack, AI) em inglês e português.
  `cd cv && npm install && npm run build` gera todas em `cv/dist/` (PDF e DOCX, só
  local, fora do git) e copia os PDFs da versão mobile para `docs/cv/`, servidos em
  https://selani.dev/cv/ (precisa de pandoc para o DOCX). `cv/linkedin.md` tem cada
  campo do LinkedIn alinhado com o CV.
