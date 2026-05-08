import joblib

lr=joblib.load('src/model.pkl')

print("model loaded")

x_new=[[0.43901219, 1.32429917]]

print("prediction",lr.predict(x_new))