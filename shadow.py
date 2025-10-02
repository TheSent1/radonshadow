import streamlit as st
import pandas as pd
import plotly.express as px
st.title('RadonShadow')
uploaded = st.file_uploader('Upload radon logs CSV')
if uploaded:
    df = pd.read_csv(uploaded)
    st.dataframe(df)
    fig = px.histogram(df, x='level_pcil', title='Radon Levels Distribution')
    st.plotly_chart(fig)
    high_risk = df[df['level_pcil'] > 4.0]
    st.warning(f'{len(high_risk)} units >4.0 pCi/L - Action needed!')
    if st.button('Export Report'):
        st.download_button('Download', df.to_csv(), 'radon_report.csv')