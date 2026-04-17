import streamlit as st
import numpy
import pandas

st.title("My application")
st.write("Below is our data of Employees")

data1=pandas.DataFrame({"Emp_id":[101,102,103,104],
                        "Emp_name":["Sachin","Rahul","Virat","Yash"]})
st.write(data1)
data2=pandas.DataFrame(numpy.random.randn(25,3),columns=["A","B","C"])
st.line_chart(data2)