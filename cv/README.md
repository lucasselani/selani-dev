# CV - Lucas Selani

Resume/CV of Lucas Selani, Senior Mobile Engineer (Android & Flutter) working across the stack.
This repository treats my career history as code: versioned, structured, and compiled.

## 📄 Download

| Version | English | Português (BR) |
|---|---|---|
| **Mobile** (primary: Android/Flutter roles) | [PDF](https://selani.dev/cv/Lucas-Selani-CV-Mobile-EN.pdf) · [DOCX](https://selani.dev/cv/Lucas-Selani-CV-Mobile-EN.docx) | [PDF](https://selani.dev/cv/Lucas-Selani-CV-Mobile-PT-BR.pdf) · [DOCX](https://selani.dev/cv/Lucas-Selani-CV-Mobile-PT-BR.docx) |
| **Fullstack** (fullstack/backend roles) | [PDF](https://selani.dev/cv/Lucas-Selani-CV-Fullstack-EN.pdf) · [DOCX](https://selani.dev/cv/Lucas-Selani-CV-Fullstack-EN.docx) | [PDF](https://selani.dev/cv/Lucas-Selani-CV-Fullstack-PT-BR.pdf) · [DOCX](https://selani.dev/cv/Lucas-Selani-CV-Fullstack-PT-BR.docx) |
| **AI** (LLM agents / AI automation roles) | [PDF](https://selani.dev/cv/Lucas-Selani-CV-AI-EN.pdf) · [DOCX](https://selani.dev/cv/Lucas-Selani-CV-AI-EN.docx) | [PDF](https://selani.dev/cv/Lucas-Selani-CV-AI-PT-BR.pdf) · [DOCX](https://selani.dev/cv/Lucas-Selani-CV-AI-PT-BR.docx) |

Which file to send:

- **Gupy** and Brazilian ATSs: the **PT-BR `.docx`** (Gupy recommends .doc/.docx and shows recruiters only the extracted fields). Check the extracted fields by hand after uploading.
- **Workday, Greenhouse, Lever, Ashby**, email and international roles: the **EN `.pdf`**.
- Always send the version in the same language as the job post.

## 🗂 Structure

```
resume/
  en/{mobile,fullstack,ai}.md   # source for each version (edit these)
  pt-BR/{mobile,fullstack,ai}.md
  resume.css            # PDF styling (one column, Arial, 10pt, no header/footer)
  reference.docx        # DOCX styling used by pandoc
scripts/build.mjs       # Markdown -> HTML -> PDF (Chromium) and DOCX (pandoc), written to ../docs/cv/
linkedin.md             # every LinkedIn field, ready to copy, aligned with the CV
```

## 🚀 How to Build

Requirements: Node.js 20+ and [pandoc](https://pandoc.org/installing.html) (`brew install pandoc`).

```sh
npm install
npx playwright install chromium   # or set CHROMIUM_PATH to an existing Chrome/Chromium
npm run build
```

---

_Last Update: December 2026_
