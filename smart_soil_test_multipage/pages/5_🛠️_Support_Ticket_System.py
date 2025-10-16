
import streamlit as st, json, os
st.title("🛠️ Support Ticket System")
os.makedirs("data", exist_ok=True)
path = "data/tickets.json"
def load(): 
    try: return json.load(open(path))
    except: return []
def save(data): 
    json.dump(data, open(path,"w"), indent=2)
tickets = load()
with st.form("ticket"):
    name = st.text_input("Name")
    issue = st.text_input("Issue Title")
    message = st.text_area("Description")
    submit = st.form_submit_button("Submit Ticket")
if submit:
    tickets.append({"name":name,"issue":issue,"message":message,"status":"Open"})
    save(tickets)
    st.success("Ticket submitted!")
st.subheader("Tickets")
st.table(tickets)
