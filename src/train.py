import numpy as np
import pandas as pd
from sklearn.datasets import make_regression
print("imported libraries")

x,y=make_regression(n_samples=100,n_features=2,n_targets=1)

print(x)
print("----------------------------------------------------------------")
print(y)
# pd.read_csv("")

