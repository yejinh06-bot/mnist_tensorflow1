# score_analysis.py
import pandas as pd

# 학생 성적 데이터
data = {
    'Name': ['Yejin', 'Seohyun', 'Suhyun'],
    'Score': [95, 88, 92]
}
# 데이터프레임 생성
df = pd.DataFrame(data)

# 1. 'Score' 열의 평균 계산
# 2. 결과 출력 (예: 평균 점수: 91.67)
average = df['Score'].mean
print(f"평균 점수: {average}")