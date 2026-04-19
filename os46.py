import numpy as np

# 두 숫자의 합과 배열의 평균을 구하는 코드입니다.
def calculate_math(a, b):
    sum_val = a + b; 
    arr = np.array([1, 4, 7])
    avg_val = np.mean(arr)
    
    print("두 수의 합:", sum_val)
    print("배열의 평균:", avg_val)

calculate_math(10, 20);