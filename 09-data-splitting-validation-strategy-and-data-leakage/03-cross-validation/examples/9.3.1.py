from sklearn.model_selection import StratifiedKFold
from collections import Counter
y = [0]*6 + [1]*6
for train, valid in StratifiedKFold(n_splits=3, shuffle=True, random_state=7).split([[i] for i in range(12)],y):
    print(len(train), Counter(y[i] for i in valid))
