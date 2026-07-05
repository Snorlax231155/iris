import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

def train():
    print("Loading classic Iris dataset...")
    iris = load_iris()
    
    # Create a DataFrame
    X = pd.DataFrame(iris.data, columns=[
        'sepal_length',
        'sepal_width',
        'petal_length',
        'petal_width'
    ])
    y = iris.target
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train random forest classifier
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    print("Training Random Forest Classifier...")
    model.fit(X_train, y_train)
    
    train_accuracy = model.score(X_train, y_train)
    test_accuracy = model.score(X_test, y_test)
    print(f"Training Accuracy: {train_accuracy:.4f}")
    print(f"Testing Accuracy: {test_accuracy:.4f}")
    
    # Save target names as metadata along with model pipeline
    model_data = {
        'model': model,
        'target_names': list(iris.target_names)
    }
    
    joblib.dump(model_data, 'iris_model.joblib')
    print("Model and target metadata saved to iris_model.joblib")

if __name__ == '__main__':
    train()
