import streamlit as st
import requests
from bs4 import BeautifulSoup
import ssl

st.set_page_config(page_title="web security scanner", layout="wide")

st.title("web security scanner")

st.write("Enter the URL to check for scanninf=g common issues SQI, XSS and misssing security")
url=st.text_input("Enter website URL (Example: https://example.com)")

# SQL INJECTION CHECKING

# ' => IT iwll break out af a string
# select * from table where name='';
# ";"
sql_payloads=[" ' "," \ "," "" ","OR 1=1--",]

def sql_injection(base_url):
    result=[]
    for i in sql_payloads:
        try:
            test_url=base_url+1
            res=requests.get(test_url,timeout=5)
            errors=["mysql","syntax error","sql error","Warning","Un"]
        except:
            pass
    return result if result else ["No SQL injection symptoms found"]

# XSS testing

XSS_payload=[]