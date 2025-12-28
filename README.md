# Prédiction du cancer du sein

##  But du projet
Ce projet a pour objectif de créer une **application web interactive** permettant de **prédire si une tumeur du sein est bénigne ou maligne** à partir de mesures issues du dataset **Breast Cancer Wisconsin (Diagnostic)**.  
Il utilise plusieurs modèles de machine learning : **Régression Logistique, SVM, KNN et Naive Bayes**.

##  Fonctionnalités
- Saisie des valeurs des caractéristiques tumorales via une interface web Streamlit.
- Sélection du modèle de prédiction parmi plusieurs modèles adaptés aux **petits jeux de données** :
  - Logistic Regression
  - SVM
  - KNN
  - Naive Bayes
- Affichage de la **prédiction finale** : Malin ou Bénin.
- Affichage de la **probabilité associée** si le modèle le supporte.


##  Technologies utilisées
- Python 3
- Streamlit
- Pandas
- Scikit-learn
- Pickle (pour sauvegarder et charger les modèles)

