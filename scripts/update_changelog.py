#!/usr/bin/env python3
"""自动检测最新发行版之后、尚未发版的更新，生成 SVG/CSS 动画更新日志卡。

- GitHub Actions 里走 git：最新 tag 之后的提交（需 fetch-depth: 0 + fetch-tags）。
- 本地可用 --api 走 GitHub API：最新 Release 发布时间之后的提交。
- 过滤自动同步/合并/本脚本自己的提交；时间统一换算 Asia/Shanghai，含年月日时分。
- 生成 assets/changelog.svg，并把 README 里 <!-- changelog:start/end --> 之间
  的卡片引用更新为带内容哈希的地址（绕 GitHub 图片缓存）。内容没变则不改文件。
"""
import hashlib
import html
import json
import re
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "changelog.svg"
README_PATH = ROOT / "README.md"
REPO = "zjbenjamin/ttml-xiu-gai"
CST = timezone(timedelta(hours=8))
MAX_ROWS = 12
SKIP = re.compile(r"^(同步歌词仓库|更新日志自动更新|Merge\b|merge\b)")


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(CST)


def from_git():
    tag = subprocess.check_output(
        ["git", "describe", "--tags", "--abbrev=0"], cwd=ROOT, text=True
    ).strip()
    tag_date = subprocess.check_output(
        ["git", "log", "-1", "--format=%aI", tag], cwd=ROOT, text=True
    ).strip()
    out = subprocess.check_output(
        ["git", "log", f"{tag}..HEAD", "--format=%aI%x1f%s"],
        cwd=ROOT, text=True,
    )
    rows = []
    for line in out.splitlines():
        if "\x1f" not in line:
            continue
        date, msg = line.split("\x1f", 1)
        rows.append((parse_dt(date), msg.strip()))
    return tag, parse_dt(tag_date), rows


def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ttml-changelog"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def from_api():
    rel = api(f"https://api.github.com/repos/{REPO}/releases/latest")
    tag, published = rel["tag_name"], rel["published_at"]
    commits = api(
        f"https://api.github.com/repos/{REPO}/commits?per_page=100&since={published}"
    )
    rows = [
        (parse_dt(c["commit"]["author"]["date"]),
         c["commit"]["message"].split("\n")[0].strip())
        for c in commits
    ]
    return tag, parse_dt(published), rows


def esc(s):
    return html.escape(s, quote=True)


