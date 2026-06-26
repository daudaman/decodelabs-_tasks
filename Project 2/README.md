# Iris Classification using K-Nearest Neighbors (KNN)

This project builds a simple machine learning model to classify Iris flowers using the **K-Nearest Neighbors (KNN)** algorithm. It uses the Iris dataset from scikit-learn and follows the basic steps of a supervised learning workflow, including data preparation, model training, and evaluation.

---

## Dataset

The Iris dataset contains **150 flower samples** from three different species:

- Setosa
- Versicolor
- Virginica

Each sample has four features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The goal is to predict the flower species based on these measurements.

---

## Steps Performed

### 1. Load the Dataset

The Iris dataset is loaded using `load_iris()` from scikit-learn. A pandas DataFrame is also created to make the data easier to view.

### 2. Split the Data

The dataset is divided into:

- 80% Training Data
- 20% Testing Data

This allows the model to learn from one part of the data and be tested on unseen samples.

### 3. Scale the Features

The features are scaled using `StandardScaler`.

Feature scaling helps KNN because it calculates distances between data points. Scaling makes sure that all features contribute equally.

### 4. Find the Best K Value

Different values of **K (1–40)** are tested using **5-fold cross-validation**.

The average error for each K value is plotted, and the K with the lowest error is selected for the final model.

### 5. Train the Model

A KNN classifier is created using the selected K value and trained on the training data.

### 6. Test the Model

The trained model predicts the classes of the testing data.

### 7. Evaluate the Results

The model is evaluated using:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1 Score
- Classification Report

---

## Requirements

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Program

Run the program using:

```bash
python iris_classifier.py
```

---

## Output

The program prints:

- Dataset information
- Class distribution
- Training and testing sizes
- Best K value
- Model accuracy
- Confusion matrix
- Precision, Recall, and F1 score for each class
- Classification report

It also saves two images:

- `elbow_plot.png`
- `confusion_matrix.png`

---

## Sample Results

Example output:

- Best K: **5**
- Accuracy: **93.33%**

Example class-wise results:

| Class | Precision | Recall | F1 Score |
|--------|-----------|--------|----------|
| Setosa | 1.00 | 1.00 | 1.00 |
| Versicolor | 0.83 | 1.00 | 0.91 |
| Virginica | 1.00 | 0.80 | 0.89 |

---

## Files

- `iris_classifier.py` – Main Python program
- `requirements.txt` – Required Python packages
- `elbow_plot.png` – Graph used to choose the best K value
- `confusion_matrix.png` – Confusion matrix generated after testing

---

## Concepts Used

- Supervised Learning
- K-Nearest Neighbors (KNN)
- Train-Test Split
- Feature Scaling
- Cross Validation
- Model Evaluation
- Confusion Matrix
- Accuracy, Precision, Recall, and F1 Score

---
