import pandas as pd
import pymysql
from collections import Counter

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

# 简单分词（基于空格和标点）
def simple_segment(text):
    try:
        # 替换标点为空格
        import re
        text = re.sub(r'[，。！？；："（）【】]', ' ', text)
        # 分词
        words = text.split()
        # 过滤停用词和单字
        stop_words = set(['的', '了', '是', '在', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这'])
        return ' '.join([word for word in words if word not in stop_words and len(word) > 1])
    except:
        return ''

# 提取高频词汇
def get_hot_words(words_list, top_n=20):
    all_words = ' '.join([words for words in words_list if words])
    word_counts = Counter(all_words.split())
    hot_words = [word for word, _ in word_counts.most_common(top_n)]
    return ','.join(hot_words)

# 保存结果到MySQL
def save_to_mysql(df):
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    
    # 更新分析结果表的hot_words字段
    for _, row in df.iterrows():
        sql = """
            UPDATE analysis_result 
            SET hot_words = %s 
            WHERE song_id = %s
        """
        cursor.execute(sql, (row['hot_words'], row['song_id']))
    
    conn.commit()
    cursor.close()
    conn.close()

# 主函数
def main():
    print("开始词云数据准备...")
    
    # 读取评论数据
    df = read_from_mysql("SELECT song_id, song_name, comment FROM comments")
    
    # 分词
    df['words'] = df['comment'].apply(simple_segment)
    
    # 按歌曲分组收集所有评论的分词
    song_words = df.groupby(['song_id', 'song_name'])['words'].agg(list).reset_index()
    
    # 提取高频词汇
    song_words['hot_words'] = song_words['words'].apply(get_hot_words)
    
    # 保存结果
    save_to_mysql(song_words)
    
    print("词云数据准备完成，结果已保存到数据库")
    print(song_words[['song_name', 'hot_words']])

if __name__ == '__main__':
    main()
