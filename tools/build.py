"""Builds the Hymns for the Church site into an output folder."""
import html, os, shutil, sys

OUT = sys.argv[1]
BASE_CSS = open(sys.argv[2]).read()
PREVIEW = len(sys.argv) > 3 and sys.argv[3] == 'preview'
SP = 'https://open.spotify.com/album/'
ARTIST = 'https://open.spotify.com/artist/21q5OSg8JT1ICg0jO4j8wT'
YT = 'https://www.youtube.com/watch?v='
CHANNEL = 'https://www.youtube.com/@HymnsfortheChurch'
APPLE_ARTIST = 'https://music.apple.com/us/artist/luke-hill/1722127089'
AM = 'https://music.apple.com/us/album/'
APPLE = {
 'quick-fix': 'quick-fix-single/6778334744', 'mens-retreat': 'mens-retreat-ep/1894404679',
 'the-voyage-of-life': 'the-voyage-of-life-ep/1839739666', 'childhood': 'childhood-single/1833210514',
 'glory-road': 'glory-road/1820074697', 'ruin-your-life': 'ruin-your-life-single/1812175407',
 'youll-never-be-ready': 'youll-never-be-ready-single/1806773852', 'doubts': 'doubts-single/1797641516',
 'all-glory-to-the-dying-lamb': 'all-glory-to-the-dying-lamb-single/1760458118',
 'god-moves-in-a-mysterious-way-live': 'god-moves-in-a-mysterious-way-live-version-single/1755729628',
 'hymns-for-the-church-ep': 'hymns-for-the-church-ep/1734717092', 'heaven': 'heaven-single/1722372354',
}

# title, slug, kind, year, spotify id, date, tracks [(name, dur, youtube id)], blurb
R = [
 ("Quick Fix", "quick-fix", "Single", 2026, "5gzE37vHXSPyCWPRWVw5p8", None, [("Quick Fix", "3:04", None)], None),
 ("Men\u2019s Retreat", "mens-retreat", "EP", 2026, "47o11gpVm1D35jurlxFvIx", None,
  [("I Know That My Redeemer Lives", "2:10", None), ("They\u2019ll Know We Are Christians", "1:59", None),
   ("The Son of God Goes Forth to War", "2:31", None), ("Onward", "3:38", None), ("A Mighty Fortress Is Our God", "3:05", None)],
  "Five hymns and songs for men to sing together."),
 ("The Voyage of Life", "the-voyage-of-life", "EP", 2025, "0XZkK9gNeM2lzZuD3izaK0", "September 22, 2025",
  [("Childhood", "3:57", None), ("Youth", "2:40", None), ("Manhood", "1:57", None), ("Old Age", "2:57", None)], None),
 ("Childhood", "childhood", "Single", 2025, "7bRcaPgr0HvzIWTgPXcKxh", None, [("Childhood", "4:17", None)], None),
 ("Glory Road", "glory-road", "Album", 2025, "5r21IaqzyXN3F6pOSfAAl1", "June 25, 2025",
  [("Doubts", "3:01", None), ("Ruin Your Life", "3:04", None), ("Stoic", "2:47", None), ("Wisdom", "4:01", None),
   ("You\u2019ll Never Be Ready", "3:39", None), ("ruin your life (memo)", "2:41", None), ("Greenhouse", "3:43", None), ("Glory Road", "3:54", None)], None),
 ("Ruin Your Life", "ruin-your-life", "Single", 2025, "02ai883QVHM7nf8Vga7cBa", None, [("Ruin Your Life", None, None)], None),
 ("You\u2019ll Never Be Ready", "youll-never-be-ready", "Single", 2025, "4CpY40Mi7HTTkUHRP1iy5y", None, [("You\u2019ll Never Be Ready", None, None)], None),
 ("Doubts", "doubts", "Single", 2025, "2UmVFdZBMqbaCrvrnFLOQB", None, [("Doubts", None, None)], None),
 ("Bread of Life", "bread-of-life", "Single", 2024, "4nf1Fr1enNecTWAL18EO1d", None, [("Bread of Life", None, "jUAATr2qApI")], None),
 ("All Glory to the Dying Lamb", "all-glory-to-the-dying-lamb", "Single", 2024, "5lLeWxX3mY3cZEI2zZ86Sw", None, [("All Glory to the Dying Lamb", None, None)], None),
 ("God Moves in a Mysterious Way (Live)", "god-moves-in-a-mysterious-way-live", "Single", 2024, "5lnaO5piMBSDYxIg2k63MS", None,
  [("God Moves in a Mysterious Way (Live)", None, "ubiWPdyzfho")], "A studio version is on the Hymns for the Church EP."),
 ("Your Neighbors Are Perishing", "your-neighbors-are-perishing", "Single", 2024, "1OzICtXChx9b8X1QxeQXgU", None, [("Your Neighbors Are Perishing", None, "nTyu0Xmb_ow")], None),
 ("Hymns for the Church", "hymns-for-the-church-ep", "EP", 2024, "4SA4khPA4laYINaDvOrvqY", "March 29, 2024",
  [("When We All Get to Heaven", "3:15", "qzxHYt3Zs8w"), ("I Asked the Lord", "2:45", "tAQPUmg9kco"), ("Help Me to Be Holy", "3:23", "B-uKrGcZMNY"),
   ("Day of Judgment! Day of Wonders!", "3:12", "2s2nWT_sKXA"), ("God Moves in a Mysterious Way", "3:23", "VtPddxuM2P8")], None),
 ("When We All Get to Heaven", "when-we-all-get-to-heaven", "Single", 2024, "6cen5ZvUr2OuL0iwpRO0go", None, [("When We All Get to Heaven", None, "qzxHYt3Zs8w")], None),
 ("I Asked the Lord", "i-asked-the-lord", "Single", 2024, "20U3pbYogvZOOYyuhmNpt5", None, [("I Asked the Lord", None, "tAQPUmg9kco")], None),
 ("Heaven", "heaven", "Single", 2023, "1zIpw6Dn9LErKNJmAnXrEk", None, [("Heaven", None, None)], None),
]

