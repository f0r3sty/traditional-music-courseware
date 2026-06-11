#!/usr/bin/env python3
"""中国传统音乐 HTML 课件生成器

根据设计规范自动生成完整的课件 HTML 文件。
用法:
  python3 generate.py --title "槐花几时开" --subtitle "四川宜宾神歌" \\
    --color gold --theme 蜀羽体系 \\
    --author "演唱: ×××" --mode "D羽五声调式" --duration "~50s" \\
    --output ./huahuajishikai.html
"""

import argparse
import os
import html as html_mod

# ============================================================
# 主题色方案
# ============================================================

THEMES = {
    # 黄土/大地系 — 信天游、爬山调
    "earth": {
        "primary": "#d4a574", "primary_dim": "#a0784c",
        "secondary": "#8b6914", "bg": "#1a1410",
        "section_bg": "#2a2018", "accent": "#e8c49a",
        "chart_bg": "rgba(212,165,116,0.2)", "chart_border": "rgba(212,165,116,0.8)",
        "name": "黄土系",
    },
    # 绿色系 — 爬山调·行路声景
    "green": {
        "primary": "#7ec8a0", "primary_dim": "#4a9a6e",
        "secondary": "#3d7a5a", "bg": "#0e1a14",
        "section_bg": "#162a20", "accent": "#a8e0c0",
        "chart_bg": "rgba(126,200,160,0.2)", "chart_border": "rgba(126,200,160,0.8)",
        "name": "绿色系",
    },
    # 粉色系 — 开花调
    "pink": {
        "primary": "#e8a0b0", "primary_dim": "#c07080",
        "secondary": "#a05060", "bg": "#1a0e12",
        "section_bg": "#2a1820", "accent": "#f0c0d0",
        "chart_bg": "rgba(232,160,176,0.2)", "chart_border": "rgba(232,160,176,0.8)",
        "name": "粉色系",
    },
    # 灰蓝系 — 孟姜女
    "grayblue": {
        "primary": "#8a9aa8", "primary_dim": "#5a6a78",
        "secondary": "#4a5a68", "bg": "#12161a",
        "section_bg": "#1c2228", "accent": "#b0c0d0",
        "chart_bg": "rgba(138,154,168,0.2)", "chart_border": "rgba(138,154,168,0.8)",
        "name": "灰蓝色系",
    },
    # 翠绿系 — 茉莉花
    "jade": {
        "primary": "#6abf8a", "primary_dim": "#3a8a5e",
        "secondary": "#2a6a4e", "bg": "#0e1612",
        "section_bg": "#16261e", "accent": "#90d8b0",
        "chart_bg": "rgba(106,191,138,0.2)", "chart_border": "rgba(106,191,138,0.8)",
        "name": "翠绿系",
    },
    # 青绿水墨系 — 无锡景
    "cyan": {
        "primary": "#6ab0c0", "primary_dim": "#3a8090",
        "secondary": "#2a6070", "bg": "#0e1418",
        "section_bg": "#162228", "accent": "#90d0e0",
        "chart_bg": "rgba(106,176,192,0.2)", "chart_border": "rgba(106,176,192,0.8)",
        "name": "青绿水墨系",
    },
    # 深蓝靛系 — 小河淌水
    "indigo": {
        "primary": "#5a7ab8", "primary_dim": "#3a4a88",
        "secondary": "#2a3a68", "bg": "#0e101c",
        "section_bg": "#161c2e", "accent": "#80a0d8",
        "chart_bg": "rgba(90,122,184,0.2)", "chart_border": "rgba(90,122,184,0.8)",
        "name": "深蓝靛系",
    },
    # 暗红系 — 绣荷包
    "crimson": {
        "primary": "#c06060", "primary_dim": "#903a3a",
        "secondary": "#702a2a", "bg": "#1a0e0e",
        "section_bg": "#2a1818", "accent": "#e08080",
        "chart_bg": "rgba(192,96,96,0.2)", "chart_border": "rgba(192,96,96,0.8)",
        "name": "暗红系",
    },
    # 紫色系 — 摘葡萄
    "purple": {
        "primary": "#a070c0", "primary_dim": "#704090",
        "secondary": "#503070", "bg": "#140e1a",
        "section_bg": "#20182a", "accent": "#c090e0",
        "chart_bg": "rgba(160,112,192,0.2)", "chart_border": "rgba(160,112,192,0.8)",
        "name": "紫色系",
    },
    # 金黄色系 — 槐花几时开/蜀羽
    "gold": {
        "primary": "#d4a030", "primary_dim": "#a07810",
        "secondary": "#806010", "bg": "#1a1408",
        "section_bg": "#2a2010", "accent": "#e8c060",
        "chart_bg": "rgba(212,160,48,0.2)", "chart_border": "rgba(212,160,48,0.8)",
        "name": "金黄色系",
    },
    # 银蓝系 — 童谣
    "silverblue": {
        "primary": "#7a8ca0", "primary_dim": "#4a5c70",
        "secondary": "#3a4c60", "bg": "#0e1218",
        "section_bg": "#181e28", "accent": "#a0b0c8",
        "chart_bg": "rgba(122,140,160,0.2)", "chart_border": "rgba(122,140,160,0.8)",
        "name": "银蓝系",
    },
    # 草绿系 — 水牛儿/北方童谣
    "grass": {
        "primary": "#70a050", "primary_dim": "#407030",
        "secondary": "#306020", "bg": "#0e1410",
        "section_bg": "#182218", "accent": "#90c070",
        "chart_bg": "rgba(112,160,80,0.2)", "chart_border": "rgba(112,160,80,0.8)",
        "name": "草绿系",
    },
    # 暖橙系 — 回娘家/东北风
    "orange": {
        "primary": "#d08040", "primary_dim": "#a05820",
        "secondary": "#804818", "bg": "#1a1008",
        "section_bg": "#2a1c10", "accent": "#e8a060",
        "chart_bg": "rgba(208,128,64,0.2)", "chart_border": "rgba(208,128,64,0.8)",
        "name": "暖橙系",
    },
    # 赤陶系 — 河北茉莉花
    "terracotta": {
        "primary": "#c07050", "primary_dim": "#90482a",
        "secondary": "#70381a", "bg": "#18100c",
        "section_bg": "#261a14", "accent": "#e09070",
        "chart_bg": "rgba(192,112,80,0.2)", "chart_border": "rgba(192,112,80,0.8)",
        "name": "赤陶系",
    },
    # 暗紫系 — 月牙五更
    "darkpurple": {
        "primary": "#805090", "primary_dim": "#503060",
        "secondary": "#402050", "bg": "#120e16",
        "section_bg": "#1e1626", "accent": "#a070b0",
        "chart_bg": "rgba(128,80,144,0.2)", "chart_border": "rgba(128,80,144,0.8)",
        "name": "暗紫系",
    },
}


