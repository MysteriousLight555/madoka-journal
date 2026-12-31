# 追番手帐 — 把 Bangumi 导出的 CSV 编译成 data.js
# 用法：python3 build.py <csv路径> [输出目录]   （仓库内默认输出到 ../anime）
import csv, json, sys, datetime
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit("用法: python3 build.py <Bangumi导出.csv> [输出目录]")
CSV = Path(sys.argv[1])
OUT_DIR = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "anime"
GROUPS = {
    "在看": ["在看", "在读", "在玩"],
    "看过": ["看过", "读过", "玩过", "听过"],
    "想看": ["想看", "想读", "想玩"],
    "搁置": ["搁置"],
    "抛弃": ["抛弃"],
}

def to_int(s):
    s = (s or "").strip()
    return int(s) if s.isdigit() else 0

def to_float(s):
    try:
        return round(float((s or "").strip()), 1)
    except ValueError:
        return 0

rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
records = []
for r in rows:
    status = (r.get("状态") or "").strip()
    grp = next((g for g, ss in GROUPS.items() if status in ss), "看过")
    cn, jp = (r.get("中文") or "").strip(), (r.get("日文") or "").strip()
    title = cn or jp
    if not title:
        continue
    records.append({
        "id": to_int(r.get("ID")),
        "t": title,
        "j": jp if (cn and jp and jp != cn) else "",
        "y": (r.get("类型") or "").strip(),
        "s": status,
        "g": grp,
        "m": to_int(r.get("我的评价")),
        "e": to_int(r.get("话数")),
        "w": to_int(r.get("看到")),
        "d": (r.get("放送") or "").strip(),
        "dy": to_int((r.get("放送") or "")[:4]),
        "c": (r.get("我的简评") or "").strip(),
        "u": (r.get("网址") or "").strip(),
        "rk": to_int(r.get("排名")),
        "b": to_float(r.get("评分")),
        "tg": (r.get("标签") or "").split()[:8],
        "up": (r.get("更新时间") or "")[:10],
    })

data = {
    "generatedAt": datetime.date.today().isoformat(),
    "source": "Bangumi 收藏导出",
    "records": records,
}
OUT_DIR.mkdir(parents=True, exist_ok=True)
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
(OUT_DIR / "data.js").write_text("window.JOURNAL_DATA = " + blob + ";\n", encoding="utf-8")
tpl = Path(__file__).resolve().parent / "template.html"
if tpl.exists():  # 本地开发时同步刷新页面；仓库里 index.html 是静态维护的，跳过
    (OUT_DIR / "index.html").write_text(tpl.read_text(encoding="utf-8"), encoding="utf-8")
print(f"OK  records={len(records)}  data.js={(OUT_DIR/'data.js').stat().st_size/1024:.0f}KB  -> {OUT_DIR}")
