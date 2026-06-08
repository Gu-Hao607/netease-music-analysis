import sqlite3
import random
import time
import os

class MockDataGenerator:
    def __init__(self, db_path='data/netease.db'):
        # 确保目录存在
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.create_tables()
        
        # 扩展歌曲列表（包含不同歌手）
        self.songs = [
            {'id': '186855', 'name': '晴天', 'artist': '周杰伦'},
            {'id': '186856', 'name': '七里香', 'artist': '周杰伦'},
            {'id': '186857', 'name': '青花瓷', 'artist': '周杰伦'},
            {'id': '287698', 'name': '夜曲', 'artist': '周杰伦'},
            {'id': '33954', 'name': '稻香', 'artist': '周杰伦'},
            {'id': '139224', 'name': '告白气球', 'artist': '周杰伦'},
            {'id': '29862', 'name': '后来', 'artist': '刘若英'},
            {'id': '28803', 'name': '很爱很爱你', 'artist': '刘若英'},
            {'id': '4878', 'name': '成全', 'artist': '刘若英'},
            {'id': '139547', 'name': '岁月神偷', 'artist': '金玟岐'},
            {'id': '139539', 'name': '刚好遇见你', 'artist': '李玉刚'},
            {'id': '139485', 'name': '成都', 'artist': '赵雷'},
            {'id': '139486', 'name': '南方姑娘', 'artist': '赵雷'},
            {'id': '139554', 'name': '体面', 'artist': '于文文'},
            {'id': '139560', 'name': '我们不一样', 'artist': '大壮'},
            {'id': '139607', 'name': '凉凉', 'artist': '张碧晨/杨宗纬'},
            {'id': '139622', 'name': '追光者', 'artist': '岑宁儿'},
            {'id': '139665', 'name': '刚好遇见你', 'artist': '李玉刚'},
            {'id': '139740', 'name': '远走高飞', 'artist': '金志文'},
            {'id': '139792', 'name': '消愁', 'artist': '毛不易'},
            {'id': '139806', 'name': '像我这样的人', 'artist': '毛不易'},
            {'id': '139817', 'name': '体面', 'artist': '于文文'},
            {'id': '140002', 'name': '沙漠骆驼', 'artist': '展展与罗罗'},
            {'id': '140014', 'name': '学猫叫', 'artist': '小潘潘/小峰峰'},
            {'id': '140028', 'name': '隔壁泰山', 'artist': '阿里郎'}
        ]
        
        # 扩展城市列表（30个城市）
        self.cities = [
            ('北京', 39.9042, 116.4074),
            ('上海', 31.2304, 121.4737),
            ('广州', 23.1291, 113.2644),
            ('深圳', 22.5431, 114.0595),
            ('杭州', 30.2741, 120.1552),
            ('成都', 30.5728, 104.0668),
            ('重庆', 29.5630, 106.5516),
            ('武汉', 30.5928, 114.2871),
            ('南京', 32.0603, 118.7969),
            ('苏州', 31.3251, 120.6296),
            ('西安', 34.2619, 108.9480),
            ('长沙', 28.2280, 112.9388),
            ('青岛', 36.0611, 120.3826),
            ('郑州', 34.7466, 113.6243),
            ('沈阳', 41.8045, 123.4328),
            ('合肥', 31.8612, 117.2264),
            ('昆明', 25.0406, 102.7183),
            ('大连', 38.9140, 121.6147),
            ('福州', 26.0753, 119.3062),
            ('厦门', 24.4798, 118.0894),
            ('哈尔滨', 45.8038, 126.6425),
            ('济南', 36.6753, 117.0009),
            ('宁波', 29.8739, 121.5450),
            ('无锡', 31.5721, 120.3158),
            ('佛山', 23.0278, 113.1162),
            ('东莞', 23.0278, 113.7539),
            ('南通', 32.0165, 120.8908),
            ('烟台', 37.5319, 121.3965),
            ('常州', 31.7889, 119.9595),
            ('温州', 28.0103, 120.6544)
        ]
        
        # 积极评论模板 - 更情感丰富
        self.positive_comments = [
            '前奏一响瞬间泪目，仿佛回到了那年夏天',
            '每次听到副歌都起鸡皮疙瘩，太震撼了',
            '这首歌陪我度过了最难熬的日子，真的很治愈',
            '歌词写得太戳心了，每一句都像是在说自己',
            '旋律一起，所有回忆都涌上来了，好感动',
            '已经循环播放三天了，根本停不下来',
            '第一次听就爱上了，果断加入收藏列表',
            '这才是真正的音乐，用心在做音乐',
            '听完心情瞬间变好，这就是音乐的力量',
            '百听不厌，越听越有味道，经典就是经典',
            '唱到心坎里去了，眼泪止不住地流',
            '这首歌有毒！听了一遍就忘不了',
            '音乐一响起，整个世界都安静了',
            '歌词太美了，充满诗意和画面感',
            '完美的旋律，完美的歌词，完美的演唱',
            '每次听都有新的感悟，这就是好音乐',
            '已经不知道听了多少遍，依然感动',
            '真的太好听了，分享给了所有朋友',
            '这首歌让我相信，音乐真的可以治愈人心',
            '循环了无数遍，还是那么好听',
            '这旋律太抓耳了，忍不住跟着唱',
            '歌词很有深度，值得细细品味',
            '这首歌承载了太多回忆，每次听都感慨万千',
            '从初中听到现在，依然是最爱',
            '音乐制作太用心了，每一个细节都完美',
            '这才是华语乐坛的良心之作',
            '感动到说不出话，只能一直循环',
            '单曲循环第N天，根本停不下来',
            '终于找到这首歌了！找了好久',
            '耳朵怀孕了！太好听了',
            '宝藏歌曲！必须安利给所有人',
            '这首歌真的改变了我的心情',
            '每次听都感觉被治愈了',
            '太有感觉了，完全沉浸其中',
            '歌词就是我的故事，感同身受',
            '音乐一起就起鸡皮疙瘩，太震撼了',
            '这才是真正的好音乐，值得反复听',
            '完美的一首歌，无可挑剔',
            '听了之后心情大好，感谢这首歌',
            '永远的经典，无法超越'
        ]
        
        # 中立评论模板 - 更真实自然
        self.neutral_comments = [
            '这首歌还可以，偶尔听听不错',
            '旋律挺抓耳的，但歌词一般',
            '第一次听感觉还好，不算惊艳',
            '编曲挺用心的，但副歌有点平淡',
            '整体感觉还行，中规中矩吧',
            '歌词有点意思，但旋律一般',
            '传唱度挺高的，不过我听一般',
            '风格挺特别的，不是所有人都能接受',
            '节奏还不错，可以跟着打拍子',
            '整体来说还行，不算差也不算特别好',
            '第一次听没感觉，多听几遍还可以',
            '歌词写得还行，挺有想法的',
            '旋律比较舒缓，适合放松的时候听',
            '这首歌挺有名的，不过我不太常听',
            '偶尔在店里听到，感觉还可以',
            '风格有点特别，需要慢慢品味',
            '编曲不错，演唱也还行',
            '整体感觉一般，但也不难听',
            '歌词有点深奥，不太懂什么意思',
            '旋律还算不错，值得一听',
            '不是特别喜欢，但也不讨厌',
            '听着还行，能打发时间',
            '节奏挺稳的，适合开车听',
            '这首歌挺火的，确实有它的道理',
            '偶尔听听还不错，不用太认真'
        ]
        
        # 消极评论模板 - 更具体真实
        self.negative_comments = [
            '不太喜欢这种风格，感觉有点吵',
            '旋律太单调了，听不出什么感觉',
            '歌词有点尴尬，不太能接受',
            '副歌部分太突兀了，破坏整体感觉',
            '这首歌真的欣赏不来，不太对胃口',
            '节奏太乱了，听着不舒服',
            '编曲感觉很廉价，没什么质感',
            '歌词写得太直白，缺乏意境',
            '演唱有点生硬，感情不够投入',
            '整体感觉很一般，浪费时间',
            '听了一半就不想听了，有点无聊',
            '这首歌真的不是我的菜',
            '旋律太老套了，没什么新意',
            '歌词和旋律不太搭，有点奇怪',
            '感觉这首歌被过誉了，没那么好',
            '节奏太慢了，听得犯困',
            '编曲太简单了，不够丰富',
            '副歌部分太洗脑了，有点烦',
            '整体感觉很平淡，没什么亮点',
            '歌词有点不知所云，看不懂',
            '演唱技巧一般，没什么特色',
            '这首歌火得莫名其妙，不理解',
            '感觉在模仿别人，缺乏原创性',
            '听一遍就够了，不会再听第二遍',
            '整体感觉很失望，期待太高了'
        ]
    
    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                song_id TEXT,
                song_name TEXT,
                artist TEXT,
                user_id TEXT,
                user_name TEXT,
                comment TEXT,
                likes INTEGER,
                comment_time TEXT,
                location TEXT,
                lat REAL,
                lng REAL,
                sentiment TEXT
            )
        ''')
        self.conn.commit()
    
    def generate_mock_data(self, comments_per_song=100):
        # 清空现有数据
        self.cursor.execute("DELETE FROM comments")
        
        for song in self.songs:
            print(f"正在生成歌曲 {song['name']} - {song['artist']} 的模拟数据")
            
            for i in range(comments_per_song):
                user_id = f"user_{random.randint(10000, 99999)}"
                user_name = f"用户{random.randint(1000, 9999)}"
                
                # 随机选择情感类型：60%积极，30%中立，10%消极
                rand = random.random()
                if rand < 0.6:
                    comment = random.choice(self.positive_comments)
                    sentiment = '积极'
                elif rand < 0.9:
                    comment = random.choice(self.neutral_comments)
                    sentiment = '中立'
                else:
                    comment = random.choice(self.negative_comments)
                    sentiment = '消极'
                
                likes = random.randint(0, 500)
                
                # 生成随机时间（过去一年内）
                random_days = random.randint(0, 365)
                random_seconds = random.randint(0, 86400)
                comment_time = time.strftime('%Y-%m-%d %H:%M:%S', 
                    time.localtime(time.time() - random_days * 86400 - random_seconds))
                
                # 随机选择城市
                city, lat, lng = random.choice(self.cities)
                
                sql = """
                    INSERT INTO comments (song_id, song_name, artist, user_id, user_name, comment, likes, comment_time, location, lat, lng, sentiment)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """
                self.cursor.execute(sql, (song['id'], song['name'], song['artist'], user_id, user_name, comment, likes, comment_time, city, lat, lng, sentiment))
            
            self.conn.commit()
            print(f"成功生成 {comments_per_song} 条评论数据")
        
        print("所有模拟数据生成完成！")
    
    def close(self):
        self.conn.close()

if __name__ == '__main__':
    generator = MockDataGenerator()
    generator.generate_mock_data(comments_per_song=100)
    generator.close()
