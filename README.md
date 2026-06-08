# 网易云音乐数据分析平台

## 项目简介

这是一个基于Python的网易云音乐数据分析平台，集成了**数据采集、数据分析和可视化展示**三大核心模块。平台使用模拟数据生成器生成真实感强的评论数据，通过情感分析、地区分布、歌曲分析等多个维度进行数据挖掘和可视化展示。

## 技术栈

- **数据采集**：Python、模拟数据生成器
- **数据存储**：SQLite（无需外部数据库）
- **数据分析**：Pandas、SnowNLP（情感分析）、Jieba（分词）
- **数据可视化**：Streamlit、Plotly、Pyecharts（地图）
- **推荐算法**：基于用户-歌曲互动的协同过滤推荐

## 项目特点

✅ **无需虚拟机**：使用SQLite本地数据库，直接运行即可
✅ **开箱即用**：内置模拟数据，无需配置复杂环境
✅ **可视化仪表盘**：美观的深色主题，交互式图表
✅ **地图展示**：中国省份分布地图，颜色深浅区分数据
✅ **情感分析**：积极/中立/消极三分类评论分析

## 目录结构

```
Simplified_Netease_Project/
│
├── data/                      # 数据库文件
│   └── netease.db             # SQLite数据库
│
├── data_analysis/             # 数据分析模块
│   └── spark_jobs/            # 分析任务
│       ├── sentiment_analysis.py    # 情感分析
│       ├── wordcloud_data.py        # 词云数据准备
│       └── recommendation.py        # 推荐算法
│
├── data_collection/           # 数据采集模块
│   └── mock_data_generator.py # 模拟数据生成器
│
├── data_visualization/        # 数据可视化模块
│   └── app.py                 # Streamlit主程序
│
├── database/                  # 数据库初始化
│   └── sqlite_init.py         # SQLite初始化脚本
│
├── .streamlit/                # Streamlit配置
│   └── config.toml            # 主题配置
│
├── config.py                  # 项目配置
├── requirements.txt           # 依赖清单
├── run.py                     # 统一启动脚本
├── start.bat                  # Windows启动脚本
└── README.md                  # 项目说明
```

## 快速开始

### 环境要求

- Python 3.8+
- 建议使用Anaconda环境

### 安装依赖

```bash
# 安装所有依赖
pip install -r requirements.txt

# 或者使用清华镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 启动项目

**方法一：使用启动脚本**
```bash
# Windows
start.bat

# 或直接运行
python run.py
```

**方法二：手动启动**
```bash
# 1. 生成模拟数据（可选，首次运行建议执行）
cd data_collection
python mock_data_generator.py

# 2. 启动可视化应用
cd ../data_visualization
streamlit run app.py
```

### 访问地址

启动后在浏览器中访问：`http://localhost:8503`

## 功能模块

### 📊 数据总览
- 统计卡片：评论总数、用户总数、歌曲数量、总点赞数
- 评论时间趋势图
- 热门歌曲排行榜

### 📍 地区分布
- 中国省份分布图（颜色深浅表示评论数量）
- Top 15 城市分布柱状图
- 城市评论占比饼图

### 💬 情感分析
- 积极/中立/消极评论分布饼图
- 各歌曲情感分布分析
- 各城市情感分布分析
- 典型评论示例展示

### 🎤 歌曲分析
- 歌曲情感得分排行
- 热门词汇提取
- 歌曲详细数据表格

## 数据说明

### 数据规模
- 🎵 **25首歌曲**（涵盖周杰伦、刘若英、赵雷、毛不易等14位歌手）
- 📝 **2500条评论**（每首歌100条）
- 🌍 **30个城市** 地点分布
- 😀 **情感标签**：60%积极 / 30%中立 / 10%消极

### 评论示例

**积极评论**：
- "前奏一响瞬间泪目，仿佛回到了那年夏天"
- "这首歌陪我度过了最难熬的日子，真的很治愈"
- "歌词写得太戳心了，每一句都像是在说自己"

**中立评论**：
- "旋律挺抓耳的，但歌词一般"
- "编曲挺用心的，但副歌有点平淡"
- "风格挺特别的，需要慢慢品味"

**消极评论**：
- "旋律太单调了，听不出什么感觉"
- "歌词有点尴尬，不太能接受"
- "听了一半就不想听了，有点无聊"

## 配置说明

### 修改端口
编辑 `config.py` 文件：
```python
STREAMLIT_PORT = 8503  # 修改为其他端口
```

### 重新生成数据
```bash
cd data_collection
python mock_data_generator.py
```

## 依赖清单

```txt
streamlit==1.35.0
pandas==2.2.2
numpy==1.26.4
pyecharts==2.0.3
plotly==5.22.0
jieba==0.42.1
snownlp==0.12.3
scikit-learn==1.4.2
```

## 注意事项

1. 首次运行会自动生成模拟数据
2. 无需安装MySQL，使用内置SQLite数据库
3. 地图功能需要联网加载（使用Pyecharts）
4. 如果地图加载较慢，可考虑使用代理或等待加载完成

## 项目截图

### 数据总览页面
- 统计卡片展示关键指标
- 时间趋势图展示评论分布
- 热门歌曲排行榜

### 地区分布页面
- 中国省份分布地图（红色渐变）
- 城市评论数量柱状图
- 饼图展示城市占比

### 情感分析页面
- 情感分布饼图
- 各歌曲情感对比
- 典型评论示例

## License

MIT License

---

**🎉 享受数据分析的乐趣！** 🎵
