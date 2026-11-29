"""Make the brand-aligned poster (poster_brand.html) from poster.html.

Run after build_poster.py. Swaps in the site's brand system: Playfair Display
and DM Sans, brand gold and warm gray, a quieter line palette, the gold rule
under each section title, the credential line, and the site address.
"""
import os
S = os.path.dirname(os.path.abspath(__file__))
h = open(S + '/poster.html').read()

def sub(old, new, count=1):
    global h
    assert h.count(old) >= 1, old
    h = h.replace(old, new) if count == 0 else h.replace(old, new, count)

# Fonts
sub('family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Source+Sans+3:wght@400;500;600',
    'family=Playfair+Display:wght@400;500&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600')
sub("--gold:#B5823F;--gold-light:#D6AF72;--charcoal:#46403A;--slate:#6B6459;--paper:#F8F3EA;\n--heading:'Newsreader',Georgia,serif;--essay:'Newsreader',Georgia,serif;--body:'Source Sans 3',sans-serif;",
    "--gold:#C5A55A;--gold-light:#E8D5A3;--gold-hover:#B8943D;--charcoal:#2D2D2D;--slate:#6B6B6B;--paper:#F5F3EF;\n--heading:'Playfair Display',Georgia,serif;--essay:'Playfair Display',Georgia,serif;--body:'DM Sans',sans-serif;")

# Quieter series palette, lighter rules and recession bands
sub(".lv { --s-st:#1B2A4A; --s-bal:#B5823F; --s-bd:#0F8577; --s-bl:#8A5CC8; --s-inf:#B4472F; --lv-rule:rgba(70,64,58,0.14); --lv-band:rgba(70,64,58,0.075);",
    ".lv { --s-st:#1B2A4A; --s-bal:#B8943D; --s-bd:#4A7FA8; --s-bl:#A08C6E; --s-inf:#A23B2A; --lv-rule:rgba(45,45,45,0.09); --lv-band:rgba(45,45,45,0.05);")
sub(".pt-col{--lv-rule:rgba(70,64,58,0.14)}", ".pt-col{--lv-rule:rgba(45,45,45,0.09)}")
sub("border-bottom:2px solid rgba(181,130,63,0.6)", "border-bottom:2px solid var(--gold)")
sub("rgba(70,64,58,0.14);padding-top:12px", "rgba(45,45,45,0.12);padding-top:12px")
sub('style="background:rgba(70,64,58,0.16)"', 'style="background:rgba(45,45,45,0.10)"')

# Treasury bills get a dotted line so they never rely on color alone
sub("{ k: 'bl', name: 'Treasury bills', short: 'T-bills', c: 'var(--s-bl)', w: 2 }",
    "{ k: 'bl', name: 'Treasury bills', short: 'T-bills', c: 'var(--s-bl)', w: 2.2, dash: '0.5 4.5' }")
sub("(s.dash ? ';border-top-style:dashed' : '')", "(s.dash ? ';border-top-style:' + (s.k === 'bl' ? 'dotted' : 'dashed') : '')", 0)

# Type, spacing, and the gold rule under every section title
sub("</style></head><body>", """.pt-top h1{font-size:50px;letter-spacing:-0.005em}
h1,h2,h3,.pt-mark b,.pt-site b{font-variant-numeric:lining-nums}
.pt-eyebrow{color:var(--gold)}
.pt-mark b{font-size:30px}
.pt-mark i{background:var(--gold)}
.pt-cred{display:block;font-size:13.5px;letter-spacing:.08em;color:var(--gold-light);margin-top:7px}
.pt-body h2{font-weight:400;font-size:26px}
.pt-body h2::after{content:'';display:block;width:36px;height:2px;background:var(--gold);margin:9px 0 2px}
.pt-sec{margin-top:26px;padding-top:20px}
.pt-sub{color:var(--charcoal)}
.lv-chart text{fill:var(--slate)}
.pt-site{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid rgba(45,45,45,0.12);margin-top:12px;padding-top:12px}
.pt-site b{font-family:var(--heading);font-weight:400;font-size:17px;color:var(--navy)}
.pt-site span{font-size:14px;color:var(--gold-hover);letter-spacing:.04em}
</style></head><body>""")
sub('<span>Common Sense Finance, Uncommon Wealth</span></div>',
    '<span>Common Sense Finance, Uncommon Wealth</span><span class="pt-cred">CFA® · CFP® · MBA · Adjunct Professor of Economics</span></div>')
sub('</footer>\n<div class="pt-hide">',
    '  <div class="pt-site"><b>Jordan M. Whitledge</b><span>jordanwhitledge.com</span></div>\n</footer>\n<div class="pt-hide">')

open(S + '/poster_brand.html', 'w').write(h)
print('ok', len(h))
