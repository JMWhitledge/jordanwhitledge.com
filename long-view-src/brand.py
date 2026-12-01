"""Brand layer for The Long View, applied by build_poster.py to poster.html and social.html.

Matches the live site (styles.css): Newsreader and Source Sans 3, gold #B5823F, paper #F8F3EA; a quieter line palette, the gold rule under each section title, the
letterhead name and credentials from the site header, and the site address.
"""
# Letterhead credentials, as in the site header (index.html .nav-creds)
CRED = 'CFA<sup>®</sup>, CFP<sup>®</sup>, Adjunct Professor of Economics'


def apply(h, kind):
    def sub(old, new, all_=False):
        nonlocal h
        assert old in h, old
        h = h.replace(old, new) if all_ else h.replace(old, new, 1)

    # Brand tokens: match the live site (styles.css): Newsreader + Source Sans 3, gold #B5823F
    sub("--gold:#B5823F;--gold-light:#D6AF72;--charcoal:#46403A;--slate:#6B6459;--paper:#F8F3EA;",
        "--gold:#B5823F;--gold-light:#D6AF72;--gold-hover:#916835;--charcoal:#46403A;--slate:#6F675C;--paper:#F8F3EA;")

    # Quieter series palette, lighter rules and recession bands
    sub(".lv { --s-st:#1B2A4A; --s-bal:#B5823F; --s-bd:#0F8577; --s-bl:#8A5CC8; --s-inf:#B4472F; --lv-rule:rgba(70,64,58,0.14); --lv-band:rgba(70,64,58,0.075);",
        ".lv { --s-st:#1B2A4A; --s-bal:#B5823F; --s-bd:#4A7FA8; --s-bl:#9A9A9A; --s-inf:#A23B2A; --lv-rule:rgba(70,64,58,0.10); --lv-band:rgba(70,64,58,0.055);")
    sub(".pt-col{--lv-rule:rgba(70,64,58,0.14)}", ".pt-col{--lv-rule:rgba(70,64,58,0.10)}")
    sub("border-bottom:2px solid rgba(181,130,63,0.6)", "border-bottom:2px solid var(--gold)")

    # Treasury bills get a dotted line so they never rely on color alone
    sub("{ k: 'bl', name: 'Treasury bills', short: 'T-bills', c: 'var(--s-bl)', w: 2 }",
        "{ k: 'bl', name: 'Treasury bills', short: 'T-bills', c: 'var(--s-bl)', w: 2.2, dash: '0.5 4.5' }")
    sub("(s.dash ? ';border-top-style:dashed' : '')",
        "(s.dash ? ';border-top-style:' + (s.k === 'bl' ? 'dotted' : 'dashed') : '')", True)

    common = """h1,h2,h3,b{font-variant-numeric:lining-nums}
.pt-eyebrow{color:var(--gold)}
.lv-chart text{fill:var(--slate)}
"""
    if kind == 'poster':
        sub("rgba(70,64,58,0.14);padding-top:12px", "rgba(70,64,58,0.14);padding-top:12px")
        sub('style="background:rgba(70,64,58,0.16)"', 'style="background:rgba(70,64,58,0.12)"')
        sub("</style></head><body>", common + """.pt-top h1{font-size:50px;letter-spacing:-0.005em}
/* letterhead stack, set flush left like the site header; name sits on the headline's baseline, credentials on the subtitle's */
.pt-mark{text-align:left}
.pt-mark b{font-size:34px;line-height:1.1;white-space:nowrap}
.pt-mark .pt-cred{display:block;font-family:var(--heading);font-style:italic;font-size:19.5px;line-height:1.3;color:var(--gold-light);opacity:.9;margin-top:16.3px;white-space:nowrap}
.pt-cred sup{font-size:.55em;font-style:normal}
.pt-body h2{font-weight:400;font-size:26px}
.pt-body h2::after{content:'';display:block;width:36px;height:2px;background:var(--gold);margin:9px 0 2px}
.pt-sec{margin-top:26px;padding-top:20px}
.pt-sub{color:var(--charcoal)}
.pt-site{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid rgba(70,64,58,0.14);margin-top:12px;padding-top:12px}
.pt-site b{font-family:var(--heading);font-weight:400;font-size:17px;color:var(--navy)}
.pt-site span{font-size:14px;color:var(--gold-hover);letter-spacing:.04em}
</style></head><body>""")
        sub('<div class="pt-mark"><b>Jordan M. Whitledge</b><i></i><span>Common Sense Finance, Uncommon Wealth</span></div>',
            '<div class="pt-mark"><b>Jordan M. Whitledge</b><span class="pt-cred">' + CRED + '</span></div>')
        sub('</footer>\n<div class="pt-hide">',
            '  <div class="pt-site"><b>Jordan M. Whitledge</b><span>JordanWhitledge.com</span></div>\n</footer>\n<div class="pt-hide">')
    else:
        sub("</style></head><body>", common + """.sv-top .pt-eyebrow::after{content:'';display:block;width:36px;height:2px;background:var(--gold);margin-top:10px}
.sv-mid .pt-sub{color:var(--charcoal)}
.sv-top h1{font-size:36px;letter-spacing:-0.01em}
.sv-top p{font-size:18px}
.sv-brand{align-items:center}
.sv-brand b{line-height:1.1}
.sv-brand .cred{display:block;font-family:var(--heading);font-style:italic;font-size:14px;color:var(--gold-light);opacity:.9;margin-top:2px}
.sv-brand .cred sup{font-size:.55em;font-style:normal}
.sv-brand span.site{font-size:15px;color:var(--gold-light);letter-spacing:.04em}
</style></head><body>""")
        sub('<div class="sv-brand"><b>Jordan M. Whitledge</b><span>Common Sense Finance, Uncommon Wealth</span></div>',
            '<div class="sv-brand"><div><b>Jordan M. Whitledge</b><span class="cred">' + CRED + '</span></div><span class="site">JordanWhitledge.com</span></div>')
    return h
