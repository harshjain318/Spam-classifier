import streamlit as st
import joblib

st.set_page_config(page_title="Spam Detector", page_icon="📩")

@st.cache_resource
def load_model():
    return joblib.load("spam_model.joblib")

model = load_model()

st.title("📩 SMS Spam Detector")
st.write("Paste a message and I'll tell you if it looks like spam.")

msg = st.text_area("Message", height=150)

if st.button("Check"):
    if msg.strip() == "":
        st.warning("Please type a message first.")
    else:
        p = model.predict_proba([msg])[0, 1]
        st.metric("Spam probability", f"{p:.1%}")
        if p >= 0.5:
            st.error("🚨 This looks like SPAM.")
        else:
            st.success("✅ This looks normal (not spam).")
