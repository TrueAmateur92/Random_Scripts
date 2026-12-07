from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import OrdinalEncoder, PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression, Lasso, Ridge
from sklearn.compose import ColumnTransformer, make_column_transformer
from sklearn.pipeline import Pipeline, make_pipeline
import pandas as pd
from sklearn.model_selection import GridSearchCV
from scipy.stats import randint
from sklearn.metrics import accuracy_score

data = [["West", "Excellent", 5500], ["Central", "Good", 4500],
        ["North", "Fair", 1700], ["Slum", "Poor", 600],["Upstate", "Good", 3800]]

df = pd.DataFrame(data, columns = ["Location", "Property Condition", "Price"])

X_train = df[["Location", "Property Condition"]]
y_train = df["Price"].values

rank = ["Poor", "Fair", "Good", "Excellent"]

preprocessor = make_column_transformer((OneHotEncoder(sparse_output=False, handle_unknown='ignore'),['Location']), 
                                       (OrdinalEncoder(categories=[rank]),['Property Condition']))
pipe = Pipeline([
    ('preprocessor', preprocessor), ('model', LinearRegression())
])
param_grid =[
    {'model': [Lasso(max_iter=10000)], 'model__alpha':(0.1,1,2,4)},
    {'model': [Ridge(max_iter=10000)], 'model__alpha':(0.1,1,2,4)}
]

grid_search = GridSearchCV(pipe, param_grid=param_grid, verbose=1, cv=3)
grid_search.fit(X_train, y_train)


new_data = pd.DataFrame([["Slum", "Good"],
                         ["Slum", "Excellent"],
                         ["Central", "Fair"],
                         ["West", "Poor"],
                         ["Upstate", "Poor"]],
                         columns = ["Location", "Property Condition"]
                        )
print(grid_search.best_params_)
print(grid_search.best_score_)
print(grid_search.best_estimator_)
print(grid_search.score(X_train, y_train))
predictions1 = grid_search.predict(new_data)


