import pandas as pd, numpy as np

dataset = pd.read_csv("lesson8/Data.csv")

print(dataset.isna().sum())

# Filling null values with a mean

from sklearn.impute import SimpleImputer

imputer = SimpleImputer(missing_values=np.nan, strategy="mean")

imputer.fit(dataset.iloc[:, 1:3])

dataset.iloc[:,1:3] = imputer.transform(dataset.iloc[:, 1:3])

print(dataset)

# Seperating features and target

'''
Features:
        - Country
        - Age
        - Salary
    Target:
        - Purchased
'''

X = dataset.iloc[:, 0:3]

y = dataset.iloc[:, 3]

# Encoding Categorical Data

from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer