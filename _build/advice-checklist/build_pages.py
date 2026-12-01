"""Build /advice-checklist (gated landing page) and /advice-checklist-download (noindex thank-you page).

Takes the site's head, nav, footer and scripts from long-view.html and long-view-download.html,
so the two pages stay in step with the rest of the site. Run from the repo root:

    python3 _build/advice-checklist/build_pages.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
PDF = "/downloads/ac-7d41e2b9c3/where-good-advice-earns-its-keep.pdf"
TITLE = "Where good advice earns its keep"
DESC = ("A free two-page checklist from Jordan M. Whitledge: twenty questions to ask of any financial plan, "
        "built on Vanguard's research on where good advice adds value.")


def swap(s, old, new):
    assert old in s, old[:80]
    return s.replace(old, new, 1)


def head_meta(s, title, url):
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE} | Jordan M. Whitledge">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:image" content="[^"]*">',
               '<meta property="og:image" content="https://www.jordanwhitledge.com/images/advice-checklist-preview.jpg">', s, count=1)
    return s


# ---------------- landing page ----------------
lv = (ROOT / "long-view.html").read_text()
page = head_meta(lv, "Where Good Advice Earns Its Keep | Jordan M. Whitledge", "https://www.jordanwhitledge.com/advice-checklist")
page = swap(page, "  @media (max-width:760px) {",
            "  .ac-pages { display:grid; grid-template-columns:1fr 1fr; gap:28px; }\n"
            "  .ac-pages a.poster { display:block; border:1px solid rgba(70,64,58,0.14); box-shadow:0 18px 48px rgba(17,29,51,0.12); background:var(--white); }\n"
            "  .ac-pages img { display:block; width:100%; height:auto; }\n"
            "  @media (max-width:760px) { .ac-pages { grid-template-columns:1fr; gap:20px; } }\n"
            "  @media (max-width:760px) {")

main = f"""<!-- ===================== ADVICE CHECKLIST ===================== -->
<section class="lv-hero">
  <div class="container">
    <div class="section-label reveal">Free guide</div>
    <h1 class="reveal">Where good advice earns its keep</h1>
    <p class="reveal">A two-page checklist of twenty questions to ask of any financial plan, whether you work with an advisor or manage your own money. It is built on Vanguard's twenty-five years of research on what advice is worth, and it starts where that research finds the most value: behavior.</p>
    <div class="btns reveal">
      <a href="#get-the-checklist" class="btn-primary">Get the checklist (PDF) &rarr;</a>
    </div>
  </div>
</section>

<section class="lv-figure">
  <div class="container">
    <figure class="reveal">
      <div class="ac-pages">
        <a class="poster" href="#get-the-checklist" aria-label="Get the print-ready checklist"><img src="/images/advice-checklist-preview.jpg" width="1632" height="2112" alt="Page one of the checklist: an introduction to Vanguard's research on the value of advice, then questions on behavior, allocation, and cost."></a>
        <a class="poster" href="#get-the-checklist" aria-label="Get the print-ready checklist"><img src="/images/advice-checklist-page2.jpg" width="1632" height="2112" alt="Page two of the checklist: questions on rebalancing, taxes, retirement income, and decisions beyond the portfolio, with a guide to reading your results." loading="lazy"></a>
      </div>
      <figcaption>The print-ready checklist is free for subscribers to The Whitledge Brief.</figcaption>
    </figure>
  </div>
</section>

<section class="lv-read">
  <div class="container">
    <div class="section-label reveal">What's inside</div>
    <h2 class="section-title reveal" style="font-size:clamp(1.6rem,2.6vw,2.1rem);">Seven places a plan earns its keep.</h2>
    <div class="lv-points">
      <div class="reveal"><h4>Behavior.</h4><p>Goals tied to what you care about, a measured risk tolerance, the money history that shapes your reactions, and a plan for the hard days decided while you are calm. Vanguard finds this is the largest single source of value.</p></div>
      <div class="reveal"><h4>Allocation.</h4><p>A mix of stocks and bonds that reflects both your willingness to take risk and your capacity to bear it.</p></div>
      <div class="reveal"><h4>Cost.</h4><p>Your total annual cost in dollars, and the work you receive for each fee you pay.</p></div>
      <div class="reveal"><h4>Rebalancing.</h4><p>A written rule that brings the portfolio back to its mix, even when that means trimming what has done well.</p></div>
      <div class="reveal"><h4>Taxes.</h4><p>Which accounts hold which investments, and losses harvested when they appear.</p></div>
      <div class="reveal"><h4>Retirement income.</h4><p>The order you draw from your accounts, and a spending rule that bends when markets fall.</p></div>
      <div class="reveal"><h4>Beyond the portfolio.</h4><p>Social Security timing, estate documents, and beneficiary designations that agree with one another.</p></div>
    </div>
  </div>
</section>

<section class="newsletter" id="newsletter">
  <div class="newsletter-inner" id="get-the-checklist">
    <h2 class="reveal">Get the checklist.</h2>
    <p class="reveal">Subscribe to The Whitledge Brief and download the print-ready PDF right away. One evidence-based email a month on investing, planning, and better financial decisions.</p>
    <form action="https://app.kit.com/forms/9657065/subscriptions" class="seva-form formkit-form reveal" method="post" data-sv-form="9657065" data-uid="37705c2d1f" data-format="inline" data-version="5" data-options='{{"settings":{{"after_subscribe":{{"action":"redirect","success_message":"You\\u2019re subscribed. Your download is ready at JordanWhitledge.com/advice-checklist-download.","redirect_url":"https://www.jordanwhitledge.com/advice-checklist-download"}},"recaptcha":{{"enabled":false}}}},"version":"5"}}'>
      <ul class="formkit-alert formkit-alert-error" data-element="errors" data-group="alert"></ul>
      <div data-element="fields" data-stacked="true" class="seva-fields formkit-fields">
        <div class="formkit-field"><label class="kit-label" for="ac-name">First name</label><input class="formkit-input" id="ac-name" name="fields[first_name]" autocomplete="given-name" placeholder="First name" required type="text"></div>
        <div class="formkit-field"><label class="kit-label" for="ac-email">Email</label><input class="formkit-input" id="ac-email" name="email_address" autocomplete="email" placeholder="you@example.com" required type="email"></div>
        <button data-element="submit" class="formkit-submit"><div class="formkit-spinner"><div></div><div></div><div></div></div><span>Subscribe and get the checklist</span></button>
      </div>
      <div class="formkit-powered-by-convertkit-container"><a href="https://kit.com/features/forms?utm_campaign=poweredby&amp;utm_content=form&amp;utm_medium=referral&amp;utm_source=dynamic" data-element="powered-by" class="formkit-powered-by-convertkit" target="_blank" rel="nofollow noopener">Built with Kit</a></div>
    </form>
    <p class="newsletter-note reveal">Already a subscriber? Enter your email anyway and you&rsquo;ll go straight to the download. Unsubscribe anytime.</p>
  </div>
</section>

<section class="lv-fine">
  <div class="container">
    <p><strong>For educational purposes only.</strong> This checklist is not personalized investment, tax, or legal advice, and it is not a recommendation of any security or strategy. It reflects Jordan M. Whitledge's personal views. Jordan is not affiliated with Vanguard, PWL Capital, or the Rational Reminder podcast.</p>
    <p><strong>Sources.</strong> Vanguard, &ldquo;Putting a value on your value: Quantifying Vanguard Advisor&rsquo;s Alpha&rdquo; (2022 revision) and &ldquo;Celebrating Vanguard Advisor&rsquo;s Alpha: Clients and their advisors thriving together for 25 years&rdquo; (2025). Vanguard&rsquo;s figures are estimates drawn from its own assumptions and analysis. They vary by person and over time, they are not guaranteed, and individual results will differ. The distinction between willingness and capacity to take risk follows the CFA Institute&rsquo;s investment policy framework. The behavior lines draw on Charles Chaffin&rsquo;s work on the psychology of financial planning (<em>Rational Reminder</em>, episode 395, 2026).</p>
  </div>
</section>
"""
start = page.index("<!-- ===================== THE LONG VIEW")
end = page.index("<!-- FOOTER -->")
page = page[:start] + main + page[end:]
assert "Long View" not in page and "long-view" not in page, "leftover Long View text"
(ROOT / "advice-checklist.html").write_text(page)

# ---------------- download page ----------------
dl = (ROOT / "long-view-download.html").read_text()
dl = head_meta(dl, "Your checklist | Jordan M. Whitledge", "https://www.jordanwhitledge.com/advice-checklist")
body = f"""<!-- ===================== ADVICE CHECKLIST DOWNLOAD ===================== -->
<section class="lv-hero">
  <div class="container">
    <h1>Thank you for subscribing.</h1>
    <p>Here is your checklist, as promised. The next issue of The Whitledge Brief will arrive in your inbox soon. If you don&rsquo;t see it, check your promotions or spam folder and confirm your subscription.</p>
    <div class="btns">
      <a href="{PDF}" class="btn-primary" download>Download the checklist (PDF) &rarr;</a>
    </div>
    <p style="font-size:0.85rem; color:var(--slate); margin-top:12px;">PDF &middot; 2 pages &middot; prints on letter-size paper</p>
    <p style="margin-top:28px;">Print it, fill it in with a pen, and bring it to your next conversation about your plan, whether that is with an advisor or at the kitchen table.</p>
    <p style="margin-top:18px;"><a href="/advice-checklist">&larr; Back to the checklist page</a></p>
  </div>
</section>

"""
start = dl.index("<!-- ===================== LONG VIEW DOWNLOAD")
end = dl.index("<!-- FOOTER -->")
dl = dl[:start] + body + dl[end:]
assert "Long View" not in dl and "lv-5a6c" not in dl, "leftover Long View text"
assert 'content="noindex, nofollow"' in dl
(ROOT / "advice-checklist-download.html").write_text(dl)
print("wrote advice-checklist.html and advice-checklist-download.html")