def get_charts_js(chart_count, theme):
    """Generate Chart.js configuration blocks."""
    t = THEMES[theme]

    charts = []
    chart_types = [
        ("radar", "各学科视角权重"),
        ("bar", "历史分期与代表版本"),
        ("line", "旋律音高走势"),
        ("doughnut", "结构比例分布"),
        ("bar", "调式音级分布"),
        ("radar", "对比曲目特征"),
        ("line", "润腔密度变化"),
    ]

    for i in range(min(chart_count, len(chart_types))):
        ctype, ctitle = chart_types[i]
        chart_id = f"chart{i+1}"

        if ctype == "radar":
            charts.append(f"""    const ctx{i+1} = document.getElementById('{chart_id}');
    if (ctx{i+1}) {{
        new Chart(ctx{i+1}, {{
            type: 'radar',
            data: {{
                labels: ['Overview', 'History', 'Ethnomusicology', 'Anthropology'],
                datasets: [{{
                    label: '指标分布',
                    data: [0, 0, 0, 0],
                    backgroundColor: '{t["chart_bg"]}',
                    borderColor: '{t["chart_border"]}',
                    pointBackgroundColor: '{t["primary"]}',
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ labels: {{ color: '#ccc' }} }} }},
                scales: {{ r: {{ grid: {{ color: '#333' }}, angleLines: {{ color: '#333' }}, pointLabels: {{ color: '#aaa' }} }} }}
            }}
        }});
    }}""")

        elif ctype == "bar":
            charts.append(f"""    const ctx{i+1} = document.getElementById('{chart_id}');
    if (ctx{i+1}) {{
        new Chart(ctx{i+1}, {{
            type: 'bar',
            data: {{
                labels: ['时期一', '时期二', '时期三', '时期四', '时期五'],
                datasets: [{{
                    label: '指标',
                    data: [0, 0, 0, 0, 0],
                    backgroundColor: '{t["chart_bg"]}',
                    borderColor: '{t["chart_border"]}',
                    borderWidth: 1
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ labels: {{ color: '#ccc' }} }} }},
                scales: {{ x: {{ ticks: {{ color: '#aaa' }}, grid: {{ color: '#333' }} }}, y: {{ ticks: {{ color: '#aaa' }}, grid: {{ color: '#333' }} }} }}
            }}
        }});
    }}""")

        elif ctype == "line":
            charts.append(f"""    const ctx{i+1} = document.getElementById('{chart_id}');
    if (ctx{i+1}) {{
        new Chart(ctx{i+1}, {{
            type: 'line',
            data: {{
                labels: ['起', '承', '转', '合'],
                datasets: [{{
                    label: '旋律走向',
                    data: [0, 0, 0, 0],
                    borderColor: '{t["primary"]}',
                    backgroundColor: '{t["chart_bg"]}',
                    tension: 0.3
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ labels: {{ color: '#ccc' }} }} }},
                scales: {{ x: {{ ticks: {{ color: '#aaa' }}, grid: {{ color: '#333' }} }}, y: {{ ticks: {{ color: '#aaa' }}, grid: {{ color: '#333' }} }} }}
            }}
        }});
    }}""")

        elif ctype == "doughnut":
            charts.append(f"""    const ctx{i+1} = document.getElementById('{chart_id}');
    if (ctx{i+1}) {{
        new Chart(ctx{i+1}, {{
            type: 'doughnut',
            data: {{
                labels: ['类别A', '类别B', '类别C', '类别D'],
                datasets: [{{
                    data: [25, 25, 25, 25],
                    backgroundColor: ['{t["primary"]}', '{t["primary_dim"]}', '{t["secondary"]}', '#555'],
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ labels: {{ color: '#ccc' }} }} }}
            }}
        }});
    }}""")

    return "\n\n".join(charts)


def generate_html(args):
    """Generate the complete HTML file."""
    t = THEMES.get(args.color, THEMES["earth"])

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_mod.escape(args.title)} · {html_mod.escape(args.subtitle) if args.subtitle else "中国传统音乐"}</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ background: {t["bg"]}; color: #e0e0e0; font-family: "Noto Sans SC", "PingFang SC", system-ui, sans-serif; min-height: 100vh; }}
:root {{ --primary: {t["primary"]}; --primary-dim: {t["primary_dim"]}; --secondary: {t["secondary"]}; --section-bg: {t["section_bg"]}; --accent: {t["accent"]}; }}

/* === Header === */
header {{ text-align: center; padding: 60px 20px 40px; position: relative; overflow: hidden; }}
header::before {{ content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: radial-gradient(circle at center, {t["primary"]}08 0%, transparent 70%); }}
header h1 {{ font-size: 2.8em; color: var(--accent); letter-spacing: 4px; position: relative; }}
header .subtitle {{ font-size: 1.1em; color: var(--primary); margin-top: 8px; letter-spacing: 2px; position: relative; }}
header .meta {{ margin-top: 20px; font-size: 0.85em; color: #999; display: flex; justify-content: center; gap: 24px; flex-wrap: wrap; position: relative; }}
header .meta span {{ padding: 4px 12px; border: 1px solid #333; border-radius: 4px; }}

/* === Separator === */
.separator {{ height: 2px; background: linear-gradient(90deg, transparent, var(--primary)30, var(--primary), var(--primary)30, transparent); margin: 0 10%; }}

/* === Section === */
section {{ max-width: 1000px; margin: 40px auto; padding: 0 20px; }}

/* === Collapsible Cards === */
.card {{ background: var(--section-bg); border: 1px solid #333; border-radius: 12px; margin-bottom: 20px; overflow: hidden; transition: border-color 0.3s; }}
.card:hover {{ border-color: var(--primary)50; }}
.card-header {{ padding: 18px 24px; cursor: pointer; display: flex; justify-content: space-between; align-items: center; user-select: none; }}
.card-header:hover {{ background: rgba(255,255,255,0.03); }}
.card-header h3 {{ font-size: 1.1em; color: var(--primary); }}
.card-header .badge {{ font-size: 0.7em; padding: 2px 10px; border-radius: 10px; background: var(--primary)20; color: var(--primary); border: 1px solid var(--primary)30; }}
.card-header .toggle {{ font-size: 1.2em; color: #666; transition: transform 0.3s; }}
.card.active .card-header .toggle {{ transform: rotate(180deg); }}
.card-body {{ padding: 0 24px; max-height: 0; overflow: hidden; transition: max-height 0.4s ease, padding 0.3s; }}
.card.active .card-body {{ padding: 0 24px 24px; max-height: 2000px; }}

/* === Chart Grid === */
.chart-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 20px; margin-top: 30px; }}
.chart-box {{ background: rgba(0,0,0,0.3); border-radius: 8px; padding: 16px; border: 1px solid #2a2a3e; }}
.chart-box h4 {{ color: var(--primary); font-size: 0.9em; margin-bottom: 12px; text-align: center; }}
.chart-container {{ position: relative; height: 260px; }}

/* === Footer === */
footer {{ text-align: center; padding: 40px; color: #555; font-size: 0.8em; }}
</style>
</head>
<body>

<header>
  <h1>{html_mod.escape(args.title)}</h1>
  <div class="subtitle">{html_mod.escape(args.subtitle) if args.subtitle else ""}</div>
  <div class="meta">
    {f'<span>🎤 {html_mod.escape(args.author)}</span>' if args.author else ''}
    {f'<span>🎵 {html_mod.escape(args.mode)}</span>' if args.mode else ''}
    {f'<span>⏱ {html_mod.escape(args.duration)}</span>' if args.duration else ''}
    {f'<span>🎨 {t["name"]}</span>'}
    {f'<span>🏷 {html_mod.escape(args.theme)}</span>' if args.theme else ''}
  </div>
</header>

<div class="separator"></div>

<section id="disciplines">
  <div class="card active">
    <div class="card-header" onclick="this.parentElement.classList.toggle('active')">
      <h3>🔍 Overview · 概述</h3>
      <span class="badge">overview</span>
      <span class="toggle">▼</span>
    </div>
    <div class="card-body">
      <p>曲目核心概念、形式特征、经典版本介绍。</p>
    </div>
  </div>

  <div class="card">
    <div class="card-header" onclick="this.parentElement.classList.toggle('active')">
      <h3>📜 History · 历史学视角</h3>
      <span class="badge">history</span>
      <span class="toggle">▼</span>
    </div>
    <div class="card-body">
      <p>源流演变、历史分期、代表性人物与传承谱系。</p>
    </div>
  </div>

  <div class="card">
    <div class="card-header" onclick="this.parentElement.classList.toggle('active')">
      <h3>🎼 Ethnomusicology · 民族音乐学</h3>
      <span class="badge">ethno</span>
      <span class="toggle">▼</span>
    </div>
    <div class="card-body">
      <p>音乐形态分析：调式/音阶、节奏型态、润腔特征、曲式结构。</p>
    </div>
  </div>

  <div class="card">
    <div class="card-header" onclick="this.parentElement.classList.toggle('active')">
      <h3>🌍 Anthropology · 音乐人类学</h3>
      <span class="badge">anthro</span>
      <span class="toggle">▼</span>
    </div>
    <div class="card-body">
      <p>文化语境、社会功能、族群认同、符号学解读。</p>
    </div>
  </div>
</section>

<section>
  <h2 style="color: var(--primary); font-size: 1.3em; margin-bottom: 10px;">📊 数据可视化</h2>
  <div class="chart-grid">
    {''.join(f'''    <div class="chart-box">
      <h4>{['各学科视角权重', '历史分期与代表版本', '旋律音高走势', '结构比例分布', '调式音级分布', '对比曲目特征', '润腔密度变化'][i] if i < 7 else f"图表{i+1}"}</h4>
      <div class="chart-container">
        <canvas id="chart{i+1}"></canvas>
      </div>
    </div>''' for i in range(args.charts))}
  </div>
</section>

<footer>
  <p>中国传统音乐 HTML 课件 · 暗色风 Chart.js · 四学科视角</p>
  <p style="margin-top: 6px;">生成于 2026-06-11 · 基于 traditional-music-courseware 设计规范</p>
</footer>

<script>
document.addEventListener('DOMContentLoaded', function() {{
{get_charts_js(args.charts, args.color)}
}});
</script>
</body>
</html>"""

    return html


def main():
    parser = argparse.ArgumentParser(
        description="中国传统音乐 HTML 课件生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python3 generate.py --title "槐花几时开" --subtitle "四川宜宾神歌" --color gold
  python3 generate.py --title "小河淌水" --color indigo --author "吴碧霞" --mode "羽调式" --duration "178s"
  python3 generate.py --title "圪梁梁" --color earth --charts 8 --theme "信天游"
        """)

    parser.add_argument("--title", required=True, help="曲目名称")
    parser.add_argument("--subtitle", default="", help="副标题/曲种说明")
    parser.add_argument("--color", default="earth", choices=list(THEMES.keys()),
                       help="主题色系（默认: earth）")
    parser.add_argument("--author", default="", help="演唱者/版本信息")
    parser.add_argument("--mode", default="", help="调式信息")
    parser.add_argument("--duration", default="", help="时长")
    parser.add_argument("--theme", default="", help="主题分类（如：信天游、蜀羽体系）")
    parser.add_argument("--charts", type=int, default=5, choices=range(1,8),
                       help="图表数量 1-7（默认: 5）")
    parser.add_argument("--output", default="", help="输出文件路径（默认: {title}.html）")

    args = parser.parse_args()

    output = args.output or f"{args.title}.html"
    html = generate_html(args)

    with open(output, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ 课件已生成: {output}")
    print(f"   {os.path.abspath(output)}")
    print(f"   主题色系: {THEMES[args.color]['name']}")
    print(f"   图表数量: {args.charts}")


if __name__ == "__main__":
    main()
