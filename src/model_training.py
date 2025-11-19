from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

def split_data(X, y):
    return train_test_split(X, y, test_size=0.15, random_state=42)

def train_model(X_train, y_train):
    model = XGBClassifier(max_depth=4, n_estimators=150, learning_rate=0.1)
    model.fit(X_train, y_train)
    return model
