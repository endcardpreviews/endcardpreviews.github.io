#!/usr/bin/env python3
"""Add click-anywhere comments + a "Review complete" button to an endcard qa_preview.html.

  python3 add_review.py <qa_preview.html> --brand wayfair --label "Wayfair holiday" [--date "Dec 15, 2026"] [--slug wayfair-holiday-ab12cd34]

Writes <slug>/index.html next to this script, ready to upload to
endcardpreviews.github.io/<slug>/. --brand must match a row on the "Clients" tab
of the "Endcard preview comments" Sheet (that row picks the ops channel + who gets tagged).
Re-running with the same --slug keeps the same link and the same comments.
"""
import argparse, datetime, json, os, re, secrets, string, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = [  # the preview engine's two spots the layer needs
    ('var c=el("div","card");c.style.width', 'var c=el("div","card");c.dataset.k=k;c.style.width'),
    ('renderTree();select("");\n', 'renderTree();select("");\nwindow.__PV={cards:CARDS,select:select};\n'),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('preview')
    ap.add_argument('--brand', required=True, help='key on the Clients tab, ie - prose, wayfair, musely')
    ap.add_argument('--label', required=True, help='batch name shown to reviewers + in Slack')
    ap.add_argument('--date', default=datetime.date.today().strftime('%b %-d, %Y'))
    ap.add_argument('--slug', help='reuse an existing link; default makes a new random one')
    a = ap.parse_args()

    src = open(a.preview, encoding='utf-8').read()
    if 'window.__PV=' in src:
        sys.exit('This file already has the review layer. Pass the original qa_preview.html.')
    for old, new in HOOKS:
        if src.count(old) != 1:
            sys.exit('Preview engine changed: could not find %r. Update HOOKS in add_review.py.' % old)
        src = src.replace(old, new)
    brand = a.brand.strip().lower()
    slug = a.slug or brand + '-' + ''.join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(8))
    if not re.fullmatch(r'[a-z0-9-]+', slug):
        sys.exit('Slug must be lowercase letters, digits and dashes.')
    batch = json.dumps({'brand': brand, 'label': a.label, 'date': a.date}, ensure_ascii=False).replace('<', '\\u003c')
    layer = open(os.path.join(HERE, 'review_layer.html'), encoding='utf-8').read().replace('__BATCH__', batch)
    i = src.rindex('</body>')
    src = src[:i] + layer + '\n' + src[i:]
    out = os.path.join(HERE, slug)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(src)
    print(os.path.join(out, 'index.html'))
    print('Link once uploaded: https://endcardpreviews.github.io/%s/' % slug)

if __name__ == '__main__':
    main()
