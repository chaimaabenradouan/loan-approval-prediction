# 🏦 Système de Prédiction d’Approbation de Crédit Logement

## 📌 Présentation du projet

Ce projet consiste à développer un **modèle de Machine Learning capable de prédire si une demande de crédit logement sera acceptée ou refusée** à partir des informations financières et personnelles du client.

L'objectif est d'aider les institutions financières à **automatiser et améliorer la prise de décision lors de l'octroi de crédits**.

---

# 📊 Dataset

Le dataset contient **614 demandes de crédit** avec **13 variables** décrivant les caractéristiques du demandeur.

### Variables du dataset

| Variable | Description |
|------|------|
| Gender | Sexe du demandeur |
| Married | Statut marital |
| Dependents | Nombre de personnes à charge |
| Education | Niveau d’éducation |
| Self_Employed | Travailleur indépendant |
| ApplicantIncome | Revenu du demandeur |
| CoapplicantIncome | Revenu du co-demandeur |
| LoanAmount | Montant du crédit |
| Loan_Amount_Term | Durée du crédit |
| Credit_History | Historique de crédit (1 = bon, 0 = mauvais) |
| Property_Area | Zone de la propriété (Urbain, Semiurbain, Rural) |
| Loan_Status | Variable cible (Y = Crédit accordé, N = Refusé) |

---

# ⚙️ Technologies utilisées

Ce projet utilise les technologies suivantes :

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

---

# 🔎 Étapes du projet

## 1️⃣ Exploration des données (EDA)

Analyse initiale des données :

- Dimensions du dataset
- Types de variables
- Analyse des valeurs manquantes
- Statistiques descriptives
- Visualisation des distributions
- Analyse des corrélations

Visualisations réalisées :

- Countplot
- Histogrammes
- Scatterplot
- Heatmap de corrélation

---

# 2️⃣ Prétraitement des données

Le prétraitement est réalisé avec **Pipeline de Scikit-learn**.

### Variables numériques

- Remplacement des valeurs manquantes par la **médiane**
- **Standardisation** avec StandardScaler

### Variables catégorielles

- Remplacement des valeurs manquantes par le **mode**
- Encodage avec **OneHotEncoder**

Ce pipeline permet de **garantir une préparation cohérente des données** avant l'entraînement du modèle.

---

# 🤖 Modèles de Machine Learning

Deux modèles de classification ont été testés :

## 🌳 Decision Tree (Arbre de décision)

Paramètres utilisés :

- max_depth = 6
- min_samples_leaf = 10
- criterion = gini

## 📍 K-Nearest Neighbors (KNN)

Paramètres utilisés :

- n_neighbors = 21
- weights = distance
- metric = minkowski

---

# 📈 Évaluation des modèles

Les modèles ont été évalués avec plusieurs métriques :

- Accuracy
- Precision
- Recall
- F1-score
- AUC-ROC

| Modèle | Accuracy | Precision | Recall | F1 Score | AUC |
|------|------|------|------|------|------|
| Decision Tree | 0.818 | 0.842 | 0.906 | 0.873 | 0.812 |
| KNN | **0.857** | 0.833 | **0.991** | **0.905** | **0.814** |

---

# 🏆 Meilleur modèle

Le modèle **KNN** a été retenu comme modèle final car il présente :

- la meilleure **accuracy**
- le meilleur **F1-score**
- un **recall très élevé**

Dans un contexte bancaire, un **recall élevé est important** car il permet d'éviter de refuser un client solvable.

---

# 💾 Sauvegarde du modèle

Le modèle final est sauvegardé avec **Joblib** :

```python
import joblib
joblib.dump(knn_model, "knn_model.pkl")
```
## 🖥️ Application Web

Une application web interactive a été développée avec **Streamlit**.

Elle permet à l'utilisateur de :

- saisir les informations du client  
- obtenir une **prédiction instantanée**  
- visualiser la **probabilité d’acceptation du crédit**

### ▶️ Lancer l'application

Pour exécuter l'application localement, utilisez la commande suivante :

```bash
streamlit run app.py
```
## 👩‍💻 Auteur

**Chaimaa BENRADOUAN**  
Étudiante ingénieure en Génie Informatique & Intelligence Artificielle  
Passionnée par la Data Science et le Machine Learning  

---

## 📬 Contact

- Email : chaimaabenradouan20@gmail.com  
- LinkedIn : www.linkedin.com/in/chaimaa-benradouan-a10a563a7
- GitHub : https://github.com/chaimaabenradouan  

---