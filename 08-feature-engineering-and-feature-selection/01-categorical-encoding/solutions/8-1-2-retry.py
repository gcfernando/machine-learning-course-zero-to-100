from sklearn.preprocessing import OrdinalEncoder
query = "Urgent"
encoder=OrdinalEncoder(categories=[["Low","Medium","High"]],handle_unknown="use_encoded_value",unknown_value=-1)
encoder.fit([["Low"],["High"]])
print(int(encoder.transform([[query]])[0,0]))