def build_svg(tag, tag_dt, rows):
    rows = [r for r in rows if r[1] and not SKIP.match(r[1])]
    rows.sort(key=lambda r: r[0], reverse=True)  # 最新在上
    total = len(rows)
    shown = rows[:MAX_ROWS]
    row_h = 56
    head_h = 132
    foot_h = 54 if total > MAX_ROWS else 34
    height = head_h + max(len(shown), 1) * row_h + foot_h
    w = 920
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" '
        f'viewBox="0 0 {w} {height}" role="img" aria-label="更新日志">',
        "<defs>",
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#ffffff"/>'
        '<stop offset="1" stop-color="#ffffff"/></linearGradient>',
        '<radialGradient id="glow" cx=".85" cy=".08" r=".6">'
        '<stop offset="0" stop-color="#fa2c55" stop-opacity=".45"/>'
        '<stop offset="1" stop-color="#fa2c55" stop-opacity="0"/></radialGradient>',
        "<style>"
        "text{font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif}"
        "@keyframes rise{from{opacity:0;transform:translateX(-14px)}to{opacity:1;transform:translateX(0)}}"
        "@keyframes dot{0%,100%{opacity:.45}50%{opacity:1}}"
        "@keyframes flow{to{stroke-dashoffset:-28}}"
        "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}"
        ".row{opacity:0;animation:rise .55s ease forwards}"
        ".dot{animation:dot 2.2s ease-in-out infinite}"
        ".line{stroke-dasharray:5 9;animation:flow 1.6s linear infinite}"
        ".live{animation:pulse 1.8s ease-in-out infinite}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}.row{opacity:1}}"
        "</style></defs>",
        f'<rect width="{w}" height="{height}" rx="28" fill="url(#bg)"/>',
        f'<rect width="{w}" height="{height}" rx="28" fill="url(#glow)"/>',
        f'<rect x="1" y="1" width="{w-2}" height="{height-2}" rx="27" fill="none" '
        'stroke="#ffb3c2" stroke-opacity=".45" stroke-width="1.6"/>',
        # 头部
        '<circle class="live" cx="52" cy="52" r="7" fill="#fa2c55"/>',
        '<text x="72" y="61" font-size="30" font-weight="800" fill="#1d1d1f">更新日志</text>',
        f'<text x="{w-44}" y="61" font-size="19" fill="#ff8fab" text-anchor="end" '
        f'font-weight="700">未发版 · {total} 项</text>',
        f'<text x="44" y="98" font-size="18" fill="#9b9ba4">自 {esc(tag)}'
        f'（{tag_dt:%Y-%m-%d %H:%M} 发布）以来，尚未打包进发行版的更新 · '
        "自动检测 · 时间为北京时间</text>",
        f'<line x1="44" y1="116" x2="{w-44}" y2="116" stroke="#ffffff" stroke-opacity=".14"/>',
    ]
    if not shown:
        parts.append(
            f'<text x="44" y="{head_h+36}" font-size="20" fill="#3a3a3c">'
            "暂无未发版更新，页面与最新发行版一致。</text>"
        )
    # 时间线
    if shown:
        y0 = head_h + 22
        y1 = head_h + (len(shown) - 1) * row_h + 22
        parts.append(
            f'<line class="line" x1="58" y1="{y0}" x2="58" y2="{y1}" '
            'stroke="#fa2c55" stroke-opacity=".55" stroke-width="2"/>'
        )
    for i, (dt, msg) in enumerate(shown):
        y = head_h + i * row_h
        delay = f"{i * 0.12:.2f}s"
        label = msg if len(msg) <= 36 else msg[:35] + "…"
        parts += [
            f'<g class="row" style="animation-delay:{delay}">',
            f'<circle class="dot" cx="58" cy="{y+22}" r="6" fill="#fa2c55" '
            f'style="animation-delay:{delay}"/>',
            f'<rect x="82" y="{y+2}" width="196" height="40" rx="20" fill="#ffffff" fill-opacity=".08"/>',
            f'<text x="180" y="{y+28}" font-size="17" fill="#fa2c55" text-anchor="middle" '
            f'font-family="ui-monospace,Menlo,monospace">{dt:%Y-%m-%d %H:%M}</text>',
            f'<text x="302" y="{y+29}" font-size="21" fill="#1d1d1f">{esc(label)}</text>',
            "</g>",
        ]
    if total > MAX_ROWS:
        parts.append(
            f'<text x="44" y="{height-20}" font-size="17" fill="#9b9ba4">'
            f"还有 {total - MAX_ROWS} 项更早的未发版更新，见仓库提交记录。</text>"
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n", total


def update_readme(svg_text, tag, total):
    digest = hashlib.sha256(svg_text.encode()).hexdigest()[:8]
    block = (
        "<!-- changelog:start -->\n"
        f'<p align="center"><img alt="更新日志：{esc(tag)} 之后未发版的更新" '
        f'src="assets/changelog.svg?v={digest}" width="920"></p>\n'
        "<!-- changelog:end -->"
    )
    text = README_PATH.read_text(encoding="utf-8")
    if "<!-- changelog:start -->" in text:
        new = re.sub(
            r"<!-- changelog:start -->.*?<!-- changelog:end -->",
            block, text, flags=re.S,
        )
    else:
        section = f"## 更新日志\n\n{block}\n\n"
        new = text.replace("## 联系", section + "## 联系", 1)
    if new != text:
        README_PATH.write_text(new, encoding="utf-8")
        return True
    return False


def main():
    tag, tag_dt, rows = from_api() if "--api" in sys.argv else from_git()
    svg, total = build_svg(tag, tag_dt, rows)
    changed = False
    if not SVG_PATH.exists() or SVG_PATH.read_text(encoding="utf-8") != svg:
        SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
        SVG_PATH.write_text(svg, encoding="utf-8")
        changed = True
    changed = update_readme(svg, tag, total) or changed
    print(f"tag={tag} unreleased={total} changed={changed}")


if __name__ == "__main__":
    main()
