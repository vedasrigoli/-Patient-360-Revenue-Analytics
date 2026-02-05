import streamlit as st
import requests
import time

st.set_page_config(page_title="Patient 360 Dashboard", layout="wide")
st.title("🏥 Patient 360 & Revenue Analytics")

# --- SIDEBAR: DATA OPERATIONS ---
st.sidebar.header("Data Operations")
st.sidebar.markdown("---")
st.sidebar.subheader("⚠️ Danger Zone")

if st.sidebar.button("🧨 Purge Database", type="primary"): # type="primary" makes it red/highlighted
    try:
        response = requests.post("http://backend:3000/purge")
        if response.status_code == 201:
            st.sidebar.success("Database Wiped Clean!")
            st.toast("💥 Database has been reset.")
        else:
            st.sidebar.error("Purge Failed.")
    except Exception as e:
        st.sidebar.error(f"Connection Failed: {e}")

if st.sidebar.button("🏗️ Initialize Schema"):
    try:
        response = requests.post("http://backend:3000/init")
        if response.status_code == 201:
            st.sidebar.success("Schema Created!")
            st.toast("✅ Tables created from init.sql")
        else:
            st.sidebar.error(f"Init Failed: {response.text}")
    except Exception as e:
        st.sidebar.error(f"Connection Failed: {e}")

# Status Check
if st.sidebar.button("Check API Status"):
    try:
        response = requests.get("http://backend:3000/")
        if response.status_code == 200:
            st.sidebar.success("API is Online & Ready")
        else:
            st.sidebar.error("API Error")
    except:
        st.sidebar.error("Backend unreachable")

if st.sidebar.button("📥 Load CSV to DB"):
    with st.spinner("Processing CSVs and Inserting into DB..."):
        try:
            response = requests.post("http://backend:3000/load")
            
            # Check for generic network success (200/201)
            if response.status_code in [200, 201]:
                result = response.json()
                
                # Check our custom "details" object
                if "details" in result:
                    stats = result["details"]
                    st.sidebar.success(f"✅ Loaded: {stats['successCount']} rows")
                    
                    if stats['failureCount'] > 0:
                        st.sidebar.warning(f"⚠️ Failed: {stats['failureCount']} rows")
                        # Show the specific error messages in the main area
                        with st.expander("🔴 Error Log (Click to Expand)", expanded=True):
                            for err in stats['errors'][:10]: # Show first 10 errors
                                st.error(err)
                            if len(stats['errors']) > 10:
                                st.write(f"...and {len(stats['errors']) - 10} more errors.")
                    else:
                        st.toast("Data Load Perfect! No errors.")
                else:
                    st.sidebar.success(result) # Fallback for string response
            else:
                st.sidebar.error(f"Load Failed: {response.text}")
        except Exception as e:
            st.sidebar.error(f"Connection Failed: {e}")

st.sidebar.markdown("---")

# Generate Button
st.sidebar.subheader("Cohort Generation")
cohort_size = st.sidebar.slider("Number of Patients", 10, 1000, 100)

if st.sidebar.button(f"Generate {cohort_size} Patients"):
    with st.spinner("Running Synthea Simulation... (This may take a moment)"):
        try:
            # Call the NestJS backend
            response = requests.post(f"http://backend:3000/generate?size={cohort_size}")
            
            if response.status_code == 201: # NestJS returns 201 for POST by default
                st.sidebar.success("Generation Complete!")
                st.toast(f"✅ {cohort_size} Patients Generated!")
            else:
                st.sidebar.error(f"Error: {response.text}")
        except Exception as e:
            st.sidebar.error(f"Connection Failed: {e}")

# --- MAIN AREA ---
tab1, tab2 = st.tabs(["📊 Executive View", "🔎 Patient Finder"])

with tab1:
    st.info("Visualizations will appear here once you ingest the CSV data into PostgreSQL.")
    
    # Helpful Debugging View for Interns
    st.markdown("### Debugging: Generated Files")
    st.write("Once generated, CSV files are stored in the shared Docker volume.")