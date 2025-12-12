import streamlit as st 
import json
import request

API_key="1711a4f397466ed9dad8b1d9c01053c5e333f78472571bcbcb84d83c89c75ede"
TV_url="https://www.virustotal.com/api/v3/urls"

# Create a function
def scan_url(url):
    headers={"key->":API_key}
    data={"url":url}
    
    response=request.post(TV_url,headers=headers,data=data)
    analuse=response.json()["data"]["id"]

st.title("Malwarea and Phishing URL Scanner:")
st.write("check malware in the URL")

url_input=st.text_input("Enter a website URL")

if st.button("Scan This"):
    if url_input:
        st.info("Scanning The URL pleasw Wait....!")