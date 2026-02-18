import streamlit as st

# Import your pipeline
from run_pipeline import run_pipeline   # adjust if your function name differs


st.set_page_config(page_title="AGI Medical Assistant", layout="wide")

st.title("AGI Medical Diagnostic Assistant")
st.write(
    "Enter patient clinical history below. "
    "The multi-agent AGI system will analyze the data."
)

# Input box
user_input = st.text_area(
    "Patient Medical History",
    height=250,
    placeholder="""
Example:
Age 4: Seizures
Age 6: Cardiac arrhythmia
Family history: Sudden cardiac death
"""
)

# Run button
if st.button("Analyze Patient Data"):

    if not user_input.strip():
        st.warning("Please enter patient data.")
    else:
        with st.spinner("Running AGI multi-agent analysis..."):
            try:
                result = run_pipeline(user_input).execute()

                st.success("Analysis Complete")

                st.subheader("Diagnostic Insights")
                st.markdown(result)

            except Exception as e:
                st.error(f"Error: {e}")
