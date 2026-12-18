import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.title('Customer Retention Intelligence')
artifact = joblib.load(Path(__file__).parent / 'churn_model.joblib')
st.caption('Selected model: ' + artifact['name'])
with st.form('customer'):
    values = {}
    for name, info in artifact['features'].items():
        values[name] = st.number_input(name, min_value=info['min'], max_value=info['max'], value=info['default'])
    submitted = st.form_submit_button('Predict churn')
if submitted:
    row = pd.DataFrame([values])
    score = artifact['model'].predict_proba(row)[0, 1]
    st.metric('Model churn score', f'{score:.1%}')
    st.write('Flag for retention review' if score >= artifact['threshold'] else 'Not flagged')
    st.caption('Decision-support estimate; not a calibrated probability or guaranteed outcome.')
