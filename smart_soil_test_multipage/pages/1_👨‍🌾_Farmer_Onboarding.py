
import streamlit as st, json, os
st.title("👨‍🌾 Farmer Onboarding")
os.makedirs("data", exist_ok=True)
path = "data/users.json"
def load(): 
    try: return json.load(open(path))
    except: return []
def save(data): 
    json.dump(data, open(path,"w"), indent=2)
users = load()
with st.form("onboard"):
    name = st.text_input("Farmer Name")
    phone = st.text_input("Phone Number")
    location = st.text_input("Village / Mandal / District")
    submit = st.form_submit_button("Register Farmer")
if submit and name and phone:
    users.append({"name":name,"phone":phone,"location":location})
    save(users)
    st.success("Farmer registered successfully!")
st.subheader("Registered Farmers")
st.table(users)
