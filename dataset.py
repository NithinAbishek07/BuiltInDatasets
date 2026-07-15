# from sklearn.datasets import load_breast_cancer
# import pandas as pd

# #load the dataset
# data = load_breast_cancer()

# #convert to a pandas dataframe
# df = pd.DataFrame(data.data, columns = data.feature_names)

# #add the target column(0 = malignant, 1 = benign)
# df['target'] = data.target

# #display the data as a table
# print(df.head())

import pandas as pd

df = pd.read_csv("book.csv")
print(df)