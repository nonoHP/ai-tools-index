"""世の中の道具索引（~/ai-config/資料庫/世の中の道具/）から、サイト用の data.json を作る。
状態「外す」の行と、外した配信者の動画は出さない。使い方：python build.py
data.json の形：{"更新日", "列": [...], "行": [[...], ...], "動画": {URL: [公開日, 配信者, タイトル, 再生数, 長さ, 要約, ジャンル]}}
"""
import csv, json, os, re, sys, datetime
sys.stdout.reconfigure(encoding='utf-8')

SRC = os.path.expanduser(r'~/ai-config/資料庫/世の中の道具')
HERE = os.path.dirname(os.path.abspath(__file__))
COLS = ['やりたいこと', '名前', '種類', '対象', '分野', 'URL', 'ひとこと', '出どころ', '出どころURL', '日付', '状態', 'ランク', 'ランクの理由', 'できること詳しく', '使い方', '活用アイデア']


def rows(name):
    with open(os.path.join(SRC, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))


idx = [r for r in rows('世の中の道具索引.csv') if r.get('状態') != '外す']
def links(text):
    """概要欄のリンク（2026-12-08 本人「概要欄を追加して」）。サイトは軽くしたいので全文は出さず、リンクだけ最大10件。"""
    out = []
    for u in re.findall(r'https?://[^\s<>"）」】]+', text or ''):
        u = u.rstrip('.,、。)]')
        if u not in out:
            out.append(u)
    return out[:10]


drop = {r['配信者'] for r in rows('配信者.csv') if r.get('状態') == '外す'}   # 外した配信者の動画は出さない
gpath = os.path.join(SRC, 'キャッシュ', '動画ジャンル.json')            # agy が決めたジャンル（ランク付け.py genre）
genres = json.load(open(gpath, encoding='utf-8')) if os.path.exists(gpath) else {}
vids = {r['URL']: [r['公開日'], r['配信者'], r['タイトル'], r['再生数'], r['長さ'], r['要約'], genres.get(r['URL'], ''), links(r.get('概要欄', ''))]
        for r in rows('動画.csv') if r.get('関係') != '×' and r['配信者'] not in drop}
wpath = os.path.join(SRC, 'キャッシュ', '週のまとめ.json')              # 週のまとめ.py が作る（新しい週が先）
weekly = json.load(open(wpath, encoding='utf-8')) if os.path.exists(wpath) else []
lpath = os.path.join(SRC, 'キャッシュ', 'LINE特典.json')               # LINE特典.py が作る（2026-12-08）
line_gifts = [dict(x, URL=u) for u, x in (json.load(open(lpath, encoding='utf-8')) if os.path.exists(lpath) else {}).items()
              if x.get('特典あり') and x.get('配信者') and x['配信者'] not in drop]
# 軽くするため、既定で出さないランクC（2026-12-15）は data_c.json に分け、画面でCを出すときだけ読む
rowsAll = [[r.get(c, '') for c in COLS] for r in idx]
rk = COLS.index('ランク')
# 同じ文字列が何度も出る列は辞書にして、行には番号だけ入れる（画面側で戻す）
DICT_COLS = ['種類', '対象', '分野', '出どころ', '出どころURL', '日付', '状態', 'ランク']
dicts = {}
for c in DICT_COLS:
    ci = COLS.index(c)
    vals = sorted({r[ci] for r in rowsAll})
    dicts[c] = vals
    m = {v: n for n, v in enumerate(vals)}
    for r in rowsAll:
        r[ci] = m[r[ci]]
rkv = dicts['ランク'].index('C') if 'C' in dicts['ランク'] else -1
rowsMain = [r for r in rowsAll if r[rk] != rkv]
rowsC = [r for r in rowsAll if r[rk] == rkv]
data = {'更新日': datetime.date.today().isoformat(), '列': COLS, '週のまとめ': weekly, 'LINE特典': line_gifts,
        '辞書': dicts, '行': rowsMain, 'C件数': len(rowsC), '動画': vids}
with open(os.path.join(HERE, 'data.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
with open(os.path.join(HERE, 'data_c.json'), 'w', encoding='utf-8') as f:
    json.dump({'更新日': data['更新日'], '列': COLS, '行': rowsC}, f, ensure_ascii=False, separators=(',', ':'))
print(f'data_c.json：{len(rowsC)}件（{os.path.getsize(os.path.join(HERE, "data_c.json")) // 1024}KB）')
print(f'data.json：索引 {len(rowsMain)}件（ほかにC {len(rowsC)}件）・動画 {len(vids)}本・週のまとめ {len(weekly)}週（{os.path.getsize(os.path.join(HERE, "data.json")) // 1024}KB）')
