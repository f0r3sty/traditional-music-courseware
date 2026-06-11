---
name: traditional-music-courseware
description: "中国传统音乐HTML课件设计规范 + 自动生成器。暗色风Chart.js，四学科视角。输入曲目信息即可生成完整课件。"
allowed-tools:
  - Bash
  - Read
  - Write
argument-hint: "生成 | 配色 | 规范 | 模板"
---

# 中国传统音乐 HTML 课件 · 设计规范 & 生成器

> **设计理念：** 暗色风 · Chart.js 互动图表 · 多学科视角交叉解读
> **学科体系：** 每曲目从 4 个学科视角切入（overview → history → ethno → anthro）

---

## 🚀 快速生成课件

用一行命令生成完整 HTML 课件：

```
/generate 曲目名 --主题色 [earth|gold|indigo|...] [更多参数]
```

### 示例

```
/generate 槐花几时开 --color gold --subtitle "四川宜宾神歌" --mode "D羽五声" --duration "~50s"
/generate 小河淌水 --color indigo --author "吴碧霞" --mode "羽调式" --duration "178s"
/generate 圪梁梁 --color earth --charts 7 --theme "信天游" --author "王二妮"
```

### 支持的主题色

| 色系名 | 适用场景 |
|--------|---------|
| `earth` 黄土系 | 信天游、爬山调 |
| `green` 绿色系 | 行路声景、自然主题 |
| `pink` 粉色系 | 开花调、爱情主题 |
| `gold` 金黄色系 | 蜀羽体系、高腔 |
| `indigo` 深蓝靛系 | 夜曲、抒情山歌 |
| `crimson` 暗红系 | 刺绣、手工艺主题 |
| `jade` 翠绿系 | 江南民歌 |
| `cyan` 青绿水墨系 | 江南小调 |
| `purple` 紫色系 | 高腔、隐喻主题 |
| `grayblue` 灰蓝系 | 叙事歌、悲剧主题 |
| `silverblue` 银蓝系 | 童谣 |
| `grass` 草绿系 | 北方童谣、自然 |
| `orange` 暖橙系 | 东北风、喜庆主题 |
| `terracotta` 赤陶系 | 北方民歌、同宗异型 |
| `darkpurple` 暗紫系 | 五更调、夜曲 |

### 完整参数

```
python3 scripts/generate.py \
  --title "曲目名" \
  --subtitle "副标题" \
  --color <色系> \
  --author "演唱者" \
  --mode "调式" \
  --duration "时长" \
  --theme "主题分类" \
  --charts <1-7> \
  --output "路径.html"
```

---

## 🎨 设计规范参考

### 学科视角体系

| 视角 | 缩写 | 侧重点 | 典型内容 |
|------|------|--------|---------|
| **Overview（概述）** | overview | 曲种核心概念 | 定义、形式特征、经典曲目与版本、音乐本体特征概述 |
| **History（历史学）** | history | 源流演变 | 历史分期、代表性人物、传承谱系、社会语境变迁 |
| **Ethnomusicology（民族音乐学）** | ethno | 音乐形态分析 | 调式/音阶、节奏型态、润腔特征、曲式结构、田野考察 |
| **Anthropology（音乐人类学）** | anthro | 文化语境 | 社会功能、族群认同、仪式语境、符号学解读、跨文化比较 |

### 对比教学单元设计

| 对比类型 | 示例 | 对比维度 |
|---------|------|---------|
| **同一曲种内对比** | 抒情型 vs 叙事型 | 结构、表情、叙事方式 |
| **同宗异型对比** | 同曲调在不同地区的变体 | 调式、润腔、文化功能 |
| **地域双声对比** | 南方 vs 北方同类型 | 音阶、节奏、美学气质 |
| **风格对照** | 山歌系 vs 小调系 | 自由节奏 vs 规整节奏 |

### Chart.js 使用惯例

| 图表类型 | 适用场景 |
|---------|---------|
| **雷达图** | 学科视角权重分布、曲目特征对比 |
| **柱状图** | 历史分期、调式出现频次、数据统计 |
| **折线图** | 旋律走向、音高变化趋势 |
| **饼图/环形图** | 结构比例、装饰音分布 |

---

## 📁 推荐目录结构

```
你的项目/
├── 民歌/
│   ├── 曲目A.html
│   └── 曲目B.html
├── 说唱/
│   └── 曲种A-{overview,history,ethno,anthro}.html
├── 戏曲/
│   └── 剧种B-{overview,history,ethno,anthro}.html
├── scripts/
│   └── generate.py       ← 课件生成器
└── SKILL.md
```

---

## 📦 安装

```bash
# 方式一：Claude Code 中直接安装
/skill install https://raw.githubusercontent.com/f0r3sty/traditional-music-courseware/main/SKILL.md

# 方式二：git clone
git clone https://github.com/f0r3sty/traditional-music-courseware.git ~/.claude/skills/traditional-music-courseware
```

---

## License

MIT
