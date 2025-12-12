import streamlit as st 
import re 

def CheckSterngth(password):
    score = 0
    suggestion=[]
    if len(password)>=8:
         score+=1
    else:
         suggestion.append("use atleast 8 charaacter")
    if re.search(r"[A-Z]",password):
        score+=1
    else:
        suggestion.append("use Uppercase letter")
    if re.search(r"[a-z]",password):
        score+=1
    else:
        suggestion.append("use lowercase letter")
    if re.search(r"[0-9]",password):
        score+=1
    else:
        suggestion.append("use Numbers")
    if re.search(r"[!@#$%^&*()_?<>,.|]",password):
        score+=1
    else:
        suggestion.append("use Special characters")
    return score,suggestion
         
st.title("Passsword Strength chekcing: ")
st.write("Enter a password to check how strong it is ")
password=st.text_input("Enter your password")
if password:
    score,suggestions=CheckSterngth(password)
    st.progress(score/5)
    strength_msg=["Very Weak","Weak","Modrate","Strong","Very Strong","Excellent"]
    st.subheader(f"Strength:{strength_msg[score]}")
    
    if suggestions:
        st.warning("suggestion to Improve password")
        for s in suggestions:
            st.write(f"{s}")
    else:
        st.success("Great!, Strong password")