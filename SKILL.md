---
name: traditional-music-courseware
description: "中国传统音乐HTML课件设计规范与学科视角体系。用于查阅/生成民歌/说唱/戏曲类互动课件，暗色风Chart.js四学科视角标准模板。"
allowed-tools:
  - Read
  - Bash
  - Write
argument-hint: "[设计规范|学科视角|配色|模板|对比教学]"
---

# 中国传统音乐 HTML 课件 · 设计规范

> **设计理念：** 暗色风 · Chart.js 互动图表 · 多学科视角交叉解读
> **学科体系：** 每曲种/曲目从 4 个学科视角切入（overview → history → ethno → anthro）
> **文件类型：** 单 HTML 文件（零依赖，浏览器直接打开）

---

## 核心设计框架

### 学科视角体系

每个曲种或曲目按以下四个学科视角展开，构成完整的教学单元：

| 视角 | 缩写 | 侧重点 | 典型内容 |
|------|------|--------|---------|
| **Overview（概述）** | overview | 曲种核心概念 | 定义、形式特征、经典曲目与版本、音乐本体特征概述 |
| **History（历史学）** | history | 源流演变 | 历史分期、代表性人物、传承谱系、社会语境变迁 |
| **Ethnomusicology（民族音乐学）** | ethno | 音乐形态分析 | 调式/音阶、节奏型态、润腔特征、曲式结构、田野考察报告 |
| **Anthropology（音乐人类学）** | anthro | 文化语境 | 社会功能、族群认同、仪式语境、符号学解读、跨文化比较 |

### 对比教学单元设计

对比教学是核心方法论——两个或以上的曲目放在一起，在对比中显露各自特征：

| 对比类型 | 示例 | 对比维度 |
|---------|------|---------|
| **同一曲种内对比** | 抒情型 vs 叙事型 | 结构、表情、叙事方式 |
| **同宗异型对比** | 同曲调在不同地区的变体 | 调式、润腔、文化功能 |
| **地域双声对比** | 南方 vs 北方同类型 | 音阶、节奏、美学气质 |
| **风格对照** | 山歌系 vs 小调系 | 自由节奏 vs 规整节奏 |

---

## 配色体系

### 基本原则

- **底色：** 深色（`#1a1a2e` ~ `#16213e` 系列）
- **主色调：** 每课件围绕一种主题色展开
- **对比组：** 配对课件使用互补或相邻色系
- **图表色：** 与主题色一致的渐变色系

### 配色惯例参考

| 曲目类型倾向 | 建议色系 | 
|-------------|---------|
| 山歌/高腔（豪迈） | 黄土系、橙色系、金色系 |
| 山歌/高腔（抒情） | 绿色系、靛蓝系 |
| 小调（婉转） | 翠绿系、青绿水墨系 |
| 小调（叙事） | 灰蓝系、暗红系 |
| 童谣 | 银蓝系、草绿系 |
| 东北风 | 暖橙系、暗紫系 |
| 说唱/戏曲 | 可从角色行当或地域文化提取主题色 |

---

## HTML 模板规范

### 文件结构

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>曲目名 · 学科视角</title>
  <style>
    /* === 全局暗色风 === */
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { background: #1a1a2e; color: #e0e0e0; font-family: ... }
    
    /* === 主题色变量 === */
    :root { --primary: <主题色>; --primary-dim: <主题色暗>; --accent: <强调色>; }
    
    /* === 折叠板书 === */
    .collapsible { ... }
    .collapsible.active { ... }
    
    /* === Chart.js 图表容器 === */
    .chart-container { ... }
  </style>
</head>
<body>
  <!-- 标题区 -->
  <header>...</header>
  
  <!-- 学科板块：以折叠板书形式呈现 -->
  <!-- 每个板块包含：学科标记 + 内容 + Chart.js 图表 -->
  <section class="discipline" data-view="history">...</section>
  <section class="discipline" data-view="ethno">...</section>
  ...
  
  <!-- meta信息：调式/音域/演唱者/时长等 -->
  <footer class="meta">...</footer>
</body>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script>
  // Chart.js 图表配置
  // 折叠板书互动逻辑
</script>
</html>
```

### Chart.js 使用惯例

| 图表类型 | 适用场景 |
|---------|---------|
| **雷达图** | 学科视角权重分布、曲目特征对比 |
| **柱状图** | 历史分期、调式出现频次、数据统计 |
| **折线图** | 旋律走向、音高变化趋势 |
| **饼图/环形图** | 结构比例、装饰音分布 |
| **水平条** | 时间线、传承谱系 |

---

## 使用方式

### 作为 Claude Code Skill 使用

```
/traditional-music-courseware 配色规范
/traditional-music-courseware 学科视角
/traditional-music-courseware 对比教学设计
/traditional-music-courseware 模板
```

### 在你的项目中引用

将本仓库 clone 到本地或 fork，基于设计规范创建你自己的课件目录。建议的目录结构：

```
你的项目/
├── 民歌/
│   ├── 曲目A/
│   │   └── qumuA.html
│   └── 曲目B/
│       └── qumuB.html
├── 说唱/
│   └── 曲种A/
│       ├── quzhongA-overview.html
│       ├── quzhongA-history.html
│       ├── quzhongA-ethno.html
│       └── quzhongA-anthro.html
├── 戏曲/
│   └── ...
└── SKILL.md  ← 把本 skill 放进来管理目录
```

---

## License

MIT — 欢迎 fork、修改、分享。设计规范的使用无需署名，但如果把你的课件也开源了我会很开心 :)
