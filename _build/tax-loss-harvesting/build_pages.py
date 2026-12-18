"""Build /tax-loss-harvesting (the full guide, free on the page, with the PDF behind the Kit form)
and /tax-loss-harvesting-download (noindex thank-you page).

Takes the site's head, nav, footer and scripts from the advice checklist pages, so these stay in step
with the rest of the site. The guide's wording comes from guide_body.html, the same file the PDF uses.
Run from the repo root:

    python3 _build/tax-loss-harvesting/build_pages.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
PDF = "/downloads/tlh-4e9b72c15a/tax-loss-harvesting-done-carefully.pdf"
SLUG = "tax-loss-harvesting"
URL = f"https://www.jordanwhitledge.com/{SLUG}"
TITLE = "Tax-loss harvesting, done carefully"
DESC = ("A free guide from Jordan M. Whitledge: what a tax loss is worth, the wash sale rule and the traps around it, "
        "and where harvesting fits with giving, estate, and retirement planning.")
BODY = (HERE / "guide_body.html").read_text()
assert not re.search("[\u2013\u2014]", BODY), "dash in guide_body.html"
WORDS = len(re.sub(r"<[^>]+>", " ", BODY).split())
MINUTES = round(WORDS / 230)


def swap(s, old, new):
    assert old in s, old[:80]
    return s.replace(old, new, 1)


def head_meta(s, title, url, image):
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE} | Jordan M. Whitledge">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:image" content="[^"]*">',
               f'<meta property="og:image" content="https://www.jordanwhitledge.com/images/{image}">\n'
               '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">', s, count=1)
    return s


STYLE = """  .tlh-get { margin:0 0 40px; padding:18px 22px; border-top:2px solid var(--navy); border-bottom:1px solid var(--warm-gray-2); background:#FBF8F2;
    display:flex; gap:18px; align-items:center; justify-content:space-between; flex-wrap:wrap; font-family:var(--body); }
  .tlh-get p { margin:0; font-size:0.98rem; line-height:1.5; color:var(--charcoal); max-width:30em; }
  .tlh-get a { font-weight:600; color:var(--gold-hover); text-decoration:none; white-space:nowrap; }
  .tlh-get a:hover { color:var(--navy); }
  .article-body table.guide-table { width:100%; border-collapse:collapse; margin:1em 0 1.4em; font-family:var(--body); font-size:0.95rem; font-variant-numeric:tabular-nums; }
  .article-body .guide-table th { text-align:left; font-weight:600; font-size:0.74rem; letter-spacing:0.08em; text-transform:uppercase; color:var(--slate); border-bottom:2px solid var(--navy); padding:0 10px 8px 0; vertical-align:bottom; }
  .article-body .guide-table td { border-bottom:1px solid var(--warm-gray-2); padding:9px 10px 9px 0; vertical-align:top; line-height:1.45; }
  .article-body .guide-table td:first-child { font-family:var(--heading); color:var(--navy); font-size:1.02rem; }
  .article-body .guide-table td + td { white-space:nowrap; }
  @media (max-width:600px) { .article-body .guide-table td + td { white-space:normal; } }
  .article-body h2#numbers { margin-top:2.4em; padding-top:1em; border-top:2px solid var(--navy); }
  .article-body .worth { margin:0 0 2.2em; padding:20px 22px 22px; background:var(--navy-deep); color:#fff; }
  .article-body .worth-head { font-family:var(--heading); font-size:1.2rem; color:#fff; margin:0 0 14px; }
  .article-body .worth ul { list-style:none; margin:0; padding:0; display:grid; grid-template-columns:repeat(2,1fr); gap:20px 28px; }
  .article-body .worth li { margin:0; padding:10px 0 0; border-top:1px solid #8C7A5A; }
  .article-body .worth b { display:block; font-family:var(--heading); font-weight:400; font-size:1.9rem; line-height:1.1; color:var(--gold-light); }
  .article-body .worth b i { font-size:1rem; }
  .article-body .worth span { display:block; margin-top:6px; font-size:0.92rem; line-height:1.45; color:#E9E3D8; }
  @media (max-width:480px) { .article-body .worth ul { grid-template-columns:1fr; } }
  .article-body .contents { margin:2em 0 2.2em; padding:18px 0 14px; border-top:2px solid var(--navy); border-bottom:1px solid var(--warm-gray-2); font-family:var(--body); }
  .article-body .contents-head { font-family:var(--heading); font-size:1.15rem; color:var(--navy); margin:0 0 8px; }
  .article-body .contents ol { list-style:none; margin:0; padding:0; counter-reset:c; columns:2; column-gap:32px; }
  .article-body .contents li { counter-increment:c; margin:0 0 6px; padding:0; font-size:0.95rem; line-height:1.4; break-inside:avoid; }
  .article-body .contents li::before { content:attr(data-n); display:inline-block; min-width:4.2em; font-style:italic; font-family:var(--heading); color:var(--gold-hover); }
  .article-body .contents a, .article-body .contents-foot a { color:var(--charcoal); text-decoration:none; }
  .article-body .contents a:hover { color:var(--gold-hover); text-decoration:underline; }
  .article-body .contents-foot { margin:8px 0 0; padding-top:8px; border-top:1px solid var(--warm-gray-2); font-size:0.95rem; }
  .article-body .formula { margin:1.2em 0 1.6em; padding:12px 16px; border:1px solid var(--navy); text-align:center; line-height:1.7; }
  .article-body .aside-note { margin:1.4em 0 1.8em; padding:14px 18px 15px; background:#ECE2CE; }
  .article-body .aside-note p { margin:0; font-size:0.97rem; }
  .article-body .aside-note .note-head { font-family:var(--heading); font-weight:600; font-size:1.02rem; color:var(--navy); margin-bottom:4px; }
  .article-body .practice { margin:1.6em 0 2em; padding:14px 0 15px; border-top:1px solid var(--gold); border-bottom:1px solid var(--gold); }
  .article-body .practice p { margin:0; font-style:italic; color:var(--navy); }
  .article-body .practice span { font-style:normal; font-weight:500; }
  .article-body .exhibit { margin:1.8em 0 2em; }
  .article-body .exhibit figcaption { font-family:var(--heading); font-size:1.15rem; line-height:1.35; color:var(--navy); margin-bottom:10px; }
  .article-body .exhibit figcaption span { display:block; font-family:var(--body); font-size:0.78rem; font-weight:600; color:var(--gold-hover); margin-bottom:2px; }
  .article-body .exhibit table { width:100%; border-collapse:collapse; font-family:var(--body); font-size:0.92rem; font-variant-numeric:tabular-nums; }
  .article-body .exhibit th { text-align:left; font-weight:600; font-size:0.78rem; color:var(--slate); border-bottom:2px solid var(--navy); padding:0 8px 6px 0; vertical-align:bottom; }
  .article-body .exhibit td { border-bottom:1px solid var(--warm-gray-2); padding:8px 8px 8px 0; vertical-align:top; line-height:1.4; }
  .article-body .exhibit th:not(:first-child), .article-body .exhibit td:not(:first-child) { text-align:right; white-space:nowrap; padding-right:0; padding-left:12px; }
  .article-body .exhibit .ex-note { font-family:var(--body); font-size:0.8rem; color:var(--slate); margin:8px 0 0; line-height:1.45; }
  .article-body .w-bar { display:flex; height:38px; font-family:var(--body); font-size:0.8rem; font-weight:600; text-align:center; line-height:38px; }
  .article-body .w-before, .article-body .w-after { flex:30; background:repeating-linear-gradient(135deg,rgba(27,42,74,.16) 0 4px,rgba(27,42,74,.06) 4px 9px); color:var(--navy); }
  .article-body .w-sale { flex:7; background:var(--navy); color:#fff; }
  .article-body .w-clear { flex:10; margin-left:5px; border:1.5px solid var(--gold); color:var(--gold-hover); line-height:35px; }
  .article-body .w-key { display:flex; justify-content:space-between; gap:16px; font-family:var(--body); font-size:0.8rem; color:var(--slate); margin-top:6px; line-height:1.4; }
  .article-body .w-key span:last-child { text-align:right; }
  @media (max-width:600px) { .article-body .contents ol { columns:1; } .article-body .w-sale { flex:10; } .article-body .w-bar { font-size:0.7rem; } .article-body .exhibit table { font-size:0.82rem; } }
  .tlh-pdf { display:grid; grid-template-columns:200px 1fr; gap:28px; align-items:center; text-align:left; max-width:600px; margin:0 auto 30px; }
  .tlh-pdf img { width:100%; height:auto; display:block; box-shadow:0 14px 36px rgba(0,0,0,0.35); }
  .tlh-pdf p { margin:0 !important; }
  @media (max-width:760px) { .tlh-pdf { grid-template-columns:1fr; } .tlh-pdf img { max-width:220px; margin:0 auto; } .article-body .guide-table { font-size:0.84rem; } }
"""

# ---------------- the guide page ----------------
base = (ROOT / "advice-checklist.html").read_text()
page = head_meta(base, "Tax-Loss Harvesting, Done Carefully | Jordan M. Whitledge", URL, "tax-loss-harvesting-social.jpg")
# drop the checklist's own page styles, keep the shared .lv-* ones the signup section uses
page = re.sub(r"  \.ac-pages[^\n]*\n", "", page)
page = re.sub(r"  @media \(max-width:760px\) \{ \.ac-pages[^\n]*\n", "", page)
page = swap(page, "</style>\n</head>", STYLE + "</style>\n</head>")

body = BODY.replace("<h2>The numbers for", '<h2 id="numbers">The numbers for', 1)
main = f"""<!-- ===================== TAX-LOSS HARVESTING GUIDE ===================== -->
<article class="article">
  <h1>Tax-loss harvesting, done carefully</h1>
  <p class="article-standfirst">What a loss is worth, the rules that can take it away, and where harvesting fits in a larger plan.</p>
  <div class="article-meta">By Jordan M. Whitledge <span class="sep">&middot;</span> Figures for the 2026 tax year <span class="sep">&middot;</span> {MINUTES} min read</div>
  <div class="article-rule"></div>

  <div class="tlh-get">
    <p>Prefer it on paper? The guide is also a twelve-page PDF, free for subscribers to The Whitledge Brief.</p>
    <a href="#get-the-guide">Get the PDF &rarr;</a>
  </div>

  <div class="article-body">
{body}  </div>

  <p class="article-disclaimer">This guide is for educational purposes only and reflects Jordan M. Whitledge&rsquo;s personal views. It is general information, not personalized tax, legal, or investment advice, and it is not a recommendation of any security or strategy. Tax rules change, and your situation is your own; consult a qualified tax professional before acting. Reading it does not create an advisory relationship.</p>
</article>

<section class="newsletter" id="newsletter">
  <div class="newsletter-inner" id="get-the-guide">
    <h2 class="reveal">Get the print-ready guide.</h2>
    <div class="tlh-pdf reveal">
      <img src="/images/tax-loss-harvesting-preview.jpg" width="1632" height="2112" alt="Page one of the guide, Tax-loss harvesting, done carefully, set in two columns under the letterhead." loading="lazy">
      <p>Subscribe to The Whitledge Brief and download the twelve-page PDF right away. One evidence-based email a month on investing, planning, and better financial decisions.</p>
    </div>
    <form action="https://app.kit.com/forms/9657065/subscriptions" class="seva-form formkit-form reveal" method="post" data-sv-form="9657065" data-uid="37705c2d1f" data-format="inline" data-version="5" data-options='{{"settings":{{"after_subscribe":{{"action":"redirect","success_message":"You\\u2019re subscribed. Your download is ready at JordanWhitledge.com/{SLUG}-download.","redirect_url":"https://www.jordanwhitledge.com/{SLUG}-download"}},"recaptcha":{{"enabled":false}}}},"version":"5"}}'>
      <ul class="formkit-alert formkit-alert-error" data-element="errors" data-group="alert"></ul>
      <div data-element="fields" data-stacked="true" class="seva-fields formkit-fields">
        <div class="formkit-field"><label class="kit-label" for="tlh-name">First name</label><input class="formkit-input" id="tlh-name" name="fields[first_name]" autocomplete="given-name" placeholder="First name" required type="text"></div>
        <div class="formkit-field"><label class="kit-label" for="tlh-email">Email</label><input class="formkit-input" id="tlh-email" name="email_address" autocomplete="email" placeholder="you@example.com" required type="email"></div>
        <button data-element="submit" class="formkit-submit"><div class="formkit-spinner"><div></div><div></div><div></div></div><span>Subscribe and get the guide</span></button>
      </div>
      <div class="formkit-powered-by-convertkit-container"><a href="https://kit.com/features/forms?utm_campaign=poweredby&amp;utm_content=form&amp;utm_medium=referral&amp;utm_source=dynamic" data-element="powered-by" class="formkit-powered-by-convertkit" target="_blank" rel="nofollow noopener">Built with Kit</a></div>
    </form>
    <p class="newsletter-note reveal">Already a subscriber? Enter your email anyway and you&rsquo;ll go straight to the download. Unsubscribe anytime.</p>
  </div>
</section>

"""
start = page.index("<!-- ===================== ADVICE CHECKLIST")
end = page.index("<!-- FOOTER -->")
page = page[:start] + main + page[end:]
assert "advice-checklist" not in page.split("<!-- FOOTER -->")[0].split("</head>")[1], "leftover checklist link above the footer"
assert page.count("<h1") == 1, "one h1 per page"
(ROOT / f"{SLUG}.html").write_text(page)

# ---------------- download page ----------------
dl = (ROOT / "advice-checklist-download.html").read_text()
dl = head_meta(dl, "Your guide | Jordan M. Whitledge", URL, "tax-loss-harvesting-social.jpg")
body_dl = f"""<!-- ===================== TAX-LOSS HARVESTING DOWNLOAD ===================== -->
<section class="lv-hero">
  <div class="container">
    <h1>Thank you for subscribing.</h1>
    <p>Here is your guide, as promised. The next issue of The Whitledge Brief will arrive in your inbox soon. If you don&rsquo;t see it, check your promotions or spam folder and confirm your subscription.</p>
    <div class="btns">
      <a href="{PDF}" class="btn-primary" download>Download the guide (PDF) &rarr;</a>
    </div>
    <p style="font-size:0.85rem; color:var(--slate); margin-top:12px;">PDF &middot; 12 pages &middot; prints on letter-size paper</p>
    <p style="margin-top:28px;">The rules in the guide are written to last. The figures on its last page are for the 2026 tax year and are updated each January.</p>
    <p style="margin-top:18px;"><a href="/{SLUG}">&larr; Back to the guide</a></p>
  </div>
</section>

"""
start = dl.index("<!-- ===================== ADVICE CHECKLIST DOWNLOAD")
end = dl.index("<!-- FOOTER -->")
dl = dl[:start] + body_dl + dl[end:]
assert "ac-7d41e2b9c3" not in dl and "checklist" not in dl.split("<!-- FOOTER -->")[0].split("</head>")[1].lower()
assert 'content="noindex, nofollow"' in dl
(ROOT / f"{SLUG}-download.html").write_text(dl)
print(f"wrote {SLUG}.html ({WORDS} words, {MINUTES} min) and {SLUG}-download.html")
