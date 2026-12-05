#!/usr/bin/env python3
"""Builds the SEO content pages from scripts/data.json (exported from the app). Run: python3 scripts/build-pages.py"""
import json, os, html
D = json.load(open(os.path.join(os.path.dirname(__file__), 'data.json')))
E = html.escape
SITE = 'https://patentiamo.it'
import datetime
LASTMOD = datetime.date.today().isoformat()
TOTAL = f"{D['total']:,}".replace(',', '.')

def head(title, desc, path, lang='it', alt=None, ld=None, prefix=''):
    alts = ''
    if alt:
        alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alt.items()) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt.get("it", path)}">'
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="theme-color" content="#0B1530"><title>{E(title)}</title><meta name="description" content="{E(desc)}">'
            f'<link rel="canonical" href="{SITE}{path}">{alts}<link rel="stylesheet" href="{prefix}style.css"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">'
            f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{SITE}/img/og.jpg">'
            f'<meta property="og:url" content="{SITE}{path}"><meta property="og:type" content="article"><meta name="twitter:card" content="summary_large_image">{lds}</head><body>')

def nav(prefix='', bn=False):
    if bn:
        links = f'<a href="{prefix}bn/">হোম</a><a href="{prefix}parole-chiave.html">কি-ওয়ার্ড</a><a href="{prefix}capitoli.html">অধ্যায়</a><a href="{prefix}index.html">Italiano</a><a class="cta" href="{prefix}bn/#download">ডাউনলোড</a>'
    else:
        links = f'<a href="{prefix}capitoli.html">Capitoli</a><a href="{prefix}parole-chiave.html">Parole chiave</a><a href="{prefix}esame-patente-b.html">Esame</a><a href="{prefix}bn/">বাংলা</a><a class="cta" href="{prefix}index.html#scarica">Scarica</a>'
    return f'<header class="top"><div class="wrap"><nav><a class="logo" href="{prefix}index.html"><img src="{prefix}logo-64.png" width="32" height="32" alt="">Patentiamo</a><div class="links">{links}</div></nav></div></header>'

def foot(prefix=''):
    return (f'<footer><div class="wrap"><div><b style="color:#fff">Patentiamo</b> · Quiz Patente B<br>© 2026 Patentiamo. App indipendente, non è un&#39;app ufficiale del Ministero delle Infrastrutture e dei Trasporti.</div>'
            f'<div><a href="{prefix}capitoli.html">Capitoli</a><a href="{prefix}parole-chiave.html">Parole chiave</a><a href="{prefix}esame-patente-b.html">Esame</a><a href="{prefix}bn/">বাংলা</a><a href="{prefix}privacy.html">Privacy</a><a href="{prefix}delete-account.html">Elimina account</a><a href="mailto:info@patentiamo.it">info@patentiamo.it</a></div></div></footer></body></html>')

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}

CTA = ('<div class="band" style="margin-top:36px"><div><h2>Studia tutto questo nell\'app</h2><p>Domande, spiegazioni in bengalese, esami simulati. Gratis, presto su Google Play. · অ্যাপে সব শিখুন।</p></div>'
       '<a class="btn gold" href="index.html#scarica">Scopri Patentiamo</a></div>')

# ---------- parole chiave ----------
words = D['words']
vero = [w for w in words if w['v'] == 'V']; falso = [w for w in words if w['v'] == 'F']
def table(ws):
    rows = ''.join(f'<tr><td><b>{E(w["w"])}</b></td><td class="bn">{E(w["bn"])}</td><td>{w["n"]}</td><td>{w["ch"]}</td></tr>' for w in ws)
    return f'<div style="overflow-x:auto"><table><tr><th>Parola</th><th>বাংলা অর্থ</th><th>Domande</th><th>Capitoli</th></tr>{rows}</table></div>'
top = sorted(words, key=lambda w: -w['n'])[:6]
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": f'La parola "{w["w"]}" nei quiz patente è vera o falsa?',
     "acceptedAnswer": {"@type": "Answer", "text": f'Nelle {w["n"]} domande ufficiali che contengono "{w["w"]}", la risposta è sempre {"VERO" if w["v"] == "V" else "FALSO"}.'}} for w in top]}
