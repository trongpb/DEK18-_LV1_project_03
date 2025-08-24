import pandas as pd
from collections import Counter

df = pd.read_csv(r'C:\Data-Unigap\Project\Project3\tmdb-movies.csv')
# clensing
# Chỉ giữ dòng bắt đầu bằng "tt" và theo sau là số
df = df[df['imdb_id'].str.match(r'^tt\d+$', na=False)]
# xóa dòng không phải là số
cols = ['id', 'popularity','budget','revenue','runtime','vote_count','vote_average','release_year','budget_adj','revenue_adj']  # danh sách các cột cần kiểm tra
for col in cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')
df = df.dropna(subset=cols)

# xóa popularity có giá trị >99000000
df = df[df["popularity"] <= 99000000]

# Regex kiểm tra URL có http/https/ftp hoặc bắt đầu bằng www.
pattern = r'^(https?|ftp)://[^\s/$.?#].[^\s]*$|^www\.[^\s]+$'
# Giữ lại dòng đúng định dạng URL
df = df[df['homepage'].str.match(pattern, na=False)]

# Giữ lại các dòng mà cast,director bắt đầu bằng chữ cái (chữ cái Latin chuẩn)
df = df[df['cast'].astype(str).str.match(r'^[A-Za-z]')]
df = df[df['director'].astype(str).str.match(r'^[A-Za-z]')]

# Câu 1:Sắp xếp các bộ phim theo ngày phát hành giảm dần rồi lưu ra một file mới
# định dang ngày yyyy/mm/dd
# df['release_date'] = pd.to_datetime(df['release_date'], format='mixed')
# df['day'] = df['release_date'].dt.day        # Ngày
# df['month'] = df['release_date'].dt.month    # Tháng
# df = df.sort_values(by=['release_year','month','day'],ascending=False)
# df.to_csv(r'C:\Data-Unigap\Project\Project3\1.csv', index=False, encoding='utf-8')

# Câu 2:Lọc ra các bộ phim có đánh giá trung bình trên 7.5 rồi lưu ra một file mới
# df["vote_average"] = df["vote_average"].astype(float)
# df = df[df["vote_average"] > 7.5]
# df.to_csv(r'C:\Data-Unigap\Project\Project3\2.csv', index=False, encoding='utf-8')
# Câu 3: Tìm ra phim nào có doanh thu cao nhất và doanh thu thấp nhất

# df = df[df["revenue"] > 0]
# df = df.sort_values(by=['revenue'],ascending=False)
# df_chon_cot = df[['revenue', 'original_title']]
# df["revenue"] = df["revenue"].apply(lambda x: f"{x:,.2f}")  # Thêm dấu phẩy và làm tròn
# print(df_chon_cot.head(1))
# print(df_chon_cot.tail(1))
# pd.set_option('display.max_columns', None)
# Câu 4 Tính tổng doanh thu tất cả các bộ phim
# tong = df['revenue'].sum()
# formatted = '{:,.0f}'.format(tong)
# print(formatted)

# 5. Top 10 bộ phim đem về lợi nhuận cao nhất

# df['profit_adj'] = df['revenue_adj'] - df['budget_adj']
# df['profit_adj'] = df['profit_adj'].apply(lambda x: '{:,.0f}'.format(x))
# df = df.sort_values(by=['profit_adj'],ascending=False)
# df_chon_cot = df[['original_title','profit_adj']]
# df_chon_cot = df_chon_cot.reset_index(drop=True)
# print(df_chon_cot.head(10))

# 6. Đạo diễn director nào có nhiều bộ phim nhất và diễn viên cast nào đóng nhiều phim nhất
# expand=True tách nhiều cột
df_split = df['director'].str.split('|')
flat_tags = [tag for sublist in df_split.dropna() for tag in sublist]
tag_counts = Counter(flat_tags)
print('Director có nhiều bộ phim nhất:',tag_counts.most_common(1))

df_split = df['cast'].str.split('|')
flat_tags = [tag for sublist in df_split.dropna() for tag in sublist]
tag_counts = Counter(flat_tags)
print('Cast đóng nhiều phim nhất:',tag_counts.most_common(1))

# 7. Thống kê số lượng phim theo các thể loại. Ví dụ có bao nhiêu phim thuộc thể loại Action, bao nhiêu thuộc thể loại Family, ….
df_split = df['genres'].str.split('|')
flat_tags = [tag for sublist in df_split.dropna() for tag in sublist]
tag_counts = Counter(flat_tags)
print('Thống kê số lượng phim theo các thể loại:',tag_counts.most_common())

