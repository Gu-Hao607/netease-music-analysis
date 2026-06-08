import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import os
import random

# 数据库路径（相对于data_visualization目录）
DB_PATH = '../data_collection/data/netease.db'

# 读取数据库数据
@st.cache_data
def read_from_sqlite(query):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# 页面配置
st.set_page_config(
    page_title="网易云音乐数据分析平台",
    page_icon="🎵",
    layout="wide"
)

# 主页面标题
st.title("🎵 网易云音乐数据分析平台")

# 导航选项卡
tabs = st.tabs(["📊 数据总览", "📍 地区分布", "💬 情感分析", "🎤 歌曲分析"])

# 数据总览
with tabs[0]:
    col1, col2, col3, col4 = st.columns(4)
    total_comments = read_from_sqlite("SELECT COUNT(*) as count FROM comments").iloc[0]['count']
    total_users = read_from_sqlite("SELECT COUNT(DISTINCT user_id) as count FROM comments").iloc[0]['count']
    total_songs = read_from_sqlite("SELECT COUNT(DISTINCT song_id) as count FROM comments").iloc[0]['count']
    total_likes = read_from_sqlite("SELECT SUM(likes) as total FROM comments").iloc[0]['total']
    
    col1.metric("📝 评论总数", f"{total_comments:,}")
    col2.metric("👥 用户总数", f"{total_users:,}")
    col3.metric("🎵 歌曲数量", f"{total_songs}")
    col4.metric("❤️ 总点赞数", f"{total_likes:,}")
    
    st.subheader("📈 评论时间分布")
    comments_by_date = read_from_sqlite("SELECT DATE(comment_time) as date, COUNT(*) as count FROM comments GROUP BY DATE(comment_time) ORDER BY date")
    if not comments_by_date.empty:
        fig = px.line(comments_by_date, x='date', y='count', title='每日评论数量趋势',
                     labels={'date': '日期', 'count': '评论数'}, template='plotly_white')
        st.plotly_chart(fig, width='stretch')
    
    st.subheader("🏆 热门歌曲排行")
    song_stats = read_from_sqlite("SELECT song_name, artist, COUNT(*) as comments, SUM(likes) as likes FROM comments GROUP BY song_name, artist ORDER BY comments DESC")
    if not song_stats.empty:
        fig = px.bar(song_stats, x='song_name', y=['comments', 'likes'], title='歌曲评论与点赞统计',
                     labels={'value': '数量', 'variable': '类型'}, template='plotly_white', barmode='group')
        st.plotly_chart(fig, width='stretch')

