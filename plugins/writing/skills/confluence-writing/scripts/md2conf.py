"""Convert a markdown page draft into Confluence HTML: TOC macro, sized table columns.

Usage: python3 -I md2conf.py page.md > page.html  (column widths are printed to stderr)
"""
import html, json, re, sys

src = open(sys.argv[1]).read().splitlines()

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t

def plain_len(t):
    return len(re.sub(r"[`*]", "", t))

def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def table(rows):
    head, body = rows[0], rows[2:]
    n = len(head)
    allrows = [head] + body
    weights = []
    for i in range(n):
        lens = [plain_len(r[i]) for r in allrows if i < len(r)]
        mean = sum(lens) / len(lens)
        weights.append(max(mean, 0.45 * max(lens), 4))
    wide = False  # default width reads better; widen by hand only if a table truly needs it
    total = 760
    floors = []
    for i in range(n):
        col = [r[i] for r in allrows if i < len(r)]
        longest_word = max((len(w) for c in col for w in re.sub(r"[`*]", "", c).split()), default=0)
        empty = all(not c for c in col[1:])
        floors.append(160 if empty else max(90, 8 * longest_word + 24, 8 * plain_len(head[i]) * 0.7))
    raw = [w / sum(weights) * total for w in weights]
    widths = [max(f, w) for f, w in zip(floors, raw)]
    for _ in range(5):  # shrink only the columns above their floor to fit the total
        extra = sum(widths) - total
        flex = [i for i in range(n) if widths[i] > floors[i]]
        if extra <= 0 or not flex: break
        pool = sum(widths[i] - floors[i] for i in flex)
        widths = [max(floors[i], widths[i] - extra * (widths[i] - floors[i]) / pool) if i in flex else widths[i] for i in range(n)]
    widths = [round(w) for w in widths]
    if n >= 3 and not head[0]:  # row-label table comparing items side by side: equal item columns
        rest = (total - widths[0]) // (n - 1)
        widths = [widths[0]] + [rest] * (n - 1)
    layout = ' data-layout="wide"' if wide else ""
    print(("wide " if wide else "") + " / ".join(f"{h or '(blank)'}: {w}" for h, w in zip(head, widths)), file=sys.stderr)
    out = [f"<table{layout}>"]
    out.append("<thead><tr>" + "".join(
        f'<th data-colwidth="{w}"><p>{inline(c)}</p></th>' for c, w in zip(head, widths)) + "</tr></thead><tbody>")
    for r in body:
        r = r + [""] * (n - len(r))
        out.append("<tr>" + "".join(
            f'<td data-colwidth="{w}"><p>{inline(c)}</p></td>' for c, w in zip(r, widths)) + "</tr>")
    out.append("</tbody></table>")
    return "".join(out)

TOC = ('<div data-type="extension" data-extension-key="toc" '
       'data-extension-type="com.atlassian.confluence.macro.core" '
       "data-parameters='" + json.dumps({"macroParams": {"maxLevel": {"value": "2"}, "minLevel": {"value": "2"}},
                                         "macroMetadata": {"schemaVersion": {"value": "1"}, "title": "Table of Contents"}})
       + "'></div>")

out, i = [], 0
while i < len(src):
    line = src[i]
    if line.startswith("# "):          # page title is the Confluence title
        i += 1; continue
    if line.strip() == "## Contents":  # replace the hand-written list with the macro
        i += 1
        while i < len(src) and (not src[i].strip() or re.match(r"\d+\. ", src[i])):
            i += 1
        out.append(TOC); continue
    if line.startswith("## "):
        out.append(f"<h2>{inline(line[3:])}</h2>"); i += 1; continue
    if line.startswith("|"):
        rows = []
        while i < len(src) and src[i].startswith("|"):
            rows.append(cells(src[i])); i += 1
        out.append(table(rows)); continue
    if line.startswith("- "):
        items = []
        while i < len(src) and src[i].startswith("- "):
            items.append(f"<li><p>{inline(src[i][2:])}</p></li>"); i += 1
        out.append("<ul>" + "".join(items) + "</ul>"); continue
    if re.match(r"\d+\. ", line):
        items = []
        while i < len(src) and re.match(r"\d+\. ", src[i]):
            items.append(f"<li><p>{inline(re.sub(r'^\d+\. ', '', src[i]))}</p></li>"); i += 1
        out.append('<ol start="1">' + "".join(items) + "</ol>"); continue
    if line.strip():
        out.append(f"<p>{inline(line)}</p>")
    i += 1

print("\n".join(out))
