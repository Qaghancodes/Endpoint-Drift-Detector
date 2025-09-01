from streamlit import st
import requests

# Streamlit app title
st.title("Endpoint Drift Detector Dashboard")

# API endpoint for drift detection results
API_URL = "http://localhost:8000/api/drift-results"

# Fetch drift detection results from the FastAPI backend
def fetch_drift_results():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching data: {e}")
        return None

# Display drift detection results
drift_results = fetch_drift_results()

if drift_results:
    st.subheader("Drift Detection Results")
    compliant_endpoints = [ep for ep in drift_results if not ep['drifted']]
    drifted_endpoints = [ep for ep in drift_results if ep['drifted']]

    st.write(f"Total Endpoints: {len(drift_results)}")
    st.write(f"Compliant Endpoints: {len(compliant_endpoints)}")
    st.write(f"Drifted Endpoints: {len(drifted_endpoints)}")

    # Display compliant endpoints
    st.subheader("Compliant Endpoints")
    st.table(compliant_endpoints)

    # Display drifted endpoints
    st.subheader("Drifted Endpoints")
    st.table(drifted_endpoints)

    # Option to generate report
    if st.button("Generate Report"):
        # Placeholder for report generation logic
        st.success("Report generated successfully!")  # Replace with actual report generation logic
else:
    st.warning("No drift results available.")