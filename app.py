from flask import Flask, request, render_template
import pandas as pd
import warnings
import pickle
warnings.filterwarnings('ignore')
from train_model import extract_features

# Load the trained model from the current directory
with open("model.pkl", "rb") as file:
    gbc = pickle.load(file)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form["url"]
        
        # 1. Extract lexical features using the imported function
        features = extract_features(url)
        
        # 2. Convert features to DataFrame for prediction
        x = pd.DataFrame([features])
        
        # 3. Predict class and probabilities
        y_pred = gbc.predict(x)[0]
        
        # LabelEncoder alphabetically sorts: 0 = 'legitimate', 1 = 'phishing'
        y_pro_non_phishing = gbc.predict_proba(x)[0, 0]
        y_pro_phishing = gbc.predict_proba(x)[0, 1]
        
        # Create prediction string based on result
        if y_pred == 1:
            pred = "Phishing Website"
        else:
            pred = "Legitimate Website"
            
        # Explainability Logic
        reasons = []
        if features.get('use_of_ip', 0) == 1:
            reasons.append('🔴 Red Flag: Uses an IP address instead of a trusted domain name to hide identity.')
        if features.get('count_@', 0) > 0 or '@' in url:
            reasons.append('🔴 Red Flag: Contains an "@" symbol, which is often used to redirect browsers secretly.')
        if features.get('url_length', len(url)) > 75 or len(url) > 75:
            reasons.append('🔴 Red Flag: URL is suspiciously long, which is common in phishing attacks.')
        
        suspicious_keywords = ['login', 'update', 'secure', 'bank']
        if any(keyword in url.lower() for keyword in suspicious_keywords):
            reasons.append('🔴 Red Flag: Uses manipulative keywords often found in scams.')
            
        if not reasons:
            reasons.append('🟢 Positive: URL structure looks standard and clean.')

        # Format features for display
        features_dict = {}
        for k, v in features.items():
            if isinstance(v, float):
                features_dict[k] = round(v, 2)
            else:
                features_dict[k] = v
            
        # Ensure routing matches existing HTML templates (xx expects legitimate probability)
        return render_template('index.html', xx=round(y_pro_non_phishing, 2), url=url, prediction_text=pred, features=features_dict, reasons=reasons)
    
    return render_template("index.html", xx=-1)

if __name__ == "__main__":
    app.run(debug=True)