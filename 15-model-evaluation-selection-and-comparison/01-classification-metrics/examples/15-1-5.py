p = 0.25
alert=2*(1-p)
silent=8*p
print('alert' if alert<silent else 'silent')