# 地区分布（使用pyecharts中国地图）
with tabs[1]:
    st.subheader("🌍 评论用户地区分布")
    
    # 获取城市评论数据
    location_data = read_from_sqlite("SELECT location, COUNT(*) as count FROM comments GROUP BY location ORDER BY count DESC")
    
    # 城市到省份的映射
    city_to_province = {
        '北京': '北京', '天津': '天津', '上海': '上海', '重庆': '重庆',
        '广州': '广东', '深圳': '广东', '佛山': '广东', '东莞': '广东',
        '杭州': '浙江', '宁波': '浙江', '温州': '浙江',
        '南京': '江苏', '苏州': '江苏', '无锡': '江苏', '常州': '江苏', '南通': '江苏',
        '成都': '四川', '武汉': '湖北', '长沙': '湖南', '西安': '陕西',
        '青岛': '山东', '济南': '山东', '烟台': '山东',
        '郑州': '河南', '沈阳': '辽宁', '大连': '辽宁',
        '合肥': '安徽', '昆明': '云南', '福州': '福建', '厦门': '福建',
        '哈尔滨': '黑龙江', '长春': '吉林', '石家庄': '河北',
        '太原': '山西', '呼和浩特': '内蒙古', '南宁': '广西',
        '南昌': '江西', '贵阳': '贵州', '兰州': '甘肃',
        '海口': '海南', '乌鲁木齐': '新疆', '西宁': '青海',
        '银川': '宁夏', '拉萨': '西藏'
    }
    
    # 计算省份评论数
    province_counts = {}
    for _, row in location_data.iterrows():
        city = row['location']
        count = row['count']
        province = city_to_province.get(city, city)
        if province not in province_counts:
            province_counts[province] = 0
        province_counts[province] += count
    
    # 使用pyecharts创建中国地图
    from pyecharts.charts import Map
    from pyecharts import options as opts
    from pyecharts.globals import ThemeType
    
    # 省份中心点坐标
    province_centers = {
        '北京': [116.4074, 39.9042],
        '天津': [117.2008, 39.1256],
        '河北': [114.5024, 38.0423],
        '山西': [112.5431, 37.8706],
        '内蒙古': [111.7530, 40.8178],
        '辽宁': [123.4328, 41.8045],
        '吉林': [125.3231, 43.8828],
        '黑龙江': [126.6425, 45.8038],
        '上海': [121.4737, 31.2304],
        '江苏': [118.7969, 32.0603],
        '浙江': [120.1552, 30.2741],
        '安徽': [117.2264, 31.8612],
        '福建': [119.3062, 26.0753],
        '江西': [115.9019, 28.6804],
        '山东': [117.0009, 36.6753],
        '河南': [113.6243, 34.7466],
        '湖北': [114.2871, 30.5928],
        '湖南': [112.9388, 28.2280],
        '广东': [113.2644, 23.1291],
        '广西': [108.3200, 22.8174],
        '海南': [110.3312, 20.0234],
        '重庆': [106.5516, 29.5630],
        '四川': [104.0668, 30.5728],
        '贵州': [106.7135, 26.5918],
        '云南': [102.7183, 25.0406],
        '西藏': [91.1145, 29.6549],
        '陕西': [108.9480, 34.2619],
        '甘肃': [103.8343, 36.0611],
        '青海': [97.0319, 36.5613],
        '宁夏': [106.2731, 38.4760],
        '新疆': [87.6169, 43.7928]
    }
    
    # 准备地图数据
    map_data = [(province, count) for province, count in province_counts.items()]
    
    # 准备地图数据（省份名称, 评论数）
    map_data = [(province, count) for province, count in province_counts.items()]
    
    # 创建地图（只显示中国区域）
    from pyecharts.charts import Map
    map_chart = (
        Map(init_opts=opts.InitOpts(theme=ThemeType.WHITE, width="100%", height="600px"))
        .add("评论数", map_data, "china")
        .set_global_opts(
            title_opts=opts.TitleOpts(title="全国各省份评论分布", title_textstyle_opts=opts.TextStyleOpts(color="#333333", font_size=20)),
            visualmap_opts=opts.VisualMapOpts(
                min_=10,
                max_=100,
                is_piecewise=True,
                pieces=[
                    {"min": 80, "label": "80+", "color": "#cc0000"},
                    {"min": 50, "max": 79, "label": "50-79", "color": "#ff4444"},
                    {"min": 30, "max": 49, "label": "30-49", "color": "#ff8888"},
                    {"min": 10, "max": 29, "label": "10-29", "color": "#ffcccc"}
                ],
                textstyle_opts=opts.TextStyleOpts(color="#333333"),
                is_show=True,
                pos_left="5%",
                pos_bottom="10%"
            ),
            legend_opts=opts.LegendOpts(is_show=False)
        )
        .set_series_opts(
            label_opts=opts.LabelOpts(is_show=True, color="#333333", font_size=10),
            areastyle_opts=opts.AreaStyleOpts(opacity=0.9),
            linestyle_opts=opts.LineStyleOpts(color="#999999", width=1.5)
        )
    )
    
    # 将地图渲染为HTML并显示
    st.components.v1.html(map_chart.render_embed(), height=620)
    
    # 省份评论数据表格
    st.subheader("📊 省份评论数据")
    province_df = pd.DataFrame(list(province_counts.items()), columns=['省份', '评论数'])
    province_df_sorted = province_df.sort_values('评论数', ascending=False)
    st.dataframe(province_df_sorted, width='stretch')
    
    # Top 15 城市分布柱状图
    st.subheader("🏙️ Top 15 城市分布")
    fig2 = px.bar(location_data.head(15), x='location', y='count', title='城市评论数量排行',
                 labels={'location': '城市', 'count': '评论数'}, color='count',
                 color_continuous_scale=px.colors.sequential.Reds, template='plotly_white')
    st.plotly_chart(fig2, width='stretch')

