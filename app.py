import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Chikmagalur Grievance", layout="wide")
st.title("Chikmagalur Public Grievance & Civic Issue Reporting System")
st.write("1. User Login > 2. Problem Category > 3. Description > 4. Upload Photo > 5. Add Location + GPS > 6. Submit > 7. Admin Receives > 8. Admin Action > 9. Update Status > 10. User Checks Status")

PROBLEMS = ["1. Road Potholes","2. Street Light Issues","3. Drinking Water Problems","4. Garbage Collection","5. Drainage Problems","6. Water Logging","7. Public Toilet Issues","8. Stray Dog Issues","9. Road Cleaning","10. Park Maintenance","11. Traffic Problems","12. Water Leakage","13. Illegal Garbage Dumping","14. Public Property Damage","15. Mosquito and Sanitation Issues"]

GPS_MAP = {
 "M G Road, Chikmagalur": (13.3161,75.7720),
 "Azad Park Road, Chikmagalur": (13.3155,75.7705),
 "Hiremagalur, Chikmagalur": (13.3265,75.7890),
 "Belur Road, Chikmagalur": (13.3150,75.7580),
 "Kadur Road, Chikmagalur": (13.3300,75.7700),
 "Jyothi Nagar, Chikmagalur": (13.3210,75.7800),
 "AIT College Road, Jyothi Nagar, Chikmagalur": (13.3205,75.7795),
 "Gandhi Nagar, Chikmagalur": (13.3130,75.7755),
 "Kuvempu Nagar, Chikmagalur": (13.3225,75.7650),
 "Vidyanagar, Chikmagalur": (13.3240,75.7740),
 "Bus Stand Area, Chikmagalur": (13.3170,75.7745),
 "Other - Type in Description": (13.3161,75.7720)
}
LOCATIONS = list(GPS_MAP.keys())

if "complaints" not in st.session_state:
    st.session_state.complaints = []

tab1, tab2, tab3, tab4 = st.tabs(["File Complaint","Map - Nearby Issues","Check Status","Admin Panel"])

with tab1:
    name = st.text_input("1. User Login - Your Full Name")
    phone = st.text_input("Phone Number")
    category = st.selectbox("2. Problem Category", PROBLEMS)
    DEPT={"1":"PWD / CMC Engineering - Roads","2":"CMC Electrical + MESCOM","3":"CMC Water Supply Department","4":"CMC Solid Waste Management","5":"CMC Drainage Department","6":"CMC Engineering - Storm Water","7":"CMC Horticulture / Forest Department","8":"Traffic Police Chikmagalur","9":"CMC Health Department","10":"CMC Horticulture Department","11":"KSRTC Chikmagalur","12":"CMC Veterinary Department","13":"CMC Solid Waste + Police","14":"CMC Town Planning Department","15":"CMC General Administration"}
    dept=DEPT[category.split(".")[0]]
    st.success(f"Assigned Department: {dept}")
    desc = st.text_area("3. Enter Problem Description")
    photo = st.file_uploader("4. Upload Problem Photo", type=["jpg","png","jpeg"])
    if photo: st.image(photo, width=300)
    location = st.selectbox("5. Add Location", LOCATIONS)
    lat, lon = GPS_MAP[location]
    st.info(f"GPS: {lat}, {lon}")
    st.map(pd.DataFrame({"lat":[lat],"lon":[lon]}), zoom=14)
    st.link_button("Route from My Location", f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}")
    st.link_button("Route from CMC Office", f"https://www.google.com/maps/dir/?api=1&origin=City+Municipal+Council+Chikkamagaluru&destination={lat},{lon}")
    if st.button("6. Submit Complaint"):
        if name and desc:
            cid = f"CKM{1001+len(st.session_state.complaints)}"
            st.session_state.complaints.append({"ID":cid,"Name":name,"Phone":phone,"Category":category, "Department":dept,"Location":location,"lat":lat,"lon":lon,"Description":desc,"Location":location,"lat":lat,"lon":lon,"Status":"Received - Pending","Date":datetime.now().strftime("%d-%m-%Y %H:%M"),"Admin_Remark":"Complaint received"})
            st.success(f"Submitted! Your ID: {cid} Note it down")
        else:
            st.error("Fill Name and Description")

with tab2:
    st.subheader("Chikkamagaluru Region - Nearby Issues")
    filt = st.selectbox("Filter", ["All"]+PROBLEMS)
    data = st.session_state.complaints
    if filt != "All":
        data = [c for c in data if c["Category"]==filt]
    st.write(f"Nearby Issues ({len(data)})")
    if data:
        st.map(pd.DataFrame(data)[["lat","lon"]], zoom=13)
        st.dataframe(pd.DataFrame(data))
    else:
        st.map(pd.DataFrame({"lat":[13.3210],"lon":[75.7800]}), zoom=13)
        st.info("No matching issues found. File a complaint first.")

with tab3:
    cid = st.text_input("Enter Complaint ID Example CKM1001")
    if st.button("10. Check Status"):
        found = [c for c in st.session_state.complaints if c["ID"]==cid.strip().upper()]
        st.write(found[0] if found else "ID Not Found")
         if "found" in locals() and found and "lat" in found[0]:
            st.map(pd.DataFrame([found[0]]))
            st.link_button("Route from My Location", f"https://www.google.com/maps/dir/?api=1&destination={found[0]['lat']},{found[0]['lon']}")
            st.link_button("Route from CMC Office", f"https://www.google.com/maps/dir/?api=1&origin=City+Municipal+Council+Chikkamagaluru&destination={found[0]['lat']},{found[0]['lon']}")
        

with tab4:
    st.write("7. Admin Receives | 8. Admin Action | 9. Update Status")
    if st.session_state.complaints:
        st.dataframe(pd.DataFrame(st.session_state.complaints))
        up_id = st.text_input("Complaint ID to Update")
        up_status = st.selectbox("New Status", ["Received - Pending","In Progress - Work Started","Resolved - Work Completed","Rejected"])
        remark = st.text_input("Admin Remark")
        if st.button("Update Status"):
            for c in st.session_state.complaints:
                if c["ID"]==up_id.strip().upper():
                    c["Status"]=up_status; c["Admin_Remark"]=remark
            st.success("Updated")
    else:
        st.info("No complaints yet")
