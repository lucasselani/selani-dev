"""Builds the static pages of selani.dev from the app's docs.

Run: python3 tools/build.py docs <app>/docs/legal
(reads privacy.pt.md, terms.pt.md, privacy.en.md, terms.en.md,
privacy.es.md and terms.es.md from that folder)."""
import markdown, pathlib, re, sys

site = pathlib.Path(sys.argv[1])
legal = pathlib.Path(sys.argv[2])

FOOTER = """<footer>
  Selani Dev · LUCAS SELANI DE MELO LTDA · CNPJ 69.469.248/0001-00 · Curitiba, PR<br>
  <a href="mailto:contato@selani.dev">contato@selani.dev</a>
</footer>"""

def page(path, title, body, desc, root, lang="pt-BR"):
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{root}assets/favicon.png">
<link rel="stylesheet" href="{root}assets/site.css">
</head>
<body>
{body}
{FOOTER}
</body>
</html>
"""
    out = site / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

# Company home
page("index.html", "Selani Dev — aplicativos", """<header class="top"><strong>Selani Dev</strong></header>
<h1>Selani Dev</h1>
<p class="muted">Desenvolvimento de aplicativos para Android e iOS, em Curitiba.</p>

<h2>Aplicativos</h2>
<a class="app" href="/luaeastros/">
  <img src="/assets/luaeastros-icon.png" alt="">
  <div><strong>Lua e Astros</strong><span>Fases da Lua para o hemisfério sul, horas planetárias, eclipses e planetas no céu.</span></div>
</a>

<h2>Quem faz</h2>
<p>Lucas Selani, engenheiro mobile sênior (Android e Flutter). <a href="/cv/">Currículo</a></p>

<h2>Contato</h2>
<p><a href="mailto:contato@selani.dev">contato@selani.dev</a></p>""",
"Selani Dev: desenvolvimento de aplicativos.", "/")

# Resume: the files come from cv/ (cd cv && npm run build), this is only the page that lists them
def cv_row(label, persona):
    links = " · ".join(
        f'<a href="/cv/Lucas-Selani-CV-{persona}-{lang}.{ext}">{ext.upper()}</a>'
        for lang in ("EN", "PT-BR") for ext in ("pdf", "docx")
    ).split(" · ")
    return f"<tr><th>{label}</th><td>{links[0]} · {links[1]}</td><td>{links[2]} · {links[3]}</td></tr>"
page("cv/index.html", "Lucas Selani — Currículo / Résumé", f"""<header class="top"><a href="/">← Selani Dev</a></header>
<h1>Lucas Selani</h1>
<p class="muted">Senior Mobile Engineer · Android &amp; Flutter · Fullstack with Rust, Java and Go<br>
Engenheiro Mobile Sênior · Android e Flutter · Fullstack com Rust, Java e Go</p>

<h2>Currículo / Résumé</h2>
<table class="cv">
<tr><th></th><td>English</td><td>Português</td></tr>
{cv_row("Mobile", "Mobile")}
{cv_row("Fullstack", "Fullstack")}
{cv_row("AI", "AI")}
</table>

<p><a href="https://linkedin.com/in/lucasselani">LinkedIn</a> · <a href="https://github.com/lucasselani">GitHub</a> · <a href="mailto:selani.lucas@gmail.com">selani.lucas@gmail.com</a></p>""",
"Currículo de Lucas Selani, engenheiro mobile sênior (Android e Flutter). Résumé of Lucas Selani, Senior Mobile Engineer.", "/")

# App page
page("luaeastros/index.html", "Lua e Astros: Fases e Horas", """<header class="top"><a href="/">← Selani Dev</a></header>
<div class="hero">
  <img src="/assets/luaeastros-icon.png" alt="Ícone do Lua e Astros">
  <div><h1>Lua e Astros</h1><p class="muted">A Lua como ela aparece de verdade no seu céu.</p></div>
</div>
<p><span class="badge">Em breve no Google Play</span></p>
<img class="banner" src="/assets/luaeastros-destaque.png" alt="Lua e Astros: a Lua como você vê. Planetas, eclipses e horas.">