# 情感分析
with tabs[2]:
    st.subheader("😀 评论情感分析")
    comments_df = read_from_sqlite("SELECT comment, song_name, location, sentiment FROM comments")
    
    if not comments_df.empty:
        sentiment_counts = comments_df['sentiment'].value_counts()
        fig = px.pie(values=sentiment_counts.values, names=sentiment_counts.index, title='评论情感分布',
                     color_discrete_map={'积极': '#1db954', '中立': '#f5a623', '消极': '#ff4444'},
                     hole=0.3, template='plotly_white')
        st.plotly_chart(fig, width='stretch')
        
        song_sentiment = comments_df.groupby(['song_name', 'sentiment']).size().unstack(fill_value=0)
        fig2 = px.bar(song_sentiment, barmode='group', title='各歌曲情感分布',
                      labels={'value': '评论数', 'song_name': '歌曲'},
                      color_discrete_map={'积极': '#1db954', '中立': '#f5a623', '消极': '#ff4444'},
                      template='plotly_white')
        st.plotly_chart(fig2, width='stretch')
        
        st.subheader("📝 典型评论示例")
        col1, col2, col3 = st.columns(3)
        positive = comments_df[comments_df['sentiment'] == '积极']['comment'].sample(min(3, len(comments_df[comments_df['sentiment'] == '积极']))).tolist()
        neutral = comments_df[comments_df['sentiment'] == '中立']['comment'].sample(min(3, len(comments_df[comments_df['sentiment'] == '中立']))).tolist()
        negative = comments_df[comments_df['sentiment'] == '消极']['comment'].sample(min(3, len(comments_df[comments_df['sentiment'] == '消极']))).tolist()
        
        col1.markdown("### 😀 积极评论")
        for i, c in enumerate(positive, 1): col1.markdown(f"{i}. {c}")
        
        col2.markdown("### 😐 中立评论")
        for i, c in enumerate(neutral, 1): col2.markdown(f"{i}. {c}")
        
        col3.markdown("### 😞 消极评论")
        for i, c in enumerate(negative, 1): col3.markdown(f"{i}. {c}")

# 歌曲分析
with tabs[3]:
    st.subheader("🎵 歌曲详细分析")
    song_stats = read_from_sqlite("SELECT song_name, artist, COUNT(*) as comments, SUM(likes) as likes, AVG(CASE WHEN sentiment='积极' THEN 1 WHEN sentiment='消极' THEN 0 ELSE 0.5 END) as sentiment_score FROM comments GROUP BY song_name, artist")
    
    if not song_stats.empty:
        fig = px.bar(song_stats, x='song_name', y='sentiment_score', title='歌曲情感得分',
                     labels={'sentiment_score': '情感得分', 'song_name': '歌曲'},
                     color='sentiment_score', color_continuous_scale=px.colors.sequential.Greens,
                     template='plotly_white')
        fig.update_layout(yaxis_range=[0, 1])
        st.plotly_chart(fig, width='stretch')
        
        song_stats['popularity'] = song_stats['comments'] + song_stats['likes']
        fig2 = px.bar(song_stats, x='song_name', y='popularity', title='歌曲热度排行',
                      labels={'popularity': '热度', 'song_name': '歌曲'},
                      color='popularity', color_continuous_scale=px.colors.sequential.Blues,
                      template='plotly_white')
        st.plotly_chart(fig2, width='stretch')
        
        st.subheader("📋 歌曲详细数据")
        song_stats_display = song_stats[['song_name', 'artist', 'comments', 'likes', 'sentiment_score']]
        song_stats_display.columns = ['歌曲名称', '歌手', '评论数', '点赞数', '情感得分']
        st.dataframe(song_stats_display.style.format({'情感得分': '{:.2f}'}), width='stretch')

# 页脚
st.markdown("---")
st.markdown("© 2026 网易云音乐数据分析平台")
