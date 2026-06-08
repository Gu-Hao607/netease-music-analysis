import pandas as pd
import pymysql

# 数据库连接配置
db_config = {
    'host': '192.168.88.101',
    'user': 'root',
    'password': '123456',
    'database': 'netease_db',
    'charset': 'utf8mb4'
}

# 读取数据库数据
def read_from_mysql(query):
    conn = pymysql.connect(**db_config)
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# 保存结果到MySQL
def save_to_mysql(df):
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    
    # 清空表
    cursor.execute("TRUNCATE TABLE recommendations")
    
    # 插入数据
    for _, row in df.iterrows():
        sql = """
            INSERT INTO recommendations (user_id, recommended_song_id, recommended_song_name, score)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql, (row['user_id'], row['recommended_song_id'], row['recommended_song_name'], row['score']))
    
    conn.commit()
    cursor.close()
    conn.close()

# 基于热门歌曲的推荐
def popular_based_recommendation(df, top_n=5):
    # 计算每首歌的热度（评论数 + 点赞数）
    song_stats = df.groupby(['song_id', 'song_name']).agg({
        'user_id': 'count',  # 评论数
        'likes': 'sum'       # 点赞数
    }).reset_index()
    
    song_stats['popularity'] = song_stats['user_id'] + song_stats['likes']
    song_stats = song_stats.sort_values('popularity', ascending=False)
    
    # 获取热门歌曲列表
    popular_songs = song_stats[['song_id', 'song_name', 'popularity']].head(top_n)
    
    # 为每个用户推荐热门歌曲
    recommendations = []
    users = df['user_id'].unique()
    
    for user_id in users:
        # 获取用户已经评论过的歌曲
        user_songs = df[df['user_id'] == user_id]['song_id'].unique()
        
        # 推荐用户没有评论过的热门歌曲
        for _, song in popular_songs.iterrows():
            if song['song_id'] not in user_songs:
                recommendations.append({
                    'user_id': user_id,
                    'recommended_song_id': song['song_id'],
                    'recommended_song_name': song['song_name'],
                    'score': song['popularity']
                })
    
    return pd.DataFrame(recommendations)

# 主函数
def main():
    print("开始推荐算法...")
    
    # 读取评论数据
    df = read_from_mysql("SELECT user_id, song_id, song_name, likes FROM comments")
    
    # 执行基于热门歌曲的推荐
    recommendations_df = popular_based_recommendation(df)
    
    # 保存结果
    save_to_mysql(recommendations_df)
    
    print("推荐算法完成，结果已保存到数据库")
    print(recommendations_df.head())

if __name__ == '__main__':
    main()
