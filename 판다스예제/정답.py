# 판다스 예제 문제 정답
# 각 문제 위의 [슬라이드 번호]가 사용한 개념이에요.
# 타이타닉 문제(13~20)는 titanic.csv가 이 파일과 같은 폴더에 있어야 해요.

import pandas as pd

# ============================================================
# Part 1. 시리즈
# ============================================================

# 문제 1 [슬라이드 15, 16, 17] 시리즈 추가 / 삭제 / 수정
s = pd.Series([100, 200, 300], index=['월', '화', '수'])
s.loc['목'] = 400        # 추가: 없는 인덱스에 값을 넣으면 추가돼요
s.loc['화'] = 250        # 수정: 있는 인덱스에 값을 넣으면 바뀌어요
s = s.drop('월')         # 삭제: drop은 원본을 안 바꿔서 다시 담아야 해요
print(s)

# 문제 2 [슬라이드 18, 20] 인덱스 기준 연산 / 브로드캐스팅
a = pd.Series([10, 20, 30], index=['사과', '배', '귤'])
b = pd.Series([1, 2, 3], index=['귤', '사과', '배'])
print(a + b)             # 순서가 아니라 같은 인덱스끼리 더해요 (사과 10+2=12)
print(a * 1.1)           # 숫자 하나와 연산하면 모든 값에 적용돼요

# 문제 3 [슬라이드 12, 13] loc 슬라이싱 vs iloc 슬라이싱
s = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
print(s.loc['b':'d'])    # loc(인덱스 이름): 끝 'd'를 포함해요 → 3개
print(s.iloc[1:3])       # iloc(행 번호): 끝 3을 포함하지 않아요 → 2개

# ============================================================
# Part 2. 데이터프레임 (성적 데이터)
# ============================================================
df = pd.DataFrame({'이름': ['민수', '지영', '철수', '수진', '영호'],
                   '반': ['A', 'B', 'A', 'B', 'A'],
                   '국어': [85, 92, None, 78, 66],
                   '영어': [70, None, 88, 95, 80],
                   '수학': [90, 85, 77, None, 60]})

# 문제 4 [슬라이드 42] isnull()
print(df.isnull().sum())   # True를 1로 세서 컬럼별 결측치 개수가 나와요

# 문제 5 [슬라이드 40] dropna()
print(df.dropna()['이름'])  # 기본값은 axis=0(행), how='any'(하나라도 NaN이면 삭제)

# 문제 6 [슬라이드 41] fillna()
print(df.fillna(0))
print(df['국어'].fillna(df['국어'].mean()))   # 국어 평균 80.25로 채워요

# 문제 7 [슬라이드 37, 41] 컬럼 추가
df2 = df.fillna(0)
df2['총점'] = df2['국어'] + df2['영어'] + df2['수학']
df2['평균'] = df2['총점'] / 3
print(df2)
# fillna(0)를 안 하면 NaN이 섞인 행의 총점이 NaN이 돼요

# 문제 8 [슬라이드 39] drop()
print(df.drop('영어', axis=1))      # axis=1: 열 삭제
print(df.drop(index=2, axis=0))     # axis=0: 행 삭제
# inplace=True를 쓰면 원본이 바뀌어요. 문제 조건 때문에 안 썼어요

# 문제 9 [슬라이드 46] rename()
print(df.rename(columns={'국어': 'KOR', '영어': 'ENG', '수학': 'MATH'}))

# 문제 10 [슬라이드 38] _append()
new = pd.DataFrame({'이름': ['하늘'], '반': ['B'], '국어': [88], '영어': [91], '수학': [79]})
print(df._append(new, ignore_index=True))   # ignore_index=True → 행 번호가 5로 이어져요
# 판다스 3.0 이상에서는 _append가 없어서 에러가 나요. 그때는 이렇게 써요:
# print(pd.concat([df, new], ignore_index=True))

# 문제 11 [슬라이드 52, 53, 35] set_index / reset_index
df3 = df.set_index('이름')
print(df3.loc['수진', '영어'])   # 인덱스가 이름이라 loc[이름, 컬럼]으로 꺼낼 수 있어요
print(df3.reset_index())         # 이름이 다시 컬럼으로, 행 번호는 0부터

# 문제 12 [슬라이드 67, 68] pd.merge()
club = pd.DataFrame({'이름': ['민수', '지영', '하늘'], '동아리': ['축구', '밴드', '독서']})
print(pd.merge(df, club, on='이름', how='inner'))   # 교집합: 민수, 지영
print(pd.merge(df, club, on='이름', how='outer'))   # 합집합: 6명, 없는 값은 NaN

# ============================================================
# Part 3. 타이타닉 데이터
# ============================================================
titanic = pd.read_csv('titanic.csv')

# 문제 13 [슬라이드 50, 51] select_dtypes / columns.str.startswith
print(titanic.select_dtypes('number').columns)
print(titanic.loc[:, titanic.columns.str.startswith('S')].head(3))
# loc[:, 조건] → 행은 전부(:), 열은 조건이 True인 것만

# 문제 14 [슬라이드 69] value_counts()
print(titanic['Embarked'].value_counts(dropna=False))   # dropna=False → NaN도 세요

# 문제 15 [슬라이드 59, 58] describe() / tail()
print(titanic['Fare'].describe())
print(titanic.tail(3))

# 문제 16 [슬라이드 62, 35] idxmin()
print(titanic.loc[titanic['Age'].idxmin(), ['Name', 'Age']])
# idxmin()은 가장 작은 값의 '인덱스'(803)를 돌려줘요 → loc로 그 행을 꺼내요

# 문제 17 [슬라이드 61, 31, 58] 두 기준 정렬
print(titanic.sort_values(by=['Pclass', 'Fare'], ascending=[True, False])
      [['Name', 'Pclass', 'Fare']].head())
# by와 ascending을 같은 순서의 리스트로 줘요

# 문제 18 [슬라이드 71, 72, 74, 62] 문자열 처리
t2 = titanic.copy()                         # 원본을 건드리지 않으려고 복사 (슬라이드 55)
t2['이름길이'] = t2['Name'].str.len()
print(t2.loc[t2['이름길이'].idxmax(), 'Name'])

print(titanic['Sex'].str.upper().head(3))

print(titanic['Sex'].str.replace('female', '여').str.replace('male', '남').value_counts())
# 함정: male을 먼저 바꾸면 'female' 안의 'male'도 바뀌어서 'fe남'이 돼요
#       → 긴 단어(female)를 먼저 바꿔야 해요

# 문제 19 [슬라이드 77, 76] str.strip() / str.cat()
d = pd.DataFrame({'성': [' 김', '이 ', ' 박 '], '이름': ['민수', '지영', '철수']})
d['성'] = d['성'].str.strip()
d['성명'] = d['성'].str.cat(d['이름'])     # sep=' '를 주면 '김 민수'처럼 띄워져요
print(d)

# 문제 20 [슬라이드 64, 65, 69] 종합
print(titanic.groupby('Sex')['Survived'].mean())   # 0/1의 평균 = 생존율
print(titanic['Survived'].value_counts())
