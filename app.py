from pathlib import Path
import math
import pickle
import pandas as pd
from flask import Flask, render_template, request, jsonify
from analytics import passenger_data

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16384
# Only load the trusted, bundled model; pickle is unsafe for untrusted files.
with (Path(__file__).parent / 'titanic_model.pkl').open('rb') as f:
    model = pickle.load(f)
FEATURES = ['Pclass','Sex','Age','SibSp','Parch','Fare','Embarked']
DEFAULT = dict(pclass=3, sex='male', age=28, sibsp=0, parch=0, fare=7.25, embarked='S')

def calculate(data):
    pclass, sibsp, parch = (int(data[k]) for k in ('pclass','sibsp','parch'))
    age, fare = (float(data[k]) for k in ('age','fare'))
    sex, port = data['sex'], data['embarked']
    if pclass not in (1,2,3) or sex not in ('male','female') or port not in ('S','C','Q') or not (0 <= sibsp <= 8 and 0 <= parch <= 9 and math.isfinite(age) and 0 <= age <= 100 and math.isfinite(fare) and 0 <= fare <= 600):
        raise ValueError('Enter valid passenger details within the indicated ranges.')
    # Assumed alphabetical label encoding; verify against original training notebook.
    row = [pclass, {'female':0,'male':1}[sex], age, sibsp, parch, fare, {'C':0,'Q':1,'S':2}[port]]
    X = pd.DataFrame([row], columns=FEATURES)
    prob = float(model.predict_proba(X)[0, list(model.classes_).index(1)])
    pred = int(model.predict(X)[0])
    factors = [{'name':name,'value':round(float(c*v),3)} for name,c,v in zip(FEATURES, model.coef_[0], row)]
    return dict(prediction=pred, probability=round(prob*100,2), factors=factors, intercept=round(float(model.intercept_[0]),3))

@app.get('/')
def index():
    return render_template('index.html', values=DEFAULT, result=None)

@app.post('/predict')
def predict():
    data = request.get_json(silent=True) if request.is_json else request.form.to_dict()
    try:
        result = calculate(data or {})
    except (ValueError, TypeError, KeyError, OverflowError):
        msg = 'Please enter valid values for all seven passenger attributes.'
        if request.is_json: return jsonify(error=msg), 400
        return render_template('index.html', values=DEFAULT, result=None, error=msg), 400
    if request.is_json: return jsonify(result)
    return render_template('index.html', values=data, result=result)

@app.get('/analytics')
def analytics():
    return render_template('analytics.html', passengers=passenger_data())

@app.get('/health')
def health():
    return jsonify(status='ok')

if __name__ == '__main__':
    app.run()