ALSO_ON = {
 'doubts': 'glory-road', 'ruin-your-life': 'glory-road', 'youll-never-be-ready': 'glory-road',
 'childhood': 'the-voyage-of-life', 'when-we-all-get-to-heaven': 'hymns-for-the-church-ep',
 'i-asked-the-lord': 'hymns-for-the-church-ep',
}

TRACK_SP = {
 'mens-retreat': ['6myzVUnSEOVL95MUeQNyWi', '2Fgrz9SaWqu3oSJ7bybut0', '7oDOSEAOQKQrTg57skUSRU', '49V1L73SjV2kza7dZgtGCN', '3A7RH4LMzMDjd5U0S03n27'],
 'the-voyage-of-life': ['2oTwgnCbxfOOynUllsl4Ax', '1BzaezCTEW7cWcPgE4P8NK', '4cp5vCaS3kVhAg8y5PwSdl', '24EoSxS7kFzQIUJOxo3spk'],
 'glory-road': ['0dju40iBhqgtys6S7QIeFa', '5OYeZyiji2MpTENmCsYrG5', '14ffz1o7IUWbo21v48pz41', '6cLg1byyEsuCB9CTLishQX', '5TYPCClgg9lzsdpGJFXPl0', '4A7qDHwPOLtXJw4OC5lB8I', '5Wyx28p4ASnWGNCoa2I8KD', '5QhDD1T07K43eaJsLHwNmo'],
 'hymns-for-the-church-ep': ['2V0bpW7SgLMf2uAL9P0LB4', '6GBTsl35NoKHcmIon0pucd', '0sIgesW656h17Sh176wHkq', '6Jf80B7hyeVmD3BNXQeS3g', '0Nwa3lv2VKJSjfk3xXb9dg'],
}
APPLE_TRACK = {
 ('mens-retreat', 1): 'i-know-that-my-redeemer-lives/1894404679?i=1894404683',
 ('mens-retreat', 2): 'theyll-know-we-are-christians/1894404679?i=1894404864',
 ('glory-road', 1): 'doubts/1820074697?i=1820074698', ('glory-road', 2): 'ruin-your-life/1820074697?i=1820074700',
 ('glory-road', 4): 'wisdom/1820074697?i=1820074702', ('glory-road', 8): 'glory-road/1820074697?i=1820074706',
 ('hymns-for-the-church-ep', 1): 'when-we-all-get-to-heaven/1734717092?i=1734717095',
 ('hymns-for-the-church-ep', 2): 'i-asked-the-lord/1734717092?i=1734717096',
 ('hymns-for-the-church-ep', 3): 'help-me-to-be-holy/1734717092?i=1734717097',
 ('hymns-for-the-church-ep', 5): 'god-moves-in-a-mysterious-way/1734717092?i=1734717100',
}
# album track -> single page with the same song
AS_SINGLE = {
 ('glory-road', 1): 'doubts', ('glory-road', 2): 'ruin-your-life', ('glory-road', 5): 'youll-never-be-ready',
 ('the-voyage-of-life', 1): 'childhood', ('hymns-for-the-church-ep', 1): 'when-we-all-get-to-heaven',
 ('hymns-for-the-church-ep', 2): 'i-asked-the-lord', ('hymns-for-the-church-ep', 5): 'god-moves-in-a-mysterious-way-live',
}

