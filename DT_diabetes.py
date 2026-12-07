
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score as R2
from sklearn.pipeline import Pipeline as pipe
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer


X, y = load_diabetes(return_X_y=True, as_frame=True)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)

preprocessor = ColumnTransformer(transformers=[("scaler", StandardScaler(), X.columns)])
DT_model = pipe(steps=[("preprocessor", preprocessor), ("regressor", DecisionTreeRegressor(criterion="squared_error", max_depth=3))])
DT_model.fit(X_train, y_train)

pred = DT_model.predict(X_test)
for i in pred:
    print(f"{i:.2f}")

print(f"R2 score: {R2(y_test, pred):.2f}")





