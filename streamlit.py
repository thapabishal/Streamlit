import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt


tips = sns.load_dataset('tips')
st.title('Tips Dashboard')
st.markdown('Data is filtered by Gender and Smoke')

st.sidebar.header('Filter Options')
gender_filter = st.sidebar.multiselect('Select the Gender ', tips['sex'].unique())
smoker_filter = st.sidebar.multiselect('Is smoker ', tips['smoker'].unique())

tips_filtered= tips[(tips['sex'].isin(gender_filter)) & (tips['smoker'].isin(smoker_filter))]