def slugify(t):
    import re
    return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('\u2019', '').replace("'", '')).strip('-')

def song_slug(rslug, title):
    return f'{rslug}--{slugify(title)}'

# Songs list on the home page -> which release page
SONGS = [
 ("I Know That My Redeemer Lives", "../songs/mens-retreat--i-know-that-my-redeemer-lives", "New \u00b7 Men\u2019s Retreat"),
 ("They\u2019ll Know We Are Christians", "../songs/mens-retreat--theyll-know-we-are-christians", "New \u00b7 Men\u2019s Retreat"),
 ("The Son of God Goes Forth to War", "../songs/mens-retreat--the-son-of-god-goes-forth-to-war", "New \u00b7 Men\u2019s Retreat"),
 ("Onward", "../songs/mens-retreat--onward", "New \u00b7 Men\u2019s Retreat"),
 ("A Mighty Fortress Is Our God", "../songs/mens-retreat--a-mighty-fortress-is-our-god", "New \u00b7 Men\u2019s Retreat"),
 ("Bread of Life", "bread-of-life", ""),
 ("All Glory to the Dying Lamb", "all-glory-to-the-dying-lamb", ""),
 ("God Moves in a Mysterious Way", "god-moves-in-a-mysterious-way-live", "Studio and live"),
 ("Your Neighbors Are Perishing", "your-neighbors-are-perishing", ""),
 ("When We All Get to Heaven", "when-we-all-get-to-heaven", ""),
 ("I Asked the Lord", "i-asked-the-lord", ""),
 ("Help Me to Be Holy", "../songs/hymns-for-the-church-ep--help-me-to-be-holy", ""),
 ("Day of Judgment! Day of Wonders!", "../songs/hymns-for-the-church-ep--day-of-judgment-day-of-wonders", ""),
]

RES = [
 ("10ofThose \u00b7 Book", "Does God Care How We Worship?", "Ligon Duncan", "https://us.10ofthose.com/product/9781629957920/does-god-care-how-we-worship"),
 ("9Marks", "Sing to One Another", "Matt Boswell", "https://www.9marks.org/article/sing-to-one-another/"),
 ("9Marks", "Yes, Singing Really Does Change People", "Shai Linne", "https://www.9marks.org/article/yes-singing-really-does-change-people/"),
 ("9Marks", "Congregational Singing: Can Musical Style Dilute This Ordinary Means of Grace?", "Neal Woollard", "https://www.9marks.org/article/congregational-singing-can-musical-style-dilute-this-ordinary-means-of-grace/"),
 ("9Marks", "My Congregation Barely Sings; How Can I Help?", "Jonathan Leeman", "https://www.9marks.org/article/journalmy-congregation-barely-sings-how-can-i-help/"),
]

SHOW_CHURCH_FILES = False  # set True once lead sheets are added

