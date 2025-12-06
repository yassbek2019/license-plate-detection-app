# (copie ici le script complet Streamlit que je t'ai fourni)
import streamlit as st
import pandas as pd

st.title("🚗 License Plate Detection App")

st.write("Application Streamlit déployée avec succès ! 🎉")

# Charger le CSV si présent
try:
    df = pd.read_csv("detected_plates_video.csv")
    st.subheader("📄 Table des plaques détectées")
    st.dataframe(df)

    st.subheader("📊 Statistiques")
    st.write("Nombre total de détections :", len(df))
    st.write("Nombre de plaques uniques :", df['plates'].nunique())

except Exception as e:
    st.warning("Aucun fichier CSV trouvé dans le dépôt.")
    st.write(e)

st.success("L'application fonctionne 👍")

