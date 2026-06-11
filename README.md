# 中国传统音乐 HTML 课件 · 设计规范 & 自动生成器

> 一套面向**中国传统音乐教学**的 HTML 互动课件设计体系 + 一行命令生成完整课件。

**暗色风 · Chart.js 互动图表 · 四学科视角交叉解读 · 15 种主题色**

---

## 🚀 一行命令生成课件

```bash
python3 scripts/generate.py \
  --title "槐花几时开" \
  --subtitle "四川宜宾神歌" \
  --color gold \
  --author "演唱者不详·宜宾汉族民歌" \
  --mode "D羽五声调式" \
  --duration "~50s" \
  --theme "蜀羽体系"
```

输出：一个完整的单 HTML 文件，含暗色风格、Chart.js 互动图表、四个折叠学科板块。

### 支持的主题色

| 色系 | 代码 | 适用场景 |
|------|------|---------|
| 🟤 黄土系 | `earth` | 信天游、爬山调 |
| 🟢 绿色系 | `green` | 行路声景 |
| 🩷 粉色系 | `pink` | 开花调 |
| 🟡 金黄色系 | `gold` | 蜀羽高腔 |
| 🔵 深蓝靛系 | `indigo` | 抒情山歌 |
| ❤️ 暗红系 | `crimson` | 刺绣主题 |
| 💚 翠绿系 | `jade` | 江南民歌 |
| 🩵 青绿水墨系 | `cyan` | 江南小调 |
| 🟣 紫色系 | `purple` | 隐喻主题 |
| 🩶 灰蓝系 | `grayblue` | 叙事歌 |
| 🤍 银蓝系 | `silverblue` | 童谣 |
| 💚 草绿系 | `grass` | 北方童谣 |
| 🟠 暖橙系 | `orange` | 东北风 |
| 🤎 赤陶系 | `terracotta` | 同宗异型 |
| 💜 暗紫系 | `darkpurple` | 五更调 |

---

## 🎨 设计理念

传统音乐教学长期面临一个困境：一首民歌/一个曲种，往往在不同课程中被割裂地讲授。
**这套设计规范试图在同一份课件内完成多学科视角的交叉解读。**

每首曲目从 **四个学科视角** 展开：

| 视角 | 核心问题 | 典型内容 |
|------|---------|---------|
| **Overview（概述）** | 这是什么？ | 定义、形式特征、经典版本 |
| **History（历史学）** | 从哪来、怎么变？ | 源流演变、传承谱系 |
| **Ethnomusicology（民族音乐学）** | 音乐上有什么特征？ | 调式分析、润腔特征、曲式结构 |
| **Anthropology（音乐人类学）** | 在文化中意味着什么？ | 社会功能、符号学解读 |

---

## 🚀 作为 Claude Code Skill 安装

```bash
# 方式一：一行安装
/skill install https://raw.githubusercontent.com/f0r3sty/traditional-music-courseware/main/SKILL.md

# 方式二：git clone
git clone https://github.com/f0r3sty/traditional-music-courseware.git ~/.claude/skills/traditional-music-courseware
```

安装后在 Claude Code 中：

```
/traditional-music-courseware 配色规范      # 查设计规范
/generate 槐花几时开 --color gold           # 生成课件
```

---

## 📁 项目结构

```
traditional-music-courseware/
├── SKILL.md                  # Claude Code Skill 入口 + 设计规范
├── README.md                 # 项目介绍
├── LICENSE                   # MIT License
├── .gitignore
└── scripts/
    └── generate.py           # 🚀 课件自动生成器（核心）
```

---

## 许可

MIT —— 欢迎 fork、修改、分享。
