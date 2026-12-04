request = ['centimetres-v2', 100]
unit,value=request
scale={'metres-v1':1,'centimetres-v2':100}
print(value/scale[unit] if unit in scale else 'reject')
