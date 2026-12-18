"""Builds the static pages of selani.dev from the app's docs.

Run: python3 tools/build.py docs ~/Projects/eve-apps/apps
(reads privacy.pt.md, terms.pt.md, privacy.en.md, terms.en.md,
privacy.es.md and terms.es.md from each app's docs/legal folder)."""
import markdown, pathlib, re, sys

site = pathlib.Path(sys.argv[1])
apps = pathlib.Path(sys.argv[2])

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
<a class="app" href="/nandatte/">
  <img src="/assets/nandatte-icon.png" alt="">
  <div><strong>Nandatte!</strong><span>Anime em japonês: cada palavra com romaji e significado, no ritmo da fala.</span></div>
</a>

<h2>Quem faz</h2>
<p>Lucas Selani, engenheiro mobile sênior (Android e Flutter). <a href="/cv/">Currículo</a></p>

<h2>Contato</h2>
<p><a href="mailto:contato@selani.dev">contato@selani.dev</a></p>""",
"Selani Dev: desenvolvimento de aplicativos.", "/")

# Resume: the PDFs come from cv/ (cd cv && npm run build), this is only the page that links them
page("cv/index.html", "Lucas Selani — Currículo / Résumé", """<header class="top"><a href="/">← Selani Dev</a></header>
<h1>Lucas Selani</h1>
<p class="muted">Senior Mobile Engineer · Android &amp; Flutter · Fullstack with Rust, Java and Go<br>
Engenheiro Mobile Sênior · Android e Flutter · Fullstack com Rust, Java e Go</p>

<h2>Currículo / Résumé</h2>
<p><a href="/cv/Lucas-Selani-CV-PT-BR.pdf">Português (PDF)</a> · <a href="/cv/Lucas-Selani-CV-EN.pdf">English (PDF)</a></p>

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

page("nandatte/index.html", "Nandatte! Japonês de Anime", """<header class="top"><a href="/">← Selani Dev</a></header>
<div class="hero">
  <img src="/assets/nandatte-icon.png" alt="Ícone do Nandatte!">
  <div><h1>Nandatte!</h1><p class="muted">Entenda o japonês que você ouve no anime.</p></div>
</div>
<p><span class="badge">Em breve no Google Play</span></p>
<img class="banner" src="/assets/nandatte-destaque.png" alt="Nandatte!: anime em japonês, cada palavra com romaji e significado, no ritmo da fala.">

<p>A legenda diz uma coisa, os personagens falam outra, numa ordem diferente. No
Nandatte! você assiste a uma cena curta de um clipe oficial e vê, junto com a fala,
cada palavra em japonês com a leitura e o significado embaixo, na ordem em que é dita.
Aí fica claro por que a legenda “não bate”.</p>

<h2>O que o app tem</h2>
<ul>
  <li><strong>Cenas de verdade:</strong> trechos curtos de clipes oficiais, tocados pelo player do YouTube, fala por fala, com a palavra atual acesa no tempo certo, estilo karaokê.</li>
  <li><strong>Cada palavra explicada:</strong> leitura em kana, romaji, o significado naquela fala e a forma de dicionário; salve as que quiser lembrar.</li>
  <li><strong>Ouça quantas vezes quiser:</strong> de novo desde o começo, modo lento (0,75x), repetir em loop ou só uma fala.</li>
  <li><strong>Aprender:</strong> cartões curtos sobre o que o japonês faz diferente do português (o verbo no fim, as partículas, os honoríficos), sempre com falas reais.</li>
  <li><strong>Cena do dia:</strong> gire a máquina de cápsulas e ganhe uma cena surpresa entre as que você ainda não viu.</li>
  <li><strong>Visual de máquina de venda japonesa:</strong> as cenas são latinhas numa vitrine, com filtros por nível (fáceis e difíceis).</li>
</ul>

<p>Não é um curso: sem gramática formal, sem decoreba, sem prova. É para quem já
assiste anime e quer entender o que ouve.</p>

<p>Grátis e completo, sem limite diário. Sem anúncios, sem conta, sem rastreamento:
o que você salva fica no seu aparelho.</p>

<p class="muted">Os vídeos são clipes oficiais publicados no YouTube pelos detentores
dos direitos e tocados pelo player oficial do YouTube. Os nomes e marcas dos animes
pertencem aos seus donos. App independente, sem vínculo com o YouTube, estúdios ou
distribuidoras.</p>

<h2>Suporte</h2>
<p>Dúvidas, sugestões ou problemas: <a href="mailto:contato@selani.dev">contato@selani.dev</a></p>
<p><a href="/nandatte/privacidade/">Política de privacidade</a> · <a href="/nandatte/termos/">Termos de uso</a></p>
<p class="muted">English: <a href="/nandatte/privacy/">Privacy policy</a> · <a href="/nandatte/terms/">Terms of use</a><br>
Español: <a href="/nandatte/privacidad/">Política de privacidad</a> · <a href="/nandatte/terminos/">Términos de uso</a></p>""",
"Nandatte!: anime em japonês, cada palavra com romaji e significado, no ritmo da fala.", "/")

# Legal pages, from each app's docs/legal markdown: (slug, folder in eve-apps/apps, name in pt, en, es)
def mail(md):
    return md.replace("**contato@selani.dev**", "[contato@selani.dev](mailto:contato@selani.dev)")
def dot(name):  # "do app Nandatte!" needs no period after the "!"
    return name if name.endswith("!") else name + "."
for slug, folder, pt, en, es in [
    ("luaeastros", "lua-e-astros", "Lua e Astros", "Moon and Stars", "Luna y Astros"),
    ("nandatte", "anime-jp", "Nandatte!", "Nandatte!", "Nandatte!"),
]:
    legal = apps / folder / "docs/legal"
    PRIV = f'<p class="muted"><a href="/{slug}/privacidade/">Português</a> · <a href="/{slug}/privacy/">English</a> · <a href="/{slug}/privacidad/">Español</a></p>\n'
    TERMS = f'<p class="muted"><a href="/{slug}/termos/">Português</a> · <a href="/{slug}/terms/">English</a> · <a href="/{slug}/terminos/">Español</a></p>\n'
    for path, name, title, desc, lang, langs in [
        ("privacidade", (legal / "privacy.pt.md").read_text(), f"Política de Privacidade — {pt}", f"Política de privacidade do app {dot(pt)}", "pt-BR", PRIV),
        ("termos", (legal / "terms.pt.md").read_text(), f"Termos de Uso — {pt}", f"Termos de uso do app {dot(pt)}", "pt-BR", TERMS),
        ("privacy", (legal / "privacy.en.md").read_text(), f"Privacy Policy — {en}", f"Privacy policy of the {en} app.", "en", PRIV),
        ("terms", (legal / "terms.en.md").read_text(), f"Terms of Use — {en}", f"Terms of use of the {en} app.", "en", TERMS),
        ("privacidad", (legal / "privacy.es.md").read_text(), f"Política de Privacidad — {es}", f"Política de privacidad de la app {dot(es)}", "es", PRIV),
        ("terminos", (legal / "terms.es.md").read_text(), f"Términos de Uso — {es}", f"Términos de uso de la app {dot(es)}", "es", TERMS),
    ]:
        page(f"{slug}/{path}/index.html", title,
             f'<header class="top"><a href="/{slug}/">← {pt}</a></header>\n' + langs + markdown.markdown(mail(name)),
             desc, "/", lang)
print("ok")
