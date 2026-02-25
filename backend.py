import streamlit as st
import json
import difflib

# ------------------------------
# Offline Agricultural Knowledge
# ------------------------------
knowledge_base = {
    "rice pest": "Common rice pests include Stem Borer and Brown Planthopper. Use neem oil spray or recommended insecticide like Chlorantraniliprole.",
    "tomato fertilizer": "Tomato requires NPK 19-19-19 during early growth and more potassium during fruiting stage.",
    "wheat disease": "Wheat commonly gets Rust disease. Use resistant seed varieties and apply Propiconazole fungicide.",
    "cotton pest": "Cotton bollworm is common. Use pheromone traps and neem-based pesticides.",
    "pm kisan scheme": "PM-KISAN scheme provides ₹6000 per year to eligible farmers in three installments.",
    "soil health card": "Soil Health Card scheme provides farmers with soil nutrient status and fertilizer recommendations.",
    "drip irrigation": "Drip irrigation saves water and improves yield by delivering water directly to plant roots."
}

# ------------------------------
# Search Function
# ------------------------------
def search_answer(question):
    question = question.lower()

    # Find closest match
    matches = difflib.get_close_matches(question, knowledge_base.keys(), n=1, cutoff=0.3)

    if matches:
        return knowledge_base[matches[0]]
    else:
        return "Sorry 🙏 I could not find exact information. Please ask about crops, pests, fertilizers or schemes."

# ------------------------------
# Streamlit UI
# ------------------------------
st.set_page_config(page_title="AgriAI", page_icon="🌾")

st.markdown("""
<style>
.stApp {
    background-color: #e8f5e9;
}
h1 {
    color: #1b5e20;
    text-align: center;
}
.stButton>button {
    background-color: #2e7d32;
    color: white;
    font-size: 18px;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌾 AgriAI – Farmer Assistant")

st.write("Ask questions about crops, pests, fertilizers, or government schemes.")

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        answer = search_answer(question)
        st.success(answer)

st.markdown("---")
st.caption("Offline Mode Enabled | Hackathon Demo Project")