body = f'''<main class="page"><div class="wrap">
<div class="kicker">Trucchi quiz patente · কি-ওয়ার্ড</div>
<h1>Parole chiave del quiz patente B: sempre VERO o sempre FALSO</h1>
<p class="sub">Abbiamo analizzato tutte le {TOTAL} domande ufficiali del quiz patente B. Queste {len(words)} parole e frasi compaiono <b>almeno 5 volte</b> e sono <b>sempre</b> in frasi vere oppure <b>sempre</b> in frasi false.</p>
<p class="bn">২৫ অধ্যায়ের {TOTAL}টি অফিসিয়াল প্রশ্ন বিশ্লেষণ করে এই {len(words)}টি শব্দ পাওয়া গেছে, যেগুলো থাকলে উত্তর সবসময় সত্য বা সবসময় মিথ্যা।</p>
<div class="note">Attenzione: le parole chiave aiutano a ricordare, ma la cosa più sicura è capire la regola. Nell'app ogni domanda ha la spiegazione completa. · শব্দ মনে রাখা সাহায্য করে, কিন্তু নিয়ম বোঝাই সবচেয়ে নিরাপদ।</div>
<h2 id="vero">✅ Sempre VERO ({len(vero)})</h2>{table(vero)}
<h2 id="falso">❌ Sempre FALSO ({len(falso)})</h2>{table(falso)}
{CTA}</div></main>'''
open('parole-chiave.html', 'w').write(head(f'Parole chiave quiz patente B: {len(words)} parole sempre vere o false', f'Le {len(words)} parole che nei {TOTAL} quiz ufficiali della patente B sono sempre VERE o sempre FALSE, con il significato in bengalese.', '/parole-chiave.html',
     ld=[faq, crumbs([('Patentiamo', '/'), ('Parole chiave', '/parole-chiave.html')])]) + nav() + body + foot())

# ---------- capitoli ----------
cards = ''.join(f'<div class="feat"><div><div class="kicker" style="font-size:12px">Capitolo {c["id"]}</div><h3>{E(c["it"])}</h3><p>{E(c["off"])}</p><span class="bn">{E(c["bn"])}</span>'
                f'<p style="margin-top:8px"><b>{c["n"]}</b> domande · {c["t"]} argomenti</p></div></div>' for c in D['chs'])
itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "I 25 capitoli della teoria della patente B",
            "itemListElement": [{"@type": "ListItem", "position": c['id'], "name": f'Capitolo {c["id"]}: {c["off"]}'} for c in D['chs']]}
body = f'''<main class="page"><div class="wrap">
<div class="kicker">Programma d'esame · পরীক্ষার সিলেবাস</div>
<h1>I 25 capitoli della teoria della patente B</h1>
<p class="sub">Il quiz della patente B prende le domande da 25 argomenti, dalla segnaletica alla manutenzione del veicolo. In totale {TOTAL} domande ufficiali. Ecco cosa studiare, capitolo per capitolo.</p>
<p class="bn">ইতালির B লাইসেন্স থিওরি পরীক্ষার প্রশ্ন ২৫টি অধ্যায় থেকে আসে। মোট {TOTAL}টি অফিসিয়াল প্রশ্ন।</p>
<div class="grid">{cards}</div>
{CTA}</div></main>'''
open('capitoli.html', 'w').write(head('I 25 capitoli della teoria patente B: programma e domande', f'Tutti i 25 capitoli del quiz patente B con il numero di domande ufficiali per capitolo ({TOTAL} in totale), anche in bengalese.', '/capitoli.html',
     ld=[itemlist, crumbs([('Patentiamo', '/'), ('Capitoli', '/capitoli.html')])]) + nav() + body + foot())

# ---------- esame ----------
faqx = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": "Com'è fatto l'esame di teoria della patente B?", "acceptedAnswer": {"@type": "Answer", "text": "Sono 30 affermazioni a cui rispondere Vero o Falso in 20 minuti, al computer. Si passa con al massimo 3 errori."}},
    {"@type": "Question", "name": "Da dove vengono le domande?", "acceptedAnswer": {"@type": "Answer", "text": f"Dall'elenco ufficiale delle domande del quiz patente B, diviso in 25 capitoli. Nell'app Patentiamo ci sono tutte le {TOTAL} domande."}},
    {"@type": "Question", "name": "Come studiare se l'italiano non è la mia lingua?", "acceptedAnswer": {"@type": "Answer", "text": "Studia per capitoli, leggi la spiegazione di ogni frase nella tua lingua, impara le parole chiave e fai molti esami simulati. Patentiamo ha le spiegazioni in bengalese e la traduzione di ogni parola."}}]}
