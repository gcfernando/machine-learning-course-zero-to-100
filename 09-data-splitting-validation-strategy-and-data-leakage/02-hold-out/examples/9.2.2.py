from sklearn.model_selection import train_test_split
from collections import Counter
y = [0]*8 + [1]*4
train, test = train_test_split(list(range(12)), test_size=6, stratify=y, random_state=7)
print(Counter(y[i] for i in train))
print(Counter(y[i] for i in test))