EXTRA_CSS = """
.crumb{padding:28px 0 0;font-size:14px}.crumb a{color:var(--soft);text-decoration:none}.crumb a:hover{color:var(--accent)}
.rhero{display:flex;flex-wrap:wrap;gap:40px 64px;align-items:flex-end;padding:40px 0 56px;border-bottom:1px solid var(--line)}
.rhero h1{font-size:clamp(44px,6vw,72px);line-height:1.04;flex:999 1 480px}
.meta{flex:1 1 240px;display:flex;flex-direction:column;gap:8px;font-size:15px;color:var(--muted)}
.blurb{margin:18px 0 0;font-size:18px;color:var(--muted);max-width:600px;line-height:1.6}
.cols{display:flex;flex-wrap:wrap;gap:48px 64px;padding:56px 0 96px}
.main{flex:999 1 520px;min-width:0;display:flex;flex-direction:column;gap:48px}
.side{flex:1 1 300px;display:flex;flex-direction:column;gap:20px}
h2.h3{font-family:var(--serif);font-weight:400;font-size:32px;margin:0 0 16px}
.tracks{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.tracks li{border-bottom:1px solid var(--line)}
.tracks li a{display:flex;gap:16px;align-items:baseline;padding:16px 4px;color:var(--ink);text-decoration:none;transition:background .15s}
.tracks li a:hover{background:var(--paper2)}
.tracks li a:hover .tt{color:var(--accent)}
.tracks .arr{color:var(--accent);font-weight:500}
.pn{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;border-top:1px solid var(--line);padding-top:24px;font-size:15px}
.pn a{font-weight:500;text-decoration:none}
.pn span{display:block;font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:4px}
.tracks .tn{flex:0 0 24px;font-size:14px;color:var(--soft)}
.tracks .tt{flex:1 1 auto;min-width:0;font-family:var(--serif);font-size:24px}
.tracks .td{font-size:14px;color:var(--soft);font-variant-numeric:tabular-nums}
.tracks a{font-size:14px;font-weight:500}
.video{position:relative;width:100%;aspect-ratio:16/9;background:var(--ink)}
.spot{width:100%;height:352px;border:0;border-radius:12px;display:block;background:var(--paper2)}
.spot.compact{height:152px}
.also{margin:0;font-size:17px;color:var(--muted)}.also a{font-family:var(--serif);font-size:22px}
.vprev{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;color:var(--paper);text-decoration:none;font-weight:500;background:linear-gradient(#2a2620,#1D1B17)}
.vprev:hover{color:#fff}
.play{width:72px;height:72px;border-radius:50%;background:var(--accent);position:relative;flex:none}
.play::after{content:"";position:absolute;left:29px;top:22px;border-left:20px solid #fff;border-top:14px solid transparent;border-bottom:14px solid transparent}
.play.sm{width:52px;height:52px}.play.sm::after{left:21px;top:15px;border-left:15px solid #fff;border-top:11px solid transparent;border-bottom:11px solid transparent}
.pprev{display:flex;align-items:center;gap:18px;padding:22px;background:var(--ink);color:var(--paper);text-decoration:none;border-radius:4px;line-height:1.4}
.pprev strong{font-family:var(--serif);font-weight:400;font-size:22px}
.pprev:hover{color:#fff;background:#000}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.panel{background:var(--paper2);padding:28px;display:flex;flex-direction:column;gap:14px}
.panel h2.h3{font-size:26px;margin:0}
.panel .btn{justify-content:center}
.dl{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 0;border-top:1px solid var(--line);font-size:15px}
.dl:first-of-type{border-top:0}
.dl span{color:var(--ink);font-weight:500}
.dl a{font-weight:500}
.dl em{font-style:normal;font-size:13px;color:var(--soft)}
.small{margin:0;font-size:14px;line-height:1.6;color:var(--soft)}
form{display:flex;flex-direction:column;gap:18px;max-width:640px}
label{display:flex;flex-direction:column;gap:8px;font-size:14px;font-weight:600}
input,textarea{font:inherit;font-weight:400;font-size:16px;padding:14px 16px;border:1px solid #BDB2A0;background:#FFFDF8;color:var(--ink);border-radius:2px}
input:focus,textarea:focus{outline:2px solid var(--accent);outline-offset:1px;border-color:var(--accent)}
textarea{min-height:180px;resize:vertical}
button.btn{cursor:pointer;font-family:inherit;align-self:flex-start}
.req{color:var(--accent)}
"""

def esc(t): return html.escape(t, quote=True)