body = f'''<main class="page"><div class="wrap">
<div class="kicker">Guida · গাইড</div>
<h1>Esame di teoria patente B: come funziona e come prepararsi</h1>
<p class="sub">Tutto quello che serve sapere sul quiz della patente B e un metodo di studio semplice, anche se l'italiano non è la tua prima lingua.</p>
<h2>Com'è fatto l'esame</h2>
<div class="grid">
<div class="stat"><b>30</b><span>affermazioni Vero/Falso</span></div><div class="stat"><b>20 min</b><span>tempo a disposizione</span></div><div class="stat"><b>max 3</b><span>errori per passare</span></div></div>
<p>Al computer leggi una frase alla volta (spesso con un'immagine) e rispondi <b>V</b> (vero) o <b>F</b> (falso). Puoi tornare indietro e cambiare le risposte prima di consegnare. Le frasi vengono dall'elenco ufficiale, diviso nei <a href="capitoli.html">25 capitoli</a>.</p>
<p class="bn">পরীক্ষায় ৩০টি বাক্য থাকে, প্রতিটির উত্তর সত্য (V) বা মিথ্যা (F)। সময় ২০ মিনিট, সর্বোচ্চ ৩টি ভুল করলে পাস।</p>
<h2>Metodo di studio in 5 passi</h2>
<div class="steps">
<div class="step"><h3>Un capitolo alla volta</h3><p>Inizia dai segnali (capitoli 2-10): sono tante domande facili da imparare con le immagini.</p></div>
<div class="step"><h3>Capisci, non memorizzare</h3><p>Leggi la spiegazione di ogni frase. Se una parola è difficile, traducila.</p></div>
<div class="step"><h3>Le parole trappola</h3><p>Impara le <a href="parole-chiave.html">parole chiave</a> che sono sempre vere o sempre false, come «solo» o «sempre».</p></div>
<div class="step"><h3>Ripassa gli errori</h3><p>Rifai ogni giorno le domande sbagliate finché non le sbagli più.</p></div>
<div class="step"><h3>Esami simulati</h3><p>Quando passi più esami simulati di fila con 0-3 errori, sei pronto.</p></div>
</div>
<h2 class="bn">বাংলায় সংক্ষেপে</h2>
<p class="bn">একটি করে অধ্যায় পড়ুন, প্রতিটি বাক্যের ব্যাখ্যা বুঝুন, কঠিন শব্দের অর্থ দেখুন, ফাঁদের শব্দগুলো (যেমন «solo», «sempre») মনে রাখুন, ভুলগুলো বারবার অনুশীলন করুন, আর নিয়মিত মক টেস্ট দিন। Patentiamo অ্যাপে সবকিছু বাংলা ব্যাখ্যাসহ আছে।</p>
{CTA}</div></main>'''
open('esame-patente-b.html', 'w').write(head('Esame teoria patente B: come funziona e come prepararsi (anche in bengalese)', "Com'è fatto il quiz della patente B (30 domande, 20 minuti, massimo 3 errori) e un metodo di studio in 5 passi, con guida in bengalese.", '/esame-patente-b.html',
     ld=[faqx, crumbs([('Patentiamo', '/'), ('Esame patente B', '/esame-patente-b.html')])]) + nav() + body + foot())

# ---------- Bengali home ----------
appld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Patentiamo: Quiz Patente B", "operatingSystem": "Android", "applicationCategory": "EducationalApplication",
         "inLanguage": "bn", "description": "ইতালির ড্রাইভিং লাইসেন্স B থিওরি পরীক্ষার প্রস্তুতি অ্যাপ, প্রতিটি প্রশ্নের বাংলা ব্যাখ্যাসহ।", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
