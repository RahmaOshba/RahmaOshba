import os, re, markdown, glob, subprocess
BASE = '/home/user/RahmaOshba/GRC/PCI-DSS/Notes'
FULL = BASE + '/Full'
TR = '/home/user/RahmaOshba/GRC/PCI-DSS/Transcripts'
order = [
 (BASE + '/PCI_DSS_Summary_Part1_Req1.md', 'الجزء الأول: Requirement 1 والـ Segmentation والسبورات'),
 (FULL + '/R02_SecureConfig.md', 'Requirement 2 — الإعدادات الآمنة (Hardening)'),
 (FULL + '/R03_StoredData.md', 'Requirement 3 — حماية بيانات الكارت المخزنة'),
 (FULL + '/R04_Transmission.md', 'Requirement 4 — التشفير أثناء النقل'),
 (FULL + '/R05_Malware.md', 'Requirement 5 — الـ Malware'),
 (FULL + '/R06_SecureDev.md', 'Requirement 6 — التطوير الآمن والـ Patching'),
 (FULL + '/R07_LeastPrivilege.md', 'Requirement 7 — تقييد الوصول (Least Privilege)'),
 (FULL + '/R08_Identity.md', 'Requirement 8 — الهوية والمصادقة'),
 (FULL + '/R09_PhysicalAndPOI.md', 'Requirement 9 — الأمن الفيزيائي وأجهزة الـ POI'),
 (FULL + '/R10_Logging.md', 'Requirement 10 — الـ Logs والـ Monitoring'),
 (FULL + '/R11_Testing.md', 'Requirement 11 — الـ Scans والـ Pentests'),
 (FULL + '/R12_PoliciesAndAwareness.md', 'Requirement 12 — السياسات والتوعية والـ TPSP'),
 (FULL + '/OVERVIEW_5_to_12.md', 'ملخص عام: Requirements 5 لـ 12'),
 (FULL + '/S_Scoping.md', 'Scoping والـ Assessment (ROC والـ AOC والـ Sampling والـ Evidence)'),
 (FULL + '/T_3DS.md', '3-D Secure (التحقق الإلكتروني للدفع)'),
 (FULL + '/C_Card_ATM_HSM_PIN.md', 'الكروت والـ ATM والـ HSM والـ Core Banking'),
 (FULL + '/P_Processes.md', 'الـ 6 Processes: Production، Transaction، Settlement، Chargeback، Fraud، Dispute'),
]
parts = []
for path, title in order:
    txt = open(path, encoding='utf-8').read()
    # drop first H1 line (we add our own)
    txt = re.sub(r'^# .*\n', '', txt, count=1, flags=re.M)
    parts.append(f'\n\n<h1 class="sec">{title}</h1>\n\n' + txt)
body = ''.join(parts)
# coverage appendix
files = sorted(os.path.basename(p) for p in glob.glob(TR + '/*.txt'))
combined = {'PCI_Recordings_RAW.txt', 'PCI_Recordings_Req4-7_Transcripts_Combined.txt', 'PCI_Recordings_Req4-7_Transcripts_Combined.txt'}
rows = []
for f in files:
    if f in combined or 'Combined' in f or f == 'PCI_Recordings_RAW.txt':
        st = 'مكرر/مجمّع: محتواه موجود في التسجيلات الفردية'
    else:
        st = 'اتقرأ'
    rows.append(f'| {f} | {st} |')
appendix = '\n\n<h1 class="sec">ملحق: تغطية التسجيلات</h1>\n\n| الملف | الحالة |\n|---|---|\n' + '\n'.join(rows) + '\n'
body += appendix
html_body = markdown.markdown(body, extensions=['tables', 'sane_lists'])
css = """
:root{--ink:#1d2330;--muted:#5b6475;--line:#d9dee8;--acc:#1f5fa8;--warn:#b26a00;--bg:#ffffff}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--ink:#e8ecf3;--muted:#a7b0c0;--line:#2e3644;--acc:#7fb2f0;--warn:#ffb74d;--bg:#141821}}
:root[data-theme="dark"]{--ink:#e8ecf3;--muted:#a7b0c0;--line:#2e3644;--acc:#7fb2f0;--warn:#ffb74d;--bg:#141821}
body{background:var(--bg);color:var(--ink);font-family:'Segoe UI',Tahoma,Arial,sans-serif;direction:rtl;line-height:1.75;margin:0;padding:24px 28px;font-size:14.5px}
h1{font-size:22px;color:var(--acc);border-bottom:2px solid var(--line);padding-bottom:6px;margin-top:34px}
h1.sec{page-break-before:always;font-size:24px}
h2{font-size:17px;color:var(--acc);margin-top:22px}
h3{font-size:15px;margin-top:16px}
p,li{margin:4px 0}
ul,ol{padding-right:22px}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:13px}
th,td{border:1px solid var(--line);padding:6px 8px;text-align:right;vertical-align:top}
th{background:rgba(31,95,168,.08)}
code,pre{direction:ltr;text-align:left;font-family:Consolas,monospace;font-size:12px}
pre{background:rgba(127,127,127,.12);padding:10px;border-radius:6px;overflow:auto;white-space:pre}
blockquote{border-right:4px solid var(--warn);margin:8px 0;padding:4px 12px;color:var(--muted);background:rgba(178,106,0,.06)}
hr{border:0;border-top:1px dashed var(--line);margin:18px 0}
"""
doc = f"""<!doctype html><html lang="ar"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PCI DSS — الملخص الكامل</title><style>{css}</style></head><body>
<h1 style="page-break-before:auto;font-size:28px">PCI DSS v4.0.1 — ملخص كامل مبني على كل التسجيلات</h1>
<p>المصدر: تسجيلات المحاضر (حوالي 133 ملف)، والسبورات والشرايح، ونص PCI DSS v4.0.1 للتحقق من الأرقام.</p>
<p><b>الرموز:</b> ✅ = متراجع في نص الـ PDF. ⚠ = محتاج تأكيد، أو التفريغ فيه غلط محتمل، أو كلام من المحاضر أو من معرفة عامة مش من المعيار.</p>
<hr>
{html_body}
</body></html>"""
out_html = '/tmp/claude-0/pcifull/PCI_DSS_Complete_Summary.html'
open(out_html, 'w', encoding='utf-8').write(doc)
print('html bytes', len(doc))
