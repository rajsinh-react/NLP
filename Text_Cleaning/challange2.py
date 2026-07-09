import streamlit as st
import re

st.title("URL and Email cleaner")

text =st.text_area("Enter text with URLs or Emails")

remove_url = st.checkbox("Remove Url")
remove_email = st.checkbox('Remove Email')

if st.button('clean Text'):
    result = text
    
    if remove_url:
        result = re.sub(r"http\S+|www\S+","",result)
        
    if remove_email:
        result= re.sub(r"\S+@\S+","",result)
        
    st.subheader("clean Text:")
    st.write(result)