body = f'''<div class="hero"><div class="wrap"><div>
<span class="pill"><i></i>শীঘ্রই Google Play-তে</span>
<h1 class="bn">ইতালির ড্রাইভিং লাইসেন্স <span>B</span>, এবার বাংলায় শিখুন</h1>
<p class="lead bn">{TOTAL}টি অফিসিয়াল প্রশ্ন, প্রতিটির সহজ বাংলা ব্যাখ্যা, আসল পরীক্ষার মতো মক টেস্ট আর যেকোনো ইতালিয়ান শব্দের বাংলা অর্থ। বিজ্ঞাপন নেই, ইন্টারনেট ছাড়াও চলে।</p>
<div class="btns"><!-- GOOGLE PLAY: see README.md, "Google Play badge" -->
<a class="btn gold play-soon" href="#download">▶ Google Play<small>শীঘ্রই আসছে</small></a><a class="btn ghost" href="../index.html">Italiano</a></div></div>
<div><div class="phone"><div class="screen"><div class="sbar"><p class="qn">প্রশ্ন ৭ / ৩০</p>
<p class="qc">বিপদ সংকেত</p></div>
<div class="q"><img class="sign" src="../img/segnale-pericolo.svg" width="70" height="62" alt="বিপদ সংকেত (segnale di pericolo generico)">
<p>Il segnale raffigurato è un segnale di <span class="hl">pericolo</span></p><div class="tr bn">ছবির সংকেতটি একটি বিপদ সংকেত (segnale di pericolo)।</div></div>
<div class="vf"><div class="v">✓ VERO</div><div>FALSO</div></div></div></div></div></div></div>
<section><div class="wrap bn"><div class="kicker">ফিচার</div><h2>পরীক্ষায় পাস করতে যা দরকার</h2>
<div class="grid">
<div class="feat"><img src="../img/study.jpg" width="640" height="420" alt="অধ্যায় অনুযায়ী পড়াশোনা" loading="lazy"><div><h3>২৫ অধ্যায়</h3><p>সব প্রশ্ন অধ্যায় অনুযায়ী, প্রতিটি বাক্যের বাংলা ব্যাখ্যা।</p></div></div>
<div class="feat"><img src="../img/exam.jpg" width="640" height="420" alt="মক টেস্ট" loading="lazy"><div><h3>আসল পরীক্ষার মতো</h3><p>৩০ প্রশ্ন, ২০ মিনিট, সর্বোচ্চ ৩টি ভুল।</p></div></div>
<div class="feat"><img src="../img/keywords.jpg" width="640" height="160" alt="কি-ওয়ার্ড" loading="lazy"><div><h3>কি-ওয়ার্ড</h3><p>যে শব্দ থাকলে উত্তর সবসময় সত্য বা মিথ্যা। <a href="../parole-chiave.html">তালিকা দেখুন</a></p></div></div>
<div class="feat"><img src="../img/signs.jpg" width="640" height="160" alt="ট্রাফিক সাইন" loading="lazy"><div><h3>সব ট্রাফিক সাইন</h3><p>প্রতিটি সাইনের অর্থ ও নিয়ম।</p></div></div>
<div class="feat"><img src="../img/ebook.jpg" width="640" height="160" alt="ই-বুক" loading="lazy"><div><h3>ই-বুক</h3><p>২৫ অধ্যায়ের পূর্ণ থিওরি, অফলাইনেও পড়া যায়।</p></div></div>
<div class="feat"><img src="../img/tutor.jpg" width="640" height="160" alt="শব্দের অর্থ" loading="lazy"><div><h3>শব্দের বাংলা অর্থ</h3><p>যেকোনো ইতালিয়ান শব্দে চাপ দিলেই বাংলা অর্থ।</p></div></div>
</div>
<h2 style="margin-top:44px">কীভাবে পড়বেন</h2><p>একটি করে অধ্যায় পড়ুন → ব্যাখ্যা বুঝুন → ভুলগুলো আবার অনুশীলন করুন → মক টেস্ট দিন। বিস্তারিত গাইড: <a href="../esame-patente-b.html">Esame patente B</a> · <a href="../capitoli.html">২৫ অধ্যায়</a></p>
<div id="download" class="band" style="margin-top:36px"><div><h2>শীঘ্রই Google Play-তে, বিনামূল্যে</h2><p>টেস্টার হতে চাইলে আমাদের ইমেইল করুন।</p></div><a class="btn gold" href="mailto:info@patentiamo.it?subject=Tester%20Patentiamo">✉ টেস্টার হন</a></div>
</div></section>'''
open('bn/index.html', 'w').write(head('ইতালির ড্রাইভিং লাইসেন্স B কুইজ বাংলায় · Patentiamo', f'ইতালির পাতেন্তে B থিওরি পরীক্ষার প্রস্তুতি: {TOTAL}টি অফিসিয়াল প্রশ্ন, বাংলা ব্যাখ্যা, মক টেস্ট। বিনামূল্যে, অফলাইনে চলে।', '/bn/', lang='bn',
     alt={'it': '/', 'bn': '/bn/'}, ld=[appld], prefix='../') + nav('../', bn=True) + body + foot('../'))

# ---------- sitemap ----------
pages = [('/', '1.0'), ('/bn/', '0.9'), ('/parole-chiave.html', '0.8'), ('/capitoli.html', '0.8'), ('/esame-patente-b.html', '0.8'), ('/privacy.html', '0.3'), ('/delete-account.html', '0.3')]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{LASTMOD}</lastmod><priority>{pr}</priority></url>\n' for p, pr in pages) + '</urlset>\n')
print('ok')
