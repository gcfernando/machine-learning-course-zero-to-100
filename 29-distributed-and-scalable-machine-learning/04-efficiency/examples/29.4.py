hourly_price = 2.
seconds = 1800.
completed = 1000
cost = hourly_price*seconds/3600
print(cost, cost/completed)
failed_seconds = 300.
print("including retry",hourly_price*(seconds+failed_seconds)/3600)
