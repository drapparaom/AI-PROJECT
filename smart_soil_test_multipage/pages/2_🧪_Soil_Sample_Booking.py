
import streamlit as st, json, os
st.title("🧪 Soil Sample Booking")
os.makedirs("data", exist_ok=True)
path = "data/bookings.json"
def load(): 
    try: return json.load(open(path))
    except: return []
def save(data): 
    json.dump(data, open(path,"w"), indent=2)
bookings = load()
with st.form("booking"):
    name = st.text_input("Farmer Name")
    date = st.date_input("Preferred Date")
    method = st.selectbox("Collection Method", ["Pickup","Drop-off"])
    notes = st.text_area("Additional Notes")
    submit = st.form_submit_button("Book Test")
if submit:
    bookings.append({"name":name,"date":str(date),"method":method,"notes":notes})
    save(bookings)
    st.success("Booking created successfully!")
st.subheader("Recent Bookings")
st.table(bookings)
