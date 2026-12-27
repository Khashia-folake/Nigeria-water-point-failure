from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

# load the saved model and column list
folder = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(folder / "water_model.joblib")
features = joblib.load(folder / "features.joblib")

# get the column types, choices and typical values from the model
prep = model.named_steps["preprocess"]
num_cols = list(prep.transformers_[0][2])
cat_cols = list(prep.transformers_[1][2])
medians = prep.named_transformers_["num"].named_steps["imputer"].statistics_
choices = prep.named_transformers_["cat"].named_steps["ohe"].categories_

st.title("Water Point Failure Risk")
st.write("Enter the details of a water point.")

values = {}
for col, options in zip(cat_cols, choices):
    values[col] = st.selectbox(col, list(options))
for col, typical in zip(num_cols, medians):
    values[col] = st.number_input(col, value=float(typical))

if st.button("Check risk"):
    row = pd.DataFrame([values])[features]
    row = row.astype({c: object for c in cat_cols})
    risk = model.predict_proba(row)[0, 1]
    st.metric("Risk score (0 to 1)", round(float(risk), 2))
    if risk >= 0.5:
        st.error("Higher risk: inspect this water point.")
    else:
        st.success("Lower risk.")
    st.caption("A guide only, not proof. Confirm with a field visit.")