import streamlit as st
import pandas as pd
import numpy as np
st.title('Streamlit Demo')
# st.write('This is a simple Streamlit demo.')
# st.text('You can write text')

# name =st.text_input('Enter your name')
# if st.button('Greet'):
#     st.success(f'Hello, {name}!')

# df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
# st.line_chart(df)
# st.bar_chart(df)
# st.sidebar.title('Slider Demo')
# st.image("A:\ScreenShots_Here\catlog.png",caption="sample")
# st.video("https://www.youtube.com/results?search_query=python")

# uploaded_file = st.file_uploader("upload a csv file", type="csv")
# if uploaded_file:
#     pd.read_csv(uploaded_file)
#     st.dataframe(df)

# st.title("text and markdown demo")
# st.header("This is a header")
# st.subheader("This is a subheader")
# st.markdown("This is a **markdown** text with *bold* and `code`.[link](https://www.streamlit.io/)")

# st.code("for i in range(5):\n    print(i)", language="python")
# st.text_input("what is your name")
# st.text_area("Write Something")
# st.slider("choose a range",0,100)
# st.number_input("Pick a number",min_value=0,max_value=100)
# st.selectbox("Select a fruit",['Mango','Apple','Grapes','Chiku'])
# st.multiselect("Choose toppings",['chees','tomato','olives'])
# st.radio("Pick one",["option A","option b"])
# st.checkbox("I agree to terms")

# if st.button("Click me"):
#     st.success("Button clicked!")

# option=st.radio("chooes view",["show chart","show table"])
# if option=="show chart":
#     st.write("chart would be appear here")
# else:
#     st.write("table would be appear here")

with st.form("Login form"):
    username=st.text_input("Username")
    password=st.text_input("Password",type="password")
    submitted=st.form_submit_button("Login")
    if submitted:
        st.success(f"Welcome, {username}!")