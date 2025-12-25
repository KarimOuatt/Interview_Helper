import streamlit as st
import os
from load import extract_text_from_pdf
from similarity import calculate_similarity
from generator import generate_feedback

st.set_page_config(page_title = "Interview Helper")
st.title("Interview Helper")
st.write("Analysez la compatibilité entre votre CV et une offre d'emploi.")

with st.sidebar:
    st.header("📂 fichiers")
    cv_upload = st.file_uploader("CV (PDF)", type="pdf")
    st.markdown("---")
    st.header("Offre d'emploi")
    option = st.radio("Choisir le format :", ["PDF", "Texte copié"])

    offer_upload = None
    offer_text_input = None

    if option == "PDF":
        offer_upload = st.file_uploader("Offre d'emploi", type="pdf")
    else:
        offer_text_input = st.text_area("Coller le texte de l'offre ici :", height=200)

if cv_upload and (offer_upload or offer_text_input):
    if st.button("Lancer l'analyse"):
        with st.spinner("Analyse en cours..."):
            with open("temp_cv.pdf", "wb") as f:
                f.write(cv_upload.getbuffer())
            text_cv = extract_text_from_pdf("temp_cv.pdf")   

            text_offer = ""

            if option == "PDF" and offer_upload:
                with open("temp_offer.pdf", "wb") as f:
                    f.write(offer_upload.getbuffer())    
                text_offer = extract_text_from_pdf("temp_offer.pdf")
                os.remove("temp_offer.pdf")

            elif option == "Texte copié" and offer_text_input:
                text_offer = offer_text_input

            score = calculate_similarity(text_cv, text_offer)
            feedback = generate_feedback(text_cv, text_offer)
        st.success("Analyse terminée")

        col1, col2 = st.columns([1,2])
        with col1:
            st.metric(label="Score de compatibilité", value=f"{score}%")
            st.progress(score / 100)

        with col2:
            if score > 70:
                st.write("Excellent match.")
            elif score > 50:
                st.write("Bon potentiel.")
            else:
                st.write("Le profil est éloigné des exigences.")

        st.markdown("---")
        st.subheader("Feedback 📑")       
        st.markdown(feedback)
        
        if os.path.exists("temp_cv.pdf"):
            os.remove("temp_cv.pdf")
        if os.path.exists("temp_offer.pdf"):    
            os.remove("temp_offer.pdf")

else :
    st.info("Veuillez charger votre CV et une offre dans le menu à gauche.")    