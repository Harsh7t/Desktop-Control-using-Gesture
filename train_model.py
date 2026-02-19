import pandas as pd
import pickle
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

DATA_FILE = 'gesture_data.csv'
MODEL_FILE = 'gesture_model.p'

def train():
    print("Loading data...")
    try:
        df = pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        print("Error: gesture_data.csv not found. Run collect_data.py first.")
        return

    if df.empty:
        print("Error: Dataset is empty.")
        return

    X = df.drop('label', axis=1)
    y = df['label']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=True, stratify=y)
    
    print(f"Training on {len(X_train)} samples...")
    
    model = RandomForestClassifier(n_estimators=100, random_state=100)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    
    with open(MODEL_FILE, 'wb') as f:
        pickle.dump(model, f)
        
    print(f"Model saved to {MODEL_FILE}")

if __name__ == "__main__":
    train()
