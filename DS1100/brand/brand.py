"""CS/DS 1100 course look: one source for the colors, mark, callouts and printed-sheet styles."""

NAVY, SKY, GOLD, GOLDT, INK, LINE = "#1f4e79", "#eef4fa", "#e0a63a", "#fdf3dc", "#1b1b1b", "#d9e0e8"
TAGLINE = "Plan it. Code it. Break it."

# kind: (label, strong color, tint). The label always appears, so color is never the only cue.
KINDS = {
    "predict": ("Predict", "#8a5a12", "#fdf3dc"),
    "note": ("Note", "#1f4e79", "#e8f0f9"),
    "howto": ("How to", "#1a6b66", "#e3f4f2"),
    "turn": ("Your turn", "#6b3a86", "#f3eaf8"),
    "break": ("Break it", "#a33a24", "#fcebe6"),
}

def callout(kind, title, body):
    """A callout for a notebook Markdown cell. Plain HTML, so no extension is needed."""
    label, c, t = KINDS[kind]
    head = title if kind == "note" else f"{label}: {title}"  # note boxes show the title alone
    return (f'<div style="background-color:{t}; border:1px solid {c}; border-left:8px solid {c}; '
            f'border-radius:6px; padding:10px 18px; margin:8px 0; width:auto; overflow-wrap:break-word; color:{INK};">\n\n'
            f'<span style="color:{c}; font-weight:bold; font-size:115%;">{head}</span>\n\n{body.strip()}\n\n</div>')

# Lecture notebook header: editable text on the left, the one shared picture on the right.
# It is a table because VS Code stretches every div to full width, which breaks side-by-side divs.
CREDIT = "Inspired by a cartoon by Aaron Bacall, CartoonStock CS225688"
COURSE = "CS/DS 1100: Applied Programming and Problem Solving with Python"
HEADER_BG = "#ece4f4"  # light lavender
ART = "caffeine-into-code.png"
ART_ALT = ("Drawing: a puzzled student pours coffee into a computer and thinks, "
           "So this class is really about turning caffeine into code? Nobody mentioned that!")

def header_cell(label, title, when):
    """First cell of a lecture notebook, e.g. header_cell("Class 1", "Thinking in steps", "Week 1, Monday, January 11, 2027")."""
    import base64, pathlib
    from nbformat.v4 import new_markdown_cell
    td = f"border:none; background-color:{HEADER_BG}; vertical-align:middle;"
    cell = new_markdown_cell(f"""<table width="100%" style="width:100%; max-width:960px; table-layout:fixed; margin:0; background-color:{HEADER_BG}; border:2px solid {NAVY};">
<tr style="background-color:{HEADER_BG};">
<td width="56%" style="{td} width:56%; text-align:left; padding:16px 8px 16px 28px;">

<span style="color:#6b4a10; font-size:16px;">{label}</span>

# <span style="color:{NAVY}; font-size:38px; line-height:1.3; border-bottom:5px solid {GOLD};">{title}</span>

<span style="color:{INK}; font-size:16px;">{COURSE}</span>

<span style="color:#4a4a4a; font-size:15px;">{when}</span>

</td>
<td width="44%" style="{td} width:44%; text-align:right; padding:12px 16px 8px 8px;">

![{ART_ALT}](attachment:{ART})

<span style="color:#4a4a4a; font-size:11px;">{CREDIT}</span>

</td>
</tr>
</table>""")
    png = (pathlib.Path(__file__).parent.parent / "images" / ART).read_bytes()
    cell["attachments"] = {ART: {"image/png": base64.b64encode(png).decode()}}
    return cell

# The mark: three stepped bars, like steps in a plan and indented lines of code.
BARS = [(0, 0, 60, GOLD), (18, 23, 60, "#ffffff"), (36, 46, 60, "#7fb2df")]
def mark_svg(size=40):
    r = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="14" rx="4" fill="{c}"/>' for x, y, w, c in BARS)
    return f'<svg width="{size}" viewBox="0 0 96 60" aria-hidden="true">{r}</svg>'

_K = "".join(f".{k}{{--c:{c};--t:{t}}}" for k, (_, c, t) in KINDS.items())
SHEET_CSS = f"""@page{{size:letter;margin:.5in .65in}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font:11pt/1.4 "Helvetica Neue",Arial,sans-serif;color:{INK};margin:0 auto;max-width:7.2in}}{_K}
.top{{display:flex;justify-content:space-between;align-items:center;background:{NAVY};color:#fff;border-bottom:5px solid {GOLD};border-radius:6px;padding:10px 16px}}
.top small{{color:#f2c76d;font-weight:600;font-size:9.5pt}}h1{{font-size:17pt;margin:1px 0}}.top .d{{color:#dbe7f3;font-size:10pt}}
h2{{font-size:12.5pt;margin:15px 0 5px;color:var(--c);display:flex;align-items:center;gap:8px}}
h2 b{{background:var(--c);color:#fff;border-radius:5px;min-width:24px;height:24px;display:grid;place-items:center}}
h2 i{{font:600 9pt "Helvetica Neue",Arial,sans-serif;margin-left:auto;background:var(--t);border:1px solid var(--c);border-radius:4px;padding:1px 8px}}
p{{margin:4px 0}}.name{{margin:12px 0 4px}}.ln{{display:inline-block;border-bottom:1px solid #555}}
table{{border-collapse:collapse;width:100%;margin:6px 0}}th,td{{border:1px solid var(--c,{NAVY});padding:5px 8px;text-align:left;vertical-align:top}}th{{background:var(--t,{SKY})}}
.w{{border-bottom:1px solid #777;height:28px}}.box{{border:1.5px solid var(--c,{NAVY});border-radius:5px;padding:6px 10px}}.box.fill{{background:var(--t)}}
pre{{font:10.5pt/1.5 Menlo,Consolas,monospace;margin:0}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.pb{{break-before:page}}
.k{{color:#b3202a;font-weight:600}}.call{{background:var(--t);border:1px solid var(--c);border-left:8px solid var(--c);border-radius:6px;padding:8px 14px;margin:9px 0}}.call>b:first-child{{color:var(--c)}}
ul,ol{{margin:4px 0;padding-left:1.4em}}tr,.box,.two,.call{{break-inside:avoid}}h2{{break-after:avoid}}"""

def sheet(title, body):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{SHEET_CSS}</style></head><body>{body}</body></html>'
def sheet_top(title, right):
    return f'<div class="top"><div><small>CS/DS 1100: Applied Programming and Problem Solving with Python | {TAGLINE}</small><h1>{title}</h1><span class="d">{right}</span></div>{mark_svg(58)}</div>'
def sheet_h(n, title, kind):
    return f'<h2 class="{kind}"><b>{n}</b>{title}<i>{KINDS[kind][0]}</i></h2>'
