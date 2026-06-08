import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb
result = pd.read_csv("USA_Housing.csv")
sb.heatmap(result.select_dtypes(include = [np.number]).corr(), annot = True)
plt.show()