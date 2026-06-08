import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb
result = pd.read_csv("USA_Housing.csv")
print(result.info())
print(result.head())
#data = sb.load_dataset("USA_Housing.csv")
#print(result.head())
sb.histplot(data = result, x = "Avg. Area Income", bins = 5)
plt.show()
print(result.columns)
print(result.describe())