<p>A maioria dos apps desenha a Lua do jeito que se vê no hemisfério norte. No Brasil,
a Lua crescente fica iluminada do lado esquerdo, e o Lua e Astros a desenha assim,
com a inclinação com que ela aparece no céu naquele momento.</p>

<h2>O que o app mostra</h2>
<ul>
  <li><strong>Lua agora:</strong> fase, iluminação, nascer e ocaso, próxima fase, superlua e microlua.</li>
  <li><strong>Onde olhar:</strong> direção e altura da Lua no céu.</li>
  <li><strong>Planetas:</strong> quais dá para ver hoje à noite, quando e para que lado.</li>
  <li><strong>Eclipses:</strong> os próximos três anos, com horários e visibilidade da sua cidade.</li>
  <li><strong>Luz do dia:</strong> nascer e pôr do sol, hora dourada e hora azul.</li>
  <li><strong>Horas planetárias:</strong> pela ordem caldaica, a partir do nascer do sol do seu lugar; outras datas e busca no Plus.</li>
  <li><strong>Calendário:</strong> fases, estações e eclipses de cada mês.</li>
  <li><strong>Avisos e widgets</strong> na tela inicial (Plus).</li>
</ul>

<p>O app é gratuito. O <strong>Plus</strong> é uma compra única no Google Play,
sem assinatura, que libera os avisos, os widgets, as horas de qualquer data e a
busca de horas.</p>

<p>Só informação astronômica, calculada no próprio aparelho com algoritmos clássicos
de astronomia (Meeus). Funciona sem internet. Sem anúncios, sem conta, sem rastreamento.</p>

<h2>Suporte</h2>
<p>Dúvidas, sugestões ou problemas: <a href="mailto:contato@selani.dev">contato@selani.dev</a></p>
<p><a href="/luaeastros/privacidade/">Política de privacidade</a> · <a href="/luaeastros/termos/">Termos de uso</a></p>
<p class="muted">English: <a href="/luaeastros/privacy/">Privacy policy</a> · <a href="/luaeastros/terms/">Terms of use</a><br>
Español: <a href="/luaeastros/privacidad/">Política de privacidad</a> · <a href="/luaeastros/terminos/">Términos de uso</a></p>""",
"Lua e Astros: fases da Lua para o hemisfério sul, horas planetárias, eclipses e planetas no céu.", "/")

# Legal pages, from the app's markdown: (path, file, title, description, lang, other languages)
def mail(md):
    return md.replace("**contato@selani.dev**", "[contato@selani.dev](mailto:contato@selani.dev)")
PRIV = '<p class="muted"><a href="/luaeastros/privacidade/">Português</a> · <a href="/luaeastros/privacy/">English</a> · <a href="/luaeastros/privacidad/">Español</a></p>\n'
TERMS = '<p class="muted"><a href="/luaeastros/termos/">Português</a> · <a href="/luaeastros/terms/">English</a> · <a href="/luaeastros/terminos/">Español</a></p>\n'
for path, name, title, desc, lang, langs in [
    ("privacidade", (legal / "privacy.pt.md").read_text(), "Política de Privacidade — Lua e Astros", "Política de privacidade do app Lua e Astros.", "pt-BR", PRIV),
    ("termos", (legal / "terms.pt.md").read_text(), "Termos de Uso — Lua e Astros", "Termos de uso do app Lua e Astros.", "pt-BR", TERMS),
    ("privacy", (legal / "privacy.en.md").read_text(), "Privacy Policy — Moon and Stars", "Privacy policy of the Moon and Stars app.", "en", PRIV),
    ("terms", (legal / "terms.en.md").read_text(), "Terms of Use — Moon and Stars", "Terms of use of the Moon and Stars app.", "en", TERMS),
    ("privacidad", (legal / "privacy.es.md").read_text(), "Política de Privacidad — Luna y Astros", "Política de privacidad de la app Luna y Astros.", "es", PRIV),
    ("terminos", (legal / "terms.es.md").read_text(), "Términos de Uso — Luna y Astros", "Términos de uso de la app Luna y Astros.", "es", TERMS),
]:
    page(f"luaeastros/{path}/index.html", title,
         '<header class="top"><a href="/luaeastros/">← Lua e Astros</a></header>\n' + langs + markdown.markdown(mail(name)),
         desc, "/", lang)
print("ok")
