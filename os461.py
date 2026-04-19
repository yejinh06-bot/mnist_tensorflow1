import numpy as np

scores = [75, 82, 90, 66, 100, 95, 40, 88]
high_scores =[]

for s in scores:
    if s >=80:
        high_scores.append(s)

result = (sum(high_scores) / len(high_scores))
print(f"{result:.2f}")

