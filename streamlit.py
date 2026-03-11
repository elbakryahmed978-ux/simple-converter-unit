import streamlit as st
st.title("simple Unit conventer")
st.write("convert kilogram to pounds and celsius to fahrenheit!")
tab1 , tab2 = st.tabs(["weight(kg to lbs)" , "tempreture (c to f)"])
with tab1:
    st.header("Weight Converter")
    kg = st.number_input("Enter weight in kilogram (kg):" , step = 1.0)
    lbs = kg * 2.20462
    st.success(f"{kg} kg is equal to {lbs} lbs")

with tab2:
    st.header("Tempreture Converter")
    c = st.number_input("Enter celsius in fahrenheit (f):" , step = 1.0)
    f =  (c * 9/5) + 32
    st.info(f"{c} c is equal to {f} f")














