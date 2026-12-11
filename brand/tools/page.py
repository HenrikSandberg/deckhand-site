import json, sys, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tokens import *  # noqa

OUT = HERE.parent
wm = json.load(open(HERE / "wordmark.json"))
P, N = MARK["pages"], MARK["needle"]

def inline(path, cls="", label=None):
    s = (OUT / path).read_text().strip()
    s = re.sub(r'\s(role|aria-label)="[^"]*"', "", s)
    attrs = f' class="{cls}"' if cls else ""
    attrs += f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return s.replace("<svg ", f"<svg{attrs} ", 1)

def swatch(name, hexv, fg=None):
    return f'<div class="sw"><div class="chip" style="background:{hexv}"></div><div class="swl"><b>{name}</b><code>{hexv}</code></div></div>'

ramps = ""
for g, steps in PALETTE.items():
    cells = "".join(f'<div class="rs" style="background:{v}" title="{g}-{s} {v}"><span style="color:{"#0C102B" if int(s) < 450 else "#EEF0F7"}">{s}</span></div>' for s, v in steps.items())
    ramps += f'<div class="ramp"><div class="rn">{g}</div><div class="rc">{cells}</div></div>'

role_rows = "".join(
    f'<tr><td><code>{r}</code></td><td><span class="dot" style="background:{resolve(l)}"></span>{l} <code>{resolve(l)}</code></td>'
    f'<td><span class="dot" style="background:{resolve(d)}"></span>{d} <code>{resolve(d)}</code></td></tr>'
    for r, (l, d) in ROLES.items())

mana = "".join(swatch(k, v) for k, v in MANA.items())
rarity = "".join(swatch(k, v) for k, v in RARITY.items())

type_rows = "".join(
    f'<tr><td><span style="font-size:{v[0]}px;line-height:{v[1]}px;font-weight:{v[2]};letter-spacing:{v[3]}px">{k.capitalize()}</span></td>'
    f'<td><code>{v[0]}/{v[1]} · {v[2]}</code></td><td><code>.{v[4]}</code></td><td><code>{v[5]}</code></td></tr>'
    for k, v in TYPE.items())

space = "".join(f'<div class="sp"><div class="spb" style="width:{v}px"></div><code>{k} {v}</code></div>' for k, v in SPACE.items())
radius = "".join(f'<div class="rd"><div class="rdb" style="border-radius:{min(v, 40)}px"></div><code>{k} {v if k != "full" else "∞"}</code></div>' for k, v in RADIUS.items())

GL = {"mark": "Merket", "decks": "Kortstokker", "library": "Samling", "discovery": "Oppdag", "scanner": "Skanner",
      "pack": "Pakkeåpning", "sets": "Sett", "wishlist": "Ønskeliste", "trade": "Bytte", "life": "Livsteller", "nearby": "I nærheten"}
glyphs = "".join(f'<a class="gl" href="icons/svg/deckhand-{k}.svg" download>{inline(f"icons/svg/deckhand-{k}.svg")}<span>{v}</span></a>' for k, v in GL.items())
syms = sorted(p.stem for p in (OUT / "game-symbols").glob("*.svg"))
symbols = "".join(f'<a class="gs" href="game-symbols/{s}.svg" title="{s}" download>{inline(f"game-symbols/{s}.svg")}</a>' for s in syms)
finishes = "".join(f'<figure class="fin">{inline(f"app-icon/deckhand-icon-{k}.svg", "ic", f"Deckhand-ikon, {k}")}<figcaption>{k}</figcaption></figure>' for k in FINISHES)

def files(folder):
    fs = sorted(p for p in (OUT / folder).rglob("*") if p.is_file())
    return "".join(f'<li><a href="{p.relative_to(OUT)}" download>{p.relative_to(OUT)}</a></li>' for p in fs)

asset_groups = [("Logo og ordmerke", "logo"), ("App-ikon (master, favicon, Android adaptive)", "app-icon"),
                ("Funksjonsikoner (SVG, PNG, Android VectorDrawable)", "icons"), ("Spillsymboler", "game-symbols"),
                ("Grafikk (spark, atmosfære, delingsbilde)", "graphics"), ("Tokens (JSON, CSS, Swift, Kotlin)", "tokens")]
assets = "".join(f'<details><summary>{t}</summary><ul class="files">{files(f)}</ul></details>' for t, f in asset_groups)

html = f"""<!doctype html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Deckhand designprofil</title>
<meta name="claude:search" content="Designprofil og merkevaremanual for Deckhand-appene og nettsiden. Viser farger, typografi, avstand, ikoner, logo, plattformregler og tone, med nedlastbare assets. Mørk midnattsblå side med turkise aksenter, som en brand guideline eller stilguide.">
<link rel="icon" href="app-icon/favicon.svg" type="image/svg+xml">
<style>
:root{{--bg:#0B0D1A;--s1:#141729;--s2:#1C2036;--bd:#2A2F4A;--t1:#EEF0F7;--t2:#B3B8CF;--t3:#8C92B0;--ac:#52D9D6;--ac2:#A6F7ED;--em:#F0A04B;
--f:-apple-system,BlinkMacSystemFont,"SF Pro Text",Roboto,Inter,"Segoe UI",system-ui,sans-serif}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--t1);font:400 16px/1.55 var(--f);-webkit-font-smoothing:antialiased}}
body::before{{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(90% 55% at 50% -5%,#2C3263 0%,#131738 40%,transparent 75%)}}
a{{color:var(--ac)}} a:hover{{color:var(--ac2)}}
:focus-visible{{outline:2px solid var(--ac);outline-offset:2px;border-radius:4px}}
code{{font:500 12.5px/1.4 ui-monospace,"SF Mono",Menlo,monospace;color:var(--t2)}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 24px}}
nav.top{{position:sticky;top:0;z-index:5;backdrop-filter:blur(18px) saturate(1.4);-webkit-backdrop-filter:blur(18px) saturate(1.4);background:rgba(11,13,26,.62);border-bottom:1px solid rgba(238,240,247,.06)}}
nav.top .wrap{{display:flex;align-items:center;gap:20px;height:56px;overflow-x:auto}}
nav.top svg{{height:26px;width:auto;flex-shrink:0}}
nav.top a{{color:var(--t2);text-decoration:none;font-size:14px;white-space:nowrap}} nav.top a:hover{{color:var(--t1)}}
header.hero{{padding:120px 0 96px}}
header.hero svg.lock{{height:72px;width:auto;display:block}}
header.hero h1{{font-size:clamp(34px,5vw,56px);line-height:1.08;letter-spacing:-.02em;font-weight:700;margin:56px 0 16px;max-width:760px}}
header.hero p{{font-size:19px;color:var(--t2);max-width:620px;margin:0}}
section{{padding:72px 0;border-top:1px solid rgba(238,240,247,.06)}}
h2{{font-size:28px;line-height:34px;letter-spacing:-.01em;font-weight:600;margin:0 0 8px}}
h2 small{{display:block;font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ac);margin-bottom:10px}}
h3{{font-size:17px;font-weight:600;margin:40px 0 14px}}
p.lead{{color:var(--t2);max-width:680px;margin:0 0 32px}}
.grid{{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}}
.card{{background:var(--s1);border:1px solid rgba(238,240,247,.06);border-radius:16px;padding:22px}}
.card h4{{margin:12px 0 6px;font-size:17px;font-weight:600}} .card p{{margin:0;color:var(--t2);font-size:15px}}
.card .k{{width:28px;height:28px;color:var(--ac)}}
.ramp{{display:grid;grid-template-columns:90px 1fr;align-items:center;gap:12px;margin-bottom:10px}}
.rn{{font-weight:600;font-size:14px;text-transform:capitalize}}
.rc{{display:flex;border-radius:12px;overflow:hidden}}
.rs{{flex:1;height:52px;display:flex;align-items:flex-end;padding:6px}} .rs span{{font-size:11px;font-weight:600;opacity:.85}}
table{{width:100%;border-collapse:collapse;font-size:14px}} th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid rgba(238,240,247,.07);vertical-align:middle}}
th{{color:var(--t3);font-weight:600;font-size:12px;letter-spacing:.06em;text-transform:uppercase}}
.tbl{{overflow-x:auto;background:var(--s1);border-radius:16px;border:1px solid rgba(238,240,247,.06)}}
.dot{{display:inline-block;width:14px;height:14px;border-radius:7px;vertical-align:-2px;margin-right:8px;border:1px solid rgba(238,240,247,.18)}}
.sws{{display:flex;flex-wrap:wrap;gap:12px}}
.sw{{display:flex;align-items:center;gap:10px;background:var(--s1);border-radius:12px;padding:8px 14px 8px 8px}}
.chip{{width:36px;height:36px;border-radius:9px}} .swl{{display:flex;flex-direction:column;font-size:14px;line-height:1.2}}
.sp,.rd{{display:flex;align-items:center;gap:14px;margin:8px 0}} .spb{{height:14px;background:var(--ac);border-radius:3px}}
.rds{{display:flex;flex-wrap:wrap;gap:18px}} .rd{{flex-direction:column;gap:8px}} .rdb{{width:72px;height:72px;border:2px solid var(--ac);background:rgba(82,217,214,.08)}}
.glyphs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:12px}}
.gl{{display:flex;flex-direction:column;align-items:center;gap:12px;padding:22px 8px 16px;background:var(--s1);border-radius:16px;color:var(--t1);text-decoration:none;font-size:13px;border:1px solid transparent}}
.gl:hover{{border-color:var(--bd);color:var(--t1)}} .gl svg{{width:40px;height:40px;color:var(--ac)}}
.syms{{display:flex;flex-wrap:wrap;gap:10px}} .gs{{display:flex;width:52px;height:52px;align-items:center;justify-content:center;background:var(--s1);border-radius:12px;color:var(--t2)}} .gs svg{{width:26px;height:26px}} .gs:hover{{color:var(--t1)}}
.fins{{display:flex;gap:20px;flex-wrap:wrap}} .fin{{margin:0;text-align:center;font-size:13px;color:var(--t2);text-transform:capitalize}}
.fin svg.ic{{width:120px;height:120px;border-radius:27px;display:block;margin-bottom:10px;box-shadow:0 12px 30px rgba(0,0,0,.35),inset 0 0 0 1px rgba(255,255,255,.08)}}
.marks{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.mk{{border-radius:16px;height:180px;display:flex;align-items:center;justify-content:center}} .mk svg{{height:56px;width:auto}}
.cols3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:16px}}
.cols3 ul{{margin:10px 0 0;padding-left:18px;color:var(--t2);font-size:15px}} .cols3 li{{margin:6px 0}} .cols3 li b{{color:var(--t1);font-weight:600}}
.pill{{display:inline-block;font-size:12px;font-weight:600;padding:3px 10px;border-radius:999px;background:rgba(82,217,214,.14);color:var(--ac2)}}
.dd{{display:grid;grid-template-columns:1fr 1fr;gap:16px}} @media(max-width:640px){{.dd{{grid-template-columns:1fr}}}}
.dd .card b{{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:8px}}
.do b{{color:var(--ac)}} .dont b{{color:var(--em)}}
.dd ul{{margin:0;padding-left:18px;color:var(--t2);font-size:15px}} .dd li{{margin:6px 0}}
details{{background:var(--s1);border-radius:14px;margin-bottom:10px;padding:14px 18px}} summary{{cursor:pointer;font-weight:600}}
ul.files{{columns:2 260px;font-size:13px;margin:12px 0 0;padding-left:18px}} ul.files a{{color:var(--t2)}} ul.files a:hover{{color:var(--ac)}}
.btn{{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 20px;border-radius:22px;background:var(--ac);color:#0C102B;font-weight:600;text-decoration:none}}
.btn:hover{{background:var(--ac2);color:#0C102B}}
footer{{padding:56px 0 80px;color:var(--t3);font-size:14px}}
.spark{{color:#0C102B;width:14px;height:14px;display:inline-block;vertical-align:-1px}}
</style>
</head>
<body>
<nav class="top" aria-label="Seksjoner"><div class="wrap">
{inline("logo/deckhand-lockup-on-dark.svg", "", "Deckhand")}
<a href="#prinsipper">Prinsipper</a><a href="#farger">Farger</a><a href="#typografi">Typografi</a><a href="#form">Form og bevegelse</a><a href="#ikoner">Ikoner</a><a href="#merket">Merket</a><a href="#plattformer">Plattformer</a><a href="#stemme">Stemme</a><a href="#assets">Assets</a>
</div></nav>

<main class="wrap">
<header class="hero">
{inline("logo/deckhand-lockup-on-dark.svg", "lock", "Deckhand")}
<h1>Én identitet. Tre flater. Kortet er helten.</h1>
<p>Designprofilen for Deckhand på iPhone, iPad, Mac, Android og nettsiden. Midnatt og eter, ett gnistmotiv, og et grensesnitt som trer tilbake så kortkunsten får fargen.</p>
</header>

<section id="prinsipper">
<h2><small>01</small>Prinsipper</h2>
<p class="lead">Fire regler som avgjør de fleste designvalg. Når noe er uklart, gå tilbake hit.</p>
<div class="grid">
<div class="card">{inline("icons/svg/deckhand-decks.svg", "k")}<h4>Kortet er helten</h4><p>Kortkunst og fargeidentitet gir stemningen. Grensesnittet er stille: nøytrale flater, få farger, ingen dekor som konkurrerer med kortene.</p></div>
<div class="card">{inline("logo/deckhand-mark-mono.svg", "k")}<h4>Midnatt og eter</h4><p>To merkefarger: midnattsindigo som felt, etergrønn som lys og handling. Én varm signalfarge (glød) for det som krever oppmerksomhet.</p></div>
<div class="card">{inline("graphics/deckhand-spark.svg", "k")}<h4>Gnisten</h4><p>Den firtaggede gnisten er signaturen. Den sitter i hvert funksjonsikon og kan brukes som markør, aldri som mønster.</p></div>
<div class="card">{inline("icons/svg/deckhand-nearby.svg", "k")}<h4>Native først</h4><p>Plattformen eier rammen: navigasjon, kontroller, fonter og bevegelse. Deckhand eier innholdet, fargene og ikonene. Likt språk, ulik dialekt.</p></div>
</div>
</section>

<section id="farger">
<h2><small>02</small>Farger</h2>
<p class="lead">Rampene er felles råvare. Bruk alltid de semantiske rollene i kode, aldri hex direkte. Kontrast er sjekket mot WCAG AA for tekst på bakgrunn og flate.</p>
{ramps}
<h3>Semantiske roller</h3>
<div class="tbl"><table><thead><tr><th>Rolle</th><th>Lys</th><th>Mørk</th></tr></thead><tbody>{role_rows}</tbody></table></div>
<p class="lead" style="margin-top:14px;font-size:14px">I lys modus når <code>accent</code> 4,7:1 på hvit flate, men 4,4:1 på bakgrunnen. Bruk <code>aether.800</code> for lenketekst i brødtekst direkte på lys bakgrunn.</p>
<h3>Mana</h3><div class="sws">{mana}</div>
<h3>Sjeldenhet (følger app-ikonets finisher)</h3><div class="sws">{rarity}</div>
<p class="lead" style="margin-top:14px;font-size:14px">Mana- og sjeldenhetsfarger beskriver kortinnhold og brukes bare der. Suksess, advarsel og feil bruker plattformens egne systemfarger.</p>
</section>

<section id="typografi">
<h2><small>03</small>Typografi</h2>
<p class="lead">Systemfonten på hver plattform: SF Pro på Apple, Roboto (Roboto Flex der den finnes) på Android, systemstakken på nettet. Felles skala, felles navn, og alltid Dynamic Type / skalerbar tekst. Tall i statistikk og liv bruker tabulære sifre. Ordmerket er tegnet i Inter Display SemiBold og brukes bare som ferdig fil.</p>
<div class="tbl"><table><thead><tr><th>Rolle</th><th>pt / linje · vekt</th><th>SwiftUI</th><th>Material 3</th></tr></thead><tbody>{type_rows}</tbody></table></div>
</section>

<section id="form">
<h2><small>04</small>Form og bevegelse</h2>
<p class="lead">4-punkts rutenett. Runde, myke former som speiler kortets egne hjørner. På Apple er hjørnene kontinuerlige og konsentriske med Liquid Glass; på Android følger de Material-formskalaen.</p>
<div class="grid">
<div class="card"><h4 style="margin-top:0">Avstand</h4>{space}</div>
<div class="card"><h4 style="margin-top:0">Radius</h4><div class="rds">{radius}</div><p style="margin-top:14px">Kort: sideforhold 63:88, hjørne = bredde × 0,045. Fliser og miniatyrer: 16.</p></div>
<div class="card"><h4 style="margin-top:0">Bevegelse</h4><p><b style="color:var(--t1)">Rask 150 ms</b>: trykk, valg, toggles.<br><b style="color:var(--t1)">Basis 250 ms</b>: ark, utvidelser, filtre.<br><b style="color:var(--t1)">Rolig 400 ms</b>: pakkeåpning, overganger mellom visninger.</p><p style="margin-top:12px">Fjærer framfor kurver: <code>.snappy</code>/<code>.smooth</code> i SwiftUI, <code>MotionScheme.expressive()</code> i Compose. Redusert bevegelse fjerner glid og parallakse, aldri informasjon.</p></div>
</div>
</section>

<section id="ikoner">
<h2><small>05</small>Ikoner</h2>
<p class="lead">Deckhand-familien brukes for produktbegreper. Vanlige handlinger (del, slett, innstillinger) bruker SF Symbols på Apple og Material Symbols Rounded på Android og nettet. Grammatikk: 100-enheters rutenett, 5,5 strek, runde ender og hjørner, sekundærstreker på 62 % opasitet, og én massiv gnist per ikon.</p>
<div class="glyphs">{glyphs}</div>
<h3>Spillsymboler</h3>
<p class="lead" style="font-size:14px;margin-bottom:16px">Mana- og spillsymbolene er fra Mana-fonten (Andrew Gioia, SIL OFL). Symbolene i seg selv tilhører Wizards of the Coast og brukes under deres Fan Content Policy, akkurat som i dag.</p>
<div class="syms">{symbols}</div>
</section>

<section id="merket">
<h2><small>06</small>Merket</h2>
<p class="lead">En åpen perm med kompassnål som rygg: samlingen og veien gjennom den. Merket står alltid på midnatt eller nøytral flate, med minst en nålbredde (12 % av høyden) luft rundt. Ingen skygger, konturer eller nye farger. App-ikonet finnes i fire finisher, som også er sjeldenhetsfargene.</p>
<div class="fins">{finishes}</div>
<h3>Lockup</h3>
<div class="marks">
<div class="mk" style="background:#0C102B">{inline("logo/deckhand-lockup-on-dark.svg", "", "Deckhand på mørk")}</div>
<div class="mk" style="background:#F6F7FB">{inline("logo/deckhand-lockup-on-light.svg", "", "Deckhand på lys")}</div>
<div class="mk" style="background:#1C2036;color:#EEF0F7">{inline("logo/deckhand-lockup-mono.svg", "", "Deckhand monokrom")}</div>
</div>
</section>

<section id="plattformer">
<h2><small>07</small>Plattformuttrykk</h2>
<p class="lead">Samme struktur, samme navn på funksjoner, samme ikoner og farger. Hver plattform får bruke sine egne styrker i rammen rundt.</p>
<div class="cols3">
<div class="card"><span class="pill">Apple · iOS, iPadOS, macOS 27</span>
<ul>
<li><b>Liquid Glass er navigasjonslaget</b>: fanelinje, verktøylinjer, flytende knapper og ark. Innhold (kort, lister) er aldri glass.</li>
<li><b>Handlinger</b>: <code>.glassProminent</code> tonet med <code>accent</code> for primær, <code>.glass</code> for resten. Grupper i <code>GlassEffectContainer</code> så de smelter sammen.</li>
<li><b>Fargeidentitet under glasset</b>: commanderens mana-gradient bak glasslagene (ManaStyle), ikke på dem.</li>
<li><b>OS-funksjoner</b>: Icon Composer-ikon med lag, widgets, Live Activity for livstelleren, App Intents og Spotlight, SF Symbols for systemhandlinger.</li>
<li><b>Tilgjengelighet</b>: Reduser gjennomsiktighet og Økt kontrast fjerner atmosfæren automatisk.</li>
</ul></div>
<div class="card"><span class="pill">Android · Material 3 Expressive</span>
<ul>
<li><b>Merkefargene som standard</b>: Midnatt + eter-skjemaet fra <code>DeckhandTokens.kt</code>. Material You (dynamiske farger) blir et valg i innstillinger, ikke standard, så appen kjennes igjen.</li>
<li><b>Ikon</b>: adaptivt ikon med samme merke som Apple, pluss monokromt lag for tematiserte ikoner.</li>
<li><b>Styrker</b>: kant-til-kant, prediktiv tilbake, delte elementoverganger for kort, NavigationSuiteScaffold på brett og sammenleggbare, Glance-widgets, hurtiginnstillingsflis for livstelleren, haptikk.</li>
<li><b>Form og bevegelse</b>: Material-formskala (12/16/28) og fjærbasert bevegelse.</li>
</ul></div>
<div class="card"><span class="pill">Nettsiden</span>
<ul>
<li><b>Utstillingsvinduet</b>: midnattsfelt med eterlys øverst, som app-ikonet. Ingen egne farger utenfor tokens.</li>
<li><b>Glassnavigasjon</b> med <code>backdrop-filter</code>, i Apple-ånd men nøytral.</li>
<li><b>Lenker og knapper</b> i eter (erstatter dagens gull og lavendel).</li>
<li><b>Lys og mørk</b> via <code>prefers-color-scheme</code>, redusert bevegelse respekteres.</li>
</ul></div>
</div>
</section>

<section id="stemme">
<h2><small>08</small>Stemme og tone</h2>
<p class="lead">Deckhand er en rolig dekksgutt som kan spillet: hjelpsom, presis og kort. Appene og nettsiden skrives på engelsk. Deckhand forteller hva som skjer og hva du kan gjøre, uten jubel og uten sjargong spilleren ikke bruker selv.</p>
<div class="dd">
<div class="card do"><b>Gjør</b><ul><li>Verb først på knapper: «Add Cards», «Scan Binder».</li><li>Bruk spillets egne ord riktig: Commander, mana value, maybeboard.</li><li>Vær konkret med tall: «92 / 100 cards».</li><li>Setningsstil i titler. Tomme tilstander sier hva som mangler og gir én handling.</li></ul></div>
<div class="card dont"><b>Unngå</b><ul><li>Utropstegn, emoji og «Oops!».</li><li>Vage feil: «Something went wrong». Si hva som feilet og hva du kan gjøre.</li><li>Ulike navn på samme funksjon på iOS og Android.</li><li>Markedsføringsspråk inne i appen.</li></ul></div>
</div>
</section>

<section id="assets">
<h2><small>09</small>Assets</h2>
<p class="lead">Alt er generert fra én kilde (<code>tokens/</code> og merkets geometri) og ligger i <code>brand/</code> i deckhand-site-repoet. Last ned enkeltfiler under, eller hele pakken.</p>
<p><a class="btn" href="deckhand-brand-kit.zip" download>{inline("graphics/deckhand-spark.svg", "spark")} Last ned hele pakken (.zip)</a></p>
{assets}
</section>
</main>
<footer><div class="wrap">Deckhand designprofil · versjon 1.0 · desember 2026</div></footer>
</body>
</html>
"""
(OUT / "index.html").write_text(html)
print("page", len(html))
