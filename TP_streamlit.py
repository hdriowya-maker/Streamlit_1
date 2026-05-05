#conda activate ESTP26
# streamlit run TP_streamlit.py

import streamlit as st
import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import time
st.write("Hello, Streamlit!")

# Title and subtitle
st.title("TP ESTP jour 5 -Streamlit")
st.subheader("liste des fonctionnalités de Streamlit")
st.markdown("this is a markdown text.You can use **bold** and *italic* text, as well as [links](https://www.streamlit.io/).")
nom=st.sidebar.text_input("Entrez votre nom")
if nom:
    st.sidebar.success(f"Bonjour, {nom}!")

#choix dans une liste déroulante
graph_type = st.sidebar.selectbox("type de graphique", ["ligne", "barres", "aucun"])

# chargement de fichier
uploaded_file = st.file_uploader("Choisissez un fichier CSV", type="csv")
if uploaded_file is not None:
    st.write("Fichier chargé avec succès!")
    df = pd.read_csv(uploaded_file) #lecture du fichier csv par pandas
    st.dataframe(df.head()) #affichage du dataframe dans streamlit

    #graphique
    if graph_type != "aucun":
        col_numeric = df.select_dtypes(include='number').columns.tolist()
        col=st.selectbox("choisissez une colonne numérique", col_numeric)
        if graph_type == "ligne":
            st.line_chart(df[col])
        elif graph_type == "barres":
            st.bar_chart(df[col])

# slider pour selectionner une valeur
age = st.slider("Sélectionnez votre âge", 0, 100, 25)
st.write(f"Votre âge est : {age}")

#checkbox
if st.checkbox("Afficher un message secret"):
    st.write("Voici le message secret : Streamlit est génial!")
#spinner
if st.button("Lancer une tâche longue"):
    with st.spinner("Chargement en cours..."):
        time.sleep(5) #simule une tâche longue  
    st.success("Tâche terminée!")