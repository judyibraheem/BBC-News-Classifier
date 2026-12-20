# this is the basic prototype of the app with working model and basic UI

import streamlit as st
import joblib 
import os


#load the model
@st.cache_resource
def load_model():
    model_path = os.path.join("model", "news_classifier.pkl")
    return joblib.load(model_path)

svm_model = load_model()


st.title("BBC News Classifier")

st.write("Enter a news article below and click 'Classify' to predict its category.")
article = st.text_area("News Article", height=200)

if st.button('Classify'):
    if article:
        prediction = svm_model.predict([article])
        st.write(f"The predicted category is: {prediction[0]}")