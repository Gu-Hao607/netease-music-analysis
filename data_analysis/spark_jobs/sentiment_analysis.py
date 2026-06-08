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

# 简单情感分析（基于关键词）
def sentiment_score(text):
    try:
        # 积极词汇
        positive_words = ['好听', '喜欢', '经典', '感动', '震撼', '优美', '动人', '收藏', '循环', '磁性']
        # 消极词汇
        negative_words = ['难听', '失望', '无聊', '垃圾', '难听', '讨厌', '烦躁', '难听']
        
        text = text.lower()
        positive_score = sum(1 for word in positive_words if word in text)
        negative_score = sum(1 for word in negative_words if word in text)
        
        # 计算情感得分（0-1之间）
        total = positive_score + negative_score
        if total == 0:
            return 0.5  # 中性
        return positive_score / total
    except:
        return 0.5

# 保存结果到MySQL
def save_to_mysql(df, table_name):
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    
    # 清空表
    cursor.execute(f"TRUNCATE TABLE {table_name}")
    
    # 插入数据
    for _, row in df.iterrows():
        sql = """
            INSERT INTO analysis_result (song_id, song_name, sentiment_score)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (row['song_id'], row['song_name'], row['sentiment_score']))
    
    conn.commit()
    cursor.close()
    conn.close()

# 主函数
def main():
    print("开始情感分析...")
    
    # 读取评论数据
    df = read_from_mysql("SELECT song_id, song_name, comment FROM comments")
    
    # 计算情感得分
    df['sentiment'] = df['comment'].apply(sentiment_score)
    
    # 按歌曲分组计算平均情感得分
    song_sentiment = df.groupby(['song_id', 'song_name'])['sentiment'].mean().reset_index()
    song_sentiment.rename(columns={'sentiment': 'sentiment_score'}, inplace=True)
    
    # 保存结果
    save_to_mysql(song_sentiment, 'analysis_result')
    
    print("情感分析完成，结果已保存到数据库")
    print(song_sentiment)

if __name__ == '__main__':
    main()
