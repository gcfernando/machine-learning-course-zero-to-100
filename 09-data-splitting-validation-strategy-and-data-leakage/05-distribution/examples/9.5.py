from statistics import mean
train_items = [1,2,3,4]
future_items = [5,6,7,8]
print("means", mean(train_items), mean(future_items))
print("outside training range", sum(x>max(train_items) for x in future_items), "of", len(future_items))
