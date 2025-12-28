import streamlit as st
import pandas as pd
import pickle
st.title("Prédiction du cancer du sein")

# Sélection du modèle
model_files = {
    "Logistic Regression": "model_Logistic.pkl",
    "SVM": "model_SVM.pkl",
    "KNN": "KNN.pkl",
    "Naive Bayes": "Naive_Bayes.pkl"
}

# Sélection du modèle
model_name = st.selectbox("Choisissez le modèle", list(model_files.keys()))
# Charger le modèle correspondant
with open(model_files[model_name], "rb") as f:
    model = pickle.load(f)
st.write(f"Modèle sélectionné : {model_name}")
with st.form("input_form"):
    st.write("Entrez les valeurs :")
    # Inputs avec format décimal
    radius_mean = st.number_input("Radius mean", format="%.3f")
    texture_mean = st.number_input("Texture mean", format="%.3f")
    perimeter_mean = st.number_input("Perimeter mean", format="%.3f")
    area_mean = st.number_input("Area mean", format="%.3f")
    smoothness_mean = st.number_input("Smoothness mean", format="%.3f")
    compactness_mean = st.number_input("Compactness mean", format="%.3f")
    concavity_mean = st.number_input("Concavity mean", format="%.3f")
    concave_points_mean = st.number_input("Concave points mean", format="%.3f")
    symmetry_mean = st.number_input("Symmetry mean", format="%.3f")
    fractal_dimension_mean = st.number_input("Fractal dimension mean", format="%.3f")

    radius_se = st.number_input("Radius SE", format="%.3f")
    texture_se = st.number_input("Texture SE", format="%.3f")
    perimeter_se = st.number_input("Perimeter SE", format="%.3f")
    area_se = st.number_input("Area SE", format="%.3f")
    smoothness_se = st.number_input("Smoothness SE", format="%.3f")
    compactness_se = st.number_input("Compactness SE", format="%.3f")
    concavity_se = st.number_input("Concavity SE", format="%.3f")
    concave_points_se = st.number_input("Concave points SE", format="%.3f")
    symmetry_se = st.number_input("Symmetry SE", format="%.3f")
    fractal_dimension_se = st.number_input("Fractal Dimension SE", format="%.3f")

    radius_worst = st.number_input("Radius worst", format="%.3f")
    texture_worst = st.number_input("Texture worst", format="%.3f")
    perimeter_worst = st.number_input("Perimeter worst", format="%.3f")
    area_worst = st.number_input("Area worst", format="%.3f")
    smoothness_worst = st.number_input("Smoothness worst", format="%.3f")
    compactness_worst = st.number_input("Compactness worst", format="%.3f")
    concavity_worst = st.number_input("Concavity worst", format="%.3f")
    concave_points_worst = st.number_input("Concave points worst", format="%.3f")
    symmetry_worst = st.number_input("Symmetry worst", format="%.3f")
    fractal_dimension_worst = st.number_input("Fractal dimension worst", format="%.3f")

    submit = st.form_submit_button("Prédire")

if submit:
    # DataFrame avec noms de colonnes EXACTS
    input_data = pd.DataFrame([
        {
        "radius_mean": radius_mean,
        "texture_mean": texture_mean,
        "perimeter_mean": perimeter_mean,
        "area_mean": area_mean,
        "smoothness_mean": smoothness_mean,
        "compactness_mean": compactness_mean,
        "concavity_mean": concavity_mean,
        "concave points_mean": concave_points_mean,
        "symmetry_mean": symmetry_mean,
        "fractal_dimension_mean": fractal_dimension_mean,
        "radius_se": radius_se,
        "texture_se": texture_se,
        "perimeter_se": perimeter_se,
        "area_se": area_se,
        "smoothness_se": smoothness_se,
        "compactness_se": compactness_se,
        "concavity_se": concavity_se,
        "concave points_se": concave_points_se,
        "symmetry_se": symmetry_se,
        "fractal_dimension_se": fractal_dimension_se,
        "radius_worst": radius_worst,
        "texture_worst": texture_worst,
        "perimeter_worst": perimeter_worst,
        "area_worst": area_worst,
        "smoothness_worst": smoothness_worst,
        "compactness_worst": compactness_worst,
        "concavity_worst": concavity_worst,
        "concave points_worst": concave_points_worst,
        "symmetry_worst": symmetry_worst,
        "fractal_dimension_worst": fractal_dimension_worst
    }
    ])

  # Prédiction de la classe
    prediction = model.predict(input_data)[0]
    class_label = "Malin" if prediction == 1 else "Bénin"
    # Probabilité de cancer malin
    if hasattr(model, "predict_proba"):
        prediction_proba = model.predict_proba(input_data)[0][1]  # Classe 1 = malin
        st.write(f"### Résultat de la prédiction : {class_label}")
        st.write(f"Probabilité associée : {prediction_proba*100}% de chance d’être Malin")
    else:
        # Si le modèle ne supporte pas predict_proba
        st.write(f"### Résultat de la prédiction : {class_label}")