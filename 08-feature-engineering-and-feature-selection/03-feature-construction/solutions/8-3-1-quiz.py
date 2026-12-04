query = 13
if type(query) is not int or not 0<=query<=60:
    raise ValueError("age must be an integer from 0 to 60")
if query<=12:
    label="Child"
elif query<=19:
    label="Teen"
else:
    label="Adult"
print(label)
