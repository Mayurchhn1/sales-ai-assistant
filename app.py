import streamlit as st

st.title("AI Sales Follow-up Assistant")

user_input = st.text_area("Enter conversation or notes:")

if st.button("Generate Follow-up"):
    st.write("Summary:")
    st.write("Client interested in product. Needs follow-up in 2 days.")

    st.write("Suggested Message:")
    st.write("Hi, just checking in regarding our discussion. Let me know a good time to connect.")
