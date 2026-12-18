import os, re, glob, html
TR = '/home/user/RahmaOshba/GRC/PCI-DSS/Transcripts'
IDX = '/home/user/RahmaOshba/GRC/PCI-DSS/Notes/PCI_DSS_Recordings_Index.md'
EXCL = {'PCI_Recordings_RAW.txt', 'PCI_Recordings_Req4-7_Transcripts_Combined.txt'}
all_files = sorted(f for f in os.listdir(TR) if f.endswith('.txt') and f not in EXCL)
groups = []  # (title, [files])
cur = None
for line in open(IDX, encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('## '):
        cur = (re.sub(r'\s*\(\d+\)\s*$', '', line[3:]).strip(), [])
        groups.append(cur)
    elif line.startswith('- ') and cur is not None:
        m = re.match(r'- (\S+\.txt)', line)
        if m and m.group(1) not in EXCL:
            cur[1].append(m.group(1))
assigned = set(f for _, fs in groups for f in fs)
rest = [f for f in all_files if f not in assigned]
if rest:
    groups.append(('ملفات أخرى', rest))
missing = [f for f in all_files if f not in assigned and f not in rest]
chapters = []
seen = set()
for title, fs in groups:
    fs2 = [f for f in fs if os.path.exists(os.path.join(TR, f)) and f not in seen]
    for f in fs2: seen.add(f)
    if fs2: chapters.append((title, fs2))
print('groups', len(chapters), 'files', sum(len(f) for _, f in chapters), 'of', len(all_files))
sep = re.compile(r'^[=#\-]{5,}\s*$')
out = []
total_lines = 0
for title, fs in chapters:
    out.append(f'<h1 class="part">{html.escape(title)}</h1>')
    for f in fs:
        raw = open(os.path.join(TR, f), encoding='utf-8', errors='replace').read()
        lines = [l for l in raw.split('\n') if not sep.match(l.strip())]
        total_lines += len(lines)
        out.append(f'<h2 class="rec">{html.escape(f.replace("_RAW.txt","").replace(".txt",""))}</h2>')
        for l in lines:
            if l.strip():
                out.append(f'<p>{html.escape(l)}</p>')
            else:
                out.append('<p class="gap"></p>')
body = '\n'.join(out)
css = """
body{direction:rtl;font-family:'Segoe UI',Tahoma,Arial,sans-serif;font-size:13.5px;line-height:1.85;color:#1d2330;margin:0;padding:22px 26px;background:#fff}
h1.part{font-size:24px;color:#1f5fa8;border-bottom:2px solid #d9dee8;padding-bottom:6px;margin-top:0;page-break-before:always}
h2.rec{font-size:15px;color:#333;background:#f1f4f9;padding:6px 10px;border-right:4px solid #1f5fa8;margin:18px 0 8px;page-break-after:avoid}
p{margin:3px 0;text-align:justify}
p.gap{margin:6px 0}
.cover{text-align:center;margin-top:200px}
"""
cover = """<div class="cover"><h1 style="font-size:32px;color:#1f5fa8">PCI DSS — نصوص التسجيلات كاملة</h1>
<p style="font-size:15px">كل تسجيل بنصه الحرفي كما اتفرّغ، مرتب حسب الموضوع.</p>
<p style="font-size:12px;color:#666">ملاحظة: النص ده تفريغ آلي للتسجيلات (فيه أخطاء تفريغ وكلام مكرر). مفيش فيه أي اختصار. الحذف الوحيد اللي موجود هو العلامات اللي بين [ ] زي "[تم حذف...]" وهي موجودة في الملفات الأصلية.</p></div>"""
doc = f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{css}</style></head><body>{cover}{body}</body></html>'
open('/tmp/claude-0/pcifull/PCI_DSS_Full_Transcripts_Book.html','w',encoding='utf-8').write(doc)
print('lines', total_lines, 'html', len(doc))
print('chapters:', [t for t,_ in chapters])
