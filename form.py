import streamlit as st
col1,col2 = st.columns(2) #两列用于比较
with col1:  #列1 未使用表单
    st.write("Outside a form")
    my_number = st.slider('Pick a number', 1, 10)
    my_color = st.selectbox('Pick a color', ['red','orange','green','blue','violet'])
    st.write("Result:")
    st.write(my_number)
    st.write(my_color)

with col2:   #列1 使用表单
    with st.form("my_form"):
        st.write("Inside a form")
        my_number = st.slider('Pick a number', 1, 10)
        my_color = st.selectbox('Pick a color', ['red','orange','green','blue','violet'])
        st.form_submit_button('Submit my picks')
    st.write("Result:")
    st.write(my_number)
    st.write(my_color)
