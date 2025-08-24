import streamlit as st
import pickle
import numpy as np


pipe = pickle.load(open('pipe.pkl','rb'))
df = pickle.load(open('df.pkl','rb'))


st.set_page_config(page_title="💻 Laptop Price Predictor", layout="wide")

st.title("💻 Laptop Price Predictor")
st.markdown("### Find out the estimated price of a laptop based on its configuration 🚀")

st.write("---")


st.sidebar.header("🔧 Customize Your Laptop")


company = st.sidebar.selectbox('Brand', sorted(df['Company'].unique()))


laptop_type = st.sidebar.selectbox('Type', sorted(df['TypeName'].unique()))


ram = st.sidebar.selectbox('RAM (in GB)', [2,4,6,8,12,16,24,32,64])


weight = st.sidebar.number_input('Weight of the Laptop (kg)', min_value=0.5, max_value=5.0, step=0.1)


touchscreen = st.sidebar.radio('Touchscreen', ['No','Yes'])


ips = st.sidebar.radio('IPS Display', ['No','Yes'])


screen_size = st.sidebar.slider('Screen Size (inches)', 10.0, 18.0, 13.0)


resolution = st.sidebar.selectbox(
    'Screen Resolution',
    ['1920x1080','1366x768','1600x900','3840x2160',
     '3200x1800','2880x1800','2560x1600','2560x1440','2304x1440']
)


cpu = st.sidebar.selectbox('CPU', sorted(df['Cpu Brand'].unique()))


hdd = st.sidebar.selectbox('HDD (in GB)', [0,128,256,512,1024,2048])


ssd = st.sidebar.selectbox('SSD (in GB)', [0,8,128,256,512,1024])


gpu = st.sidebar.selectbox('GPU', sorted(df['Gpu brand'].unique()))


os = st.sidebar.selectbox('Operating System', sorted(df['OS'].unique()))

st.write("⬅️ Configure your laptop details in the sidebar")


if st.sidebar.button('💰 Predict Price'):
    
 
    touchscreen = 1 if touchscreen == "Yes" else 0
    ips = 1 if ips == "Yes" else 0

  
    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2) + (Y_res**2))**0.5 / screen_size


    query = np.array([company, laptop_type, ram, weight, touchscreen, ips, ppi, cpu, hdd, ssd, gpu, os])
    query = query.reshape(1, -1)

 
    predicted_price = int(np.exp(pipe.predict(query)[0]))


    st.success(f" The predicted price of this configuration is: **₹ {predicted_price:,.0f}**")
