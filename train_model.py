import pandas as pd
import re
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score

def extract_features(url):
    """
    Extract ONLY lexical features from the raw URL string.
    No web scraping or external requests are used.
    """
    if not isinstance(url, str):
        url = str(url)
    
    features = {}
    
    # 1. URL length
    features['url_length'] = len(url)
    
    # 2. Presence of '@'
    features['has_at'] = 1 if '@' in url else 0
    
    # 3. Presence of '-'
    features['has_dash'] = 1 if '-' in url else 0
    
    # 4. Number of subdirectories
    features['num_subdirs'] = url.count('/')
    
    # 5. Use of IP address
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
    features['has_ip'] = 1 if ip_pattern.search(url) else 0
    
    # 6. Count of dots (.)
    features['num_dots'] = url.count('.')
    
    # 7. Count of digits
    num_digits = sum(c.isdigit() for c in url)
    features['num_digits'] = num_digits
    
    # 8. Count of alphabets
    num_alphas = sum(c.isalpha() for c in url)
    features['num_alphas'] = num_alphas
    
    # 9. Ratio of digits to alphabets
    features['digit_alpha_ratio'] = num_digits / num_alphas if num_alphas > 0 else 0
    
    # 10. Count of special characters
    num_special = sum(not c.isalnum() for c in url)
    features['num_special_chars'] = num_special
    
    # 11. Presence of 'http'/'https'
    features['has_http'] = 1 if 'http:' in url else 0
    features['has_https'] = 1 if 'https:' in url else 0
    
    # 12. Count of subdomains
    domain_match = re.search(r'//([^/]+)', url)
    if domain_match:
        domain = domain_match.group(1)
        features['num_subdomains'] = max(0, domain.count('.') - 1)
        # 13. Domain length
        features['domain_length'] = len(domain)
    else:
        domain_approx = url.split('/')[0]
        features['num_subdomains'] = max(0, domain_approx.count('.') - 1)
        features['domain_length'] = len(domain_approx)
        
    # 14. Checking for suspicious words
    suspicious_words = ['login', 'secure', 'update', 'bank', 'account', 'verify', 'free', 'signin', 'admin']
    features['has_suspicious_words'] = 1 if any(word in url.lower() for word in suspicious_words) else 0
    
    return pd.Series(features)

def main():
    print("Loading full dataset...")
    # 1. Data Loading
    df = pd.read_csv('URL dataset.csv')
    
    print("Extracting lexical features for all rows (this may take a few minutes)...")
    # 2. Feature Engineering
    features_df = df['url'].apply(extract_features)
    X = features_df
    
    # Encode target labels
    le = LabelEncoder()
    y = le.fit_transform(df['type'])
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Model Training & Comparison
    models = {
        'LogisticRegression': LogisticRegression(max_iter=1000),
        'DecisionTreeClassifier': DecisionTreeClassifier(random_state=42),
        'RandomForestClassifier': RandomForestClassifier(random_state=42),
        'XGBClassifier': XGBClassifier(random_state=42, eval_metric='logloss')
    }
    
    results = []
    
    print("Training models...")
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        rec = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        
        results.append({
            'Model': name,
            'Accuracy': acc,
            'Precision': prec,
            'Recall': rec
        })
        
        # 5. Export ONLY the RandomForestClassifier
        if name == 'RandomForestClassifier':
            with open('model.pkl', 'wb') as f:
                pickle.dump(model, f)
                
    # 4. Terminal Output
    print("\nModel Comparison Table:")
    print("-" * 65)
    print(f"{'Model':<25} | {'Accuracy':<10} | {'Precision':<10} | {'Recall':<10}")
    print("-" * 65)
    for res in results:
        print(f"{res['Model']:<25} | {res['Accuracy']:.4f}     | {res['Precision']:.4f}     | {res['Recall']:.4f}")
    print("-" * 65)
    print("\nSaved RandomForestClassifier successfully as 'model.pkl'.")

if __name__ == '__main__':
    main()