def page(title, body, depth, desc):
    p = '../' * depth
    credit = ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="claude:search" content="{esc(desc)} A website redesign concept for a hymn writer, with warm paper tones, serif titles, song pages and a contact form.">
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}style.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hymns for the Church">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://hymns-redesign.netlify.app/og.png">
<meta name="twitter:card" content="summary_large_image">
</head>
<body>
<header>
<div class="wrap">
<nav aria-label="Main">
<a class="brand" href="{p}index.html">Hymns for the Church</a>
<div class="links">
<a href="{p}index.html#songs">Songs</a>
<a href="{p}index.html#music">Music</a>
<a href="{p}index.html#about">About</a>
<a href="{p}index.html#resources">Resources</a>
<a href="{p}contact.html">Contact</a>
</div>
</nav>
</div>
</header>
<main>
{body}
</main>
<footer>
<div class="wrap">
<span class="brand">Hymns for the Church</span>
<div class="links">
<a href="{ARTIST}">Spotify</a>
<a href="{APPLE_ARTIST}">Apple Music</a>
<a href="{CHANNEL}">YouTube</a>
<a href="{p}contact.html">Contact</a>
</div>
<small>&copy; Luke Hill. Soli Deo gloria.{credit}</small>
</div>
</footer>
</body>
</html>
"""

def release_page(r):
    title, slug, kind, year, sid, date, tracks, blurb = r
    meta = f'<span>{kind} &middot; {year}</span>'
    if date: meta += f'<span>Released {esc(date)}</span>'
    n = len(tracks)
    single = kind == 'Single'
    if single:
        if tracks[0][1]: meta += f'<span>{tracks[0][1]}</span>'
    else:
        meta += f'<span>{n} songs</span>'
    rows = ''
    for i, (t, d, y) in enumerate(tracks, 1):
        rows += f'<li><a href="../songs/{song_slug(slug, t)}.html"><span class="tn">{i:02d}</span><span class="tt">{esc(t)}</span>'
        if d: rows += f'<span class="td">{d}</span>'
        rows += '<span class="arr" aria-hidden="true">&rarr;</span></a></li>\n'
    vids = [(t, y) for t, d, y in tracks if y]
    video = ''
    if vids:
        t, y = vids[0]
        if PREVIEW:
            vid_html = f'<a class="video vprev" href="{YT}{y}"><span class="play" aria-hidden="true"></span><span>Watch &ldquo;{esc(t)}&rdquo; on YouTube</span></a>'
        else:
            vid_html = f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{y}" title="{esc(t)} video" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
        video = f'''<div>
<h2 class="h3">Watch and learn</h2>
{vid_html}
</div>'''
    if PREVIEW:
        player = f'<div><h2 class="h3">Play</h2><a class="pprev" href="{SP}{sid}"><span class="play sm" aria-hidden="true"></span><span><strong>{esc(title)}</strong><br>Play on Spotify</span></a></div>'
    else:
      player = f'<div><h2 class="h3">Play</h2><iframe class="spot{' compact' if single else ''}" src="https://open.spotify.com/embed/album/{sid}" title="{esc(title)} on Spotify" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe></div>'
    also = ALSO_ON.get(slug)
    also_html = ''
    if also:
        t2, s2 = next((x[0], x[1]) for x in R if x[1] == also)
        also_html = f'<p class="also">Also on <a href="{s2}.html">{esc(t2)}</a></p>'
    if single:
        main = (video.replace('<h2 class="h3">Watch and learn</h2>', '<h2 class="h3">Watch</h2>') if video else '') + player + also_html
    else:
        main = f'<div><h2 class="h3">Songs</h2><ol class="tracks">{rows}</ol></div>' + player + video
    apple = f'<a class="btn line" href="{AM}{APPLE[slug]}">Apple Music</a>' if slug in APPLE else ''
    yt_btn = f'<a class="btn line" href="{YT}{vids[0][1]}">YouTube</a>' if vids else ''
    lead = '<!-- Add the PDF links here when they are ready: replace each "Coming soon" with <a href="files/your-file.pdf">Download</a> -->'
    church_open, church_close = ('', '') if SHOW_CHURCH_FILES else ('<!-- hidden until lead sheets exist\n', '\n-->')
    sheets = ''.join(f'<div class="dl"><span>{label}</span><em>Coming soon</em></div>\n' for label in ['Lead sheet (PDF)', 'Chord chart (PDF)', 'Lyrics'])
    body = f'''<div class="wrap">
<p class="crumb"><a href="../index.html#music">&larr; All releases</a></p>
<section class="rhero">
<div style="flex:999 1 480px">
<p class="eyebrow">{kind}</p>
<h1 style="margin-top:12px">{esc(title)}</h1>
{f'<p class="blurb">{esc(blurb)}</p>' if blurb else ''}
</div>
<div class="meta">{meta}</div>
</section>
<div class="cols">
<div class="main">
{main}
</div>
<aside class="side">
<div class="panel">
<h2 class="h3">Open in</h2>
<a class="btn dark" href="{SP}{sid}">Spotify</a>
{apple}
{yt_btn}
</div>
{church_open}<div class="panel">
<h2 class="h3">For your church</h2>
{lead}
{sheets}<p class="small">Want to use this in your church before the charts are up? <a href="../contact.html">Get in touch</a>.</p>
</div>{church_close}
</aside>
</div>
</div>'''
    desc = f'{title}, {kind.lower()} by Luke Hill ({year}). Listen, watch and find lead sheets for your church.'
    return page(f'{title} | Hymns for the Church', body, 1, desc)

def song_page(r, i):
    rtitle, rslug, kind, year, sid, date, tracks, blurb = r
    t, d, y = tracks[i - 1]
    tsp = TRACK_SP[rslug][i - 1]
    meta = f'<span>Track {i} of {len(tracks)}</span>'
    if d: meta += f'<span>{d}</span>'
    meta += f'<span>{kind} &middot; {year}</span>'
    video = ''
    if y:
        if PREVIEW:
            video = f'<div><h2 class="h3">Watch</h2><a class="video vprev" href="{YT}{y}"><span class="play" aria-hidden="true"></span><span>Watch &ldquo;{esc(t)}&rdquo; on YouTube</span></a></div>'
        else:
            video = f'<div><h2 class="h3">Watch</h2><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{y}" title="{esc(t)} video" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div></div>'
    if PREVIEW:
        player = f'<div><h2 class="h3">Play</h2><a class="pprev" href="https://open.spotify.com/track/{tsp}"><span class="play sm" aria-hidden="true"></span><span><strong>{esc(t)}</strong><br>Play on Spotify</span></a></div>'
    else:
        player = f'<div><h2 class="h3">Play</h2><iframe class="spot compact" src="https://open.spotify.com/embed/track/{tsp}" title="{esc(t)} on Spotify" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe></div>'
    notes = f'<p class="also">From <a href="../music/{rslug}.html">{esc(rtitle)}</a></p>'
    single = AS_SINGLE.get((rslug, i))
    if single:
        st = next(x[0] for x in R if x[1] == single)
        notes += f'<p class="also" style="font-size:15px">Also released as the single <a href="../music/{single}.html" style="font-size:15px;font-family:inherit">{esc(st)}</a></p>'
    pn = '<nav class="pn" aria-label="Other songs on this release">'
    if i > 1:
        pt = tracks[i - 2][0]
        pn += f'<a href="{song_slug(rslug, pt)}.html"><span>Previous</span>&larr; {esc(pt)}</a>'
    else:
        pn += '<i></i>'
    if i < len(tracks):
        nt = tracks[i][0]
        pn += f'<a href="{song_slug(rslug, nt)}.html" style="text-align:right"><span>Next</span>{esc(nt)} &rarr;</a>'
    pn += '</nav>'
    apple = APPLE_TRACK.get((rslug, i))
    apple_btn = f'<a class="btn line" href="{AM}{apple}">Apple Music</a>' if apple else (f'<a class="btn line" href="{AM}{APPLE[rslug]}">Apple Music</a>' if rslug in APPLE else '')
    yt_btn = f'<a class="btn line" href="{YT}{y}">YouTube</a>' if y else ''
    church_open, church_close = ('', '') if SHOW_CHURCH_FILES else ('<!-- hidden until lead sheets exist\n', '\n-->')
    sheets = ''.join(f'<div class="dl"><span>{label}</span><em>Coming soon</em></div>\n' for label in ['Lead sheet (PDF)', 'Chord chart (PDF)', 'Lyrics'])
    body = f'''<div class="wrap">
<p class="crumb"><a href="../music/{rslug}.html">&larr; {esc(rtitle)}</a></p>
<section class="rhero">
<div style="flex:999 1 480px">
<p class="eyebrow">Song &middot; {esc(rtitle)}</p>
<h1 style="margin-top:12px">{esc(t)}</h1>
</div>
<div class="meta">{meta}</div>
</section>
<div class="cols">
<div class="main">
{video}
{player}
{notes}
{pn}
</div>
<aside class="side">
<div class="panel">
<h2 class="h3">Open in</h2>
<a class="btn dark" href="https://open.spotify.com/track/{tsp}">Spotify</a>
{apple_btn}
{yt_btn}
</div>
{church_open}<div class="panel">
<h2 class="h3">For your church</h2>
<!-- Add the PDF links here when they are ready: replace each "Coming soon" with <a href="../files/your-file.pdf">Download</a> -->
{sheets}<p class="small">Want to use this in your church before the charts are up? <a href="../contact.html">Get in touch</a>.</p>
</div>{church_close}
</aside>
</div>
</div>'''
    return page(f'{t} | Hymns for the Church', body, 1, f'{t}, from {rtitle} by Luke Hill. Listen, watch and find lead sheets for your church.')

def index_page():
    songs = ''.join(
        f'<li><a href="music/{s}.html"><span class="num">{i:02d}</span><span class="st">{esc(t)}</span>'
        + (f'<span class="note">{n}</span>' if n else '') + '<span class="go-sm">Listen &rarr;</span></a></li>\n'
        for i, (t, s, n) in enumerate(SONGS, 1))
    rels = ''.join(
        f'<a class="rel{" big" if k != "Single" else ""}" href="music/{sl}.html"><p class="k">{k} &middot; {y}</p><p class="t">{esc(t)}</p><p class="l">Songs and resources &rarr;</p></a>\n'
        for t, sl, k, y, *_ in R)
    res = ''.join(f'<a class="card" href="{u}"><p class="src">{esc(s)}</p><p class="t">{esc(t)}</p><p class="a">{esc(a)}</p><p class="go-sm">Read &rarr;</p></a>\n' for s, t, a, u in RES)
    body = f'''<div class="wrap">
<section class="hero">
<div class="hero-text">
<p class="eyebrow">Congregational hymns by Luke Hill</p>
<h1>Theologically rich words, <em>set to melodies</em> a whole church can sing.</h1>
<p class="lede">New tunes and fresh arrangements of old hymns, written for the pews, not the stage. Free to listen, learn and sing with your congregation.</p>
<div class="actions">
<a class="btn dark" href="#songs">Browse the songs</a>
<a class="btn line" href="{ARTIST}">Listen on Spotify</a>
</div>
</div>
<a class="feature" href="music/mens-retreat.html">
<p class="eyebrow">New EP &middot; 2026</p>
<span class="title">Men&rsquo;s Retreat</span>
<ol>
<li>I Know That My Redeemer Lives</li>
<li>They&rsquo;ll Know We Are Christians</li>
<li>The Son of God Goes Forth to War</li>
<li>Onward</li>
<li>A Mighty Fortress Is Our God</li>
</ol>
<span class="go">See the EP &rarr;</span>
</a>
</section>
</div>

<section class="purpose" aria-label="Our purpose">
<div class="wrap">
<p class="quote">&ldquo;Hymns for the Church exists to combine theologically rich lyrics with singable melodies for the benefit of the church.&rdquo;</p>
<p class="eyebrow">Our purpose</p>
</div>
</section>

<section class="block" id="songs">
<div class="wrap">
<div class="head">
<h2>The songs</h2>
<p>Each hymn has its own page with listening links, and videos to learn from.</p>
</div>
<ol class="songs">
{songs}</ol>
</div>
</section>

<section class="block" id="music" style="padding-top:0">
<div class="wrap">
<div class="head">
<h2>All releases</h2>
<p>Albums, EPs and singles from Luke Hill, newest first.</p>
</div>
<div class="grid">
{rels}</div>
</div>
</section>

<section class="about" id="about">
<div class="wrap">
<h2>About Luke</h2>
<div class="body">
<p>[Insert bio here]</p>
<a href="contact.html" style="font-size:16px;font-weight:500">Bring these hymns to your church &rarr;</a>
</div>
</div>
</section>

<section class="block resources" id="resources">
<div class="wrap">
<div class="head">
<h2>For pastors &amp; worship leaders</h2>
<p>Reading on why congregational singing matters, and how to help a church sing well.</p>
</div>
<div class="grid">
{res}</div>
</div>
</section>

<section class="contact" id="contact">
<div class="wrap">
<div>
<h2>Get in touch</h2>
<p>Questions about using a hymn in your church, lead sheets, or anything else? Luke would love to hear from you.</p>
</div>
<a class="btn red" href="contact.html">Contact Luke</a>
</div>
</section>'''
    return page('Hymns for the Church | Luke Hill', body, 0,
                'Congregational hymns by Luke Hill: theologically rich words set to melodies a whole church can sing.')

def contact_page():
    form_open = '<form action="[FORM ENDPOINT]" method="post">' if PREVIEW else '<form name="contact" method="post" action="/thanks.html" data-netlify="true" netlify-honeypot="company"><input type="hidden" name="form-name" value="contact"><p hidden><label>Leave this empty <input name="company"></label></p>'
    body = '''<div class="wrap">
<div class="cols" style="padding-top:72px">
<div class="main">
<div>
<p class="eyebrow">Contact</p>
<h1 style="font-size:clamp(44px,6vw,68px);margin:12px 0 16px">Send Luke a message</h1>
<p class="blurb" style="margin:0">Questions about using a hymn in your church, lead sheets, suggestions, or anything else. Luke would love to hear from you.</p>
</div>
''' + form_open + '''
<label><span>Name <span class="req" aria-hidden="true">*</span></span><input type="text" name="name" autocomplete="name" required></label>
<label><span>Email <span class="req" aria-hidden="true">*</span></span><input type="email" name="email" autocomplete="email" required></label>
<label>Church (optional)<input type="text" name="church" autocomplete="organization"></label>
<label>Message<textarea name="message"></textarea></label>
<p class="small">By submitting this form you agree to receive email communication from Hymns for the Church.</p>
<button class="btn red" type="submit">Send message</button>
<p class="small" id="formnote" role="status"></p>
</form>
<script>{const f=document.querySelector('form');f.addEventListener('submit',e=>{if((f.getAttribute('action')||'').startsWith('[')){e.preventDefault();document.getElementById('formnote').textContent='Preview only: this form is not connected yet, so nothing was sent.'}})}</script>
</div>
<aside class="side">
<div class="panel">
<h2 class="h3">Listen along</h2>
<a class="btn dark" href="''' + ARTIST + '''">Spotify</a>
<a class="btn line" href="''' + APPLE_ARTIST + '''">Apple Music</a>
<a class="btn line" href="''' + CHANNEL + '''">YouTube</a>
</div>
</aside>
</div>
</div>'''
    return page('Contact | Hymns for the Church', body, 0, 'Contact Luke Hill about Hymns for the Church.')

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/music')
os.makedirs(OUT + '/songs')
open(OUT + '/style.css', 'w').write(BASE_CSS.strip() + '\n' + EXTRA_CSS)
open(OUT + '/index.html', 'w').write(index_page())
open(OUT + '/contact.html', 'w').write(contact_page())
thanks = '<div class="wrap"><div class="cols" style="padding-top:96px"><div class="main"><div><p class="eyebrow">Message sent</p><h1 style="font-size:clamp(44px,6vw,68px);margin:12px 0 16px">Thank you</h1><p class="blurb" style="margin:0">Luke has your message and will get back to you soon.</p><p style="margin-top:28px"><a class="btn dark" href="index.html">Back to the home page</a></p></div></div></div></div>'
open(OUT + '/thanks.html', 'w').write(page('Thank you | Hymns for the Church', thanks, 0, 'Thanks for contacting Hymns for the Church.'))
nf = '<div class="wrap"><div class="cols" style="padding-top:96px"><div class="main"><div><p class="eyebrow">Page not found</p><h1 style="font-size:clamp(44px,6vw,68px);margin:12px 0 16px">This page has wandered off</h1><p class="blurb" style="margin:0">The link may be old or mistyped. Try the songs or the full list of releases.</p><p style="margin-top:28px;display:flex;flex-wrap:wrap;gap:14px"><a class="btn dark" href="/#songs">Browse the songs</a><a class="btn line" href="/#music">All releases</a></p></div></div></div></div>'
open(OUT + '/404.html', 'w').write(page('Page not found | Hymns for the Church', nf, 0, 'Page not found.').replace('href="index.html', 'href="/index.html').replace('href="contact.html', 'href="/contact.html').replace('href="style.css', 'href="/style.css'))
tools_dir = os.path.dirname(os.path.abspath(__file__))
for f in ['og.png', 'favicon.svg', 'apple-touch-icon.png']:
    if os.path.exists(os.path.join(tools_dir, f)):
        shutil.copy(os.path.join(tools_dir, f), os.path.join(OUT, f))
n_songs = 0
for r in R:
    open(f'{OUT}/music/{r[1]}.html', 'w').write(release_page(r))
    if r[2] != 'Single':
        for i in range(1, len(r[6]) + 1):
            open(f'{OUT}/songs/{song_slug(r[1], r[6][i - 1][0])}.html', 'w').write(song_page(r, i))
            n_songs += 1
print('song pages:', n_songs)
print('pages:', 2 + len(R))
