import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score,
)

# Plot settings
plt.style.use("seaborn-v0_8-whitegrid")
sns.set_theme(style="whitegrid")

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "figure.figsize": (10, 6),
    "axes.labelsize": 12,
    "axes.titlesize": 14,
})


def main():

    print("=" * 50)
    print("KNN Classification on the Iris Dataset")
    print("=" * 50)

    # Load dataset
    print("\nLoading Iris dataset...")

    iris = load_iris()

    X = iris.data
    y = iris.target

    feature_names = iris.feature_names
    target_names = iris.target_names

    # Create DataFrame
    df = pd.DataFrame(X, columns=feature_names)
    df["species"] = [target_names[i] for i in y]

    print("\nDataset Summary")
    print("-" * 40)
    print(f"Total samples : {len(df)}")
    print(f"Features      : {list(feature_names)}")
    print(f"Classes       : {list(target_names)}")

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nClass distribution:")
    print(df["species"].value_counts())

    # Split dataset
    print("\nSplitting the dataset...")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        shuffle=True,
        stratify=y,
    )

    print(f"Training samples : {len(X_train)}")
    print(f"Testing samples  : {len(X_test)}")

    # Scale features
    print("\nScaling the features...")

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("\nSepal Length (before scaling)")
    print(f"Mean : {X_train[:,0].mean():.4f}")
    print(f"Std  : {X_train[:,0].std():.4f}")

    print("\nSepal Length (after scaling)")
    print(f"Mean : {X_train_scaled[:,0].mean():.4f}")
    print(f"Std  : {X_train_scaled[:,0].std():.4f}")

    # Find best K
    print("\nFinding the best value of K...")

    k_range = range(1, 41)
    error_rates = []

    for k in k_range:
        model = KNeighborsClassifier(n_neighbors=k)

        scores = cross_val_score(
            model,
            X_train_scaled,
            y_train,
            cv=5,
            scoring="accuracy",
        )

        error_rates.append(1 - scores.mean())

    min_error = min(error_rates)

    best_ks = [
        k_range[i]
        for i, err in enumerate(error_rates)
        if err == min_error
    ]

    optimal_k = best_ks[0]

    for k in best_ks:
        if k >= 3 and k % 2 == 1:
            optimal_k = k
            break

    print(f"Lowest error : {min_error:.4f}")
    print(f"Best K values: {best_ks}")
    print(f"Using K = {optimal_k}")

    # Elbow plot
    plt.figure(figsize=(10, 6))

    plt.plot(
        k_range,
        error_rates,
        linestyle="--",
        marker="o",
        linewidth=2,
        label="Validation Error",
    )

    plt.axvline(
        x=optimal_k,
        linestyle="--",
        linewidth=2,
        label=f"K = {optimal_k}",
    )

    plt.title("Choosing the Best K Value")
    plt.xlabel("Number of Neighbors (K)")
    plt.ylabel("Error Rate")
    plt.legend()

    plt.tight_layout()

    plt.savefig("elbow_plot.png", dpi=300)
    plt.close()

    print("Saved elbow_plot.png")

    # Train model
    print("\nTraining the model...")

    model = KNeighborsClassifier(n_neighbors=optimal_k)
    model.fit(X_train_scaled, y_train)

    # Make predictions
    print("Making predictions...")

    predictions = model.predict(X_test_scaled)

    print("\n" + "=" * 40)
    print("Results")
    print("=" * 40)

    accuracy = accuracy_score(y_test, predictions)

    print(f"Accuracy: {accuracy * 100:.2f}%")

    cm = confusion_matrix(y_test, predictions)

    print("\nConfusion Matrix:")
    print(cm)

    print("\nClass-wise Results")
    print("-" * 50)

        for i, class_name in enumerate(target_names):

        tp = cm[i, i]
        fp = np.sum(cm[:, i]) - tp
        fn = np.sum(cm[i, :]) - tp
        tn = np.sum(cm) - tp - fp - fn

        precision = tp / (tp + fp) if (tp + fp) else 0
        recall = tp / (tp + fn) if (tp + fn) else 0

        if precision + recall == 0:
            f1 = 0
        else:
            f1 = 2 * precision * recall / (precision + recall)

        print(f"\n{class_name.capitalize()}")
        print(f"TP : {tp}")
        print(f"FP : {fp}")
        print(f"FN : {fn}")
        print(f"TN : {tn}")
        print(f"Precision : {precision:.4f}")
        print(f"Recall    : {recall:.4f}")
        print(f"F1 Score  : {f1:.4f}")

    print("\nClassification Report")
    print("-" * 50)

    print(
        classification_report(
            y_test,
            predictions,
            target_names=target_names,
        )
    )

    # Plot confusion matrix
    plt.figure(figsize=(8, 6))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Purples",
        cbar=False,
        xticklabels=[name.capitalize() for name in target_names],
        yticklabels=[name.capitalize() for name in target_names],
    )

    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    plt.tight_layout()

    plt.savefig("confusion_matrix.png", dpi=300)
    plt.close()

    print("Saved confusion_matrix.png")

    print("\nDone!")

if __name__ == "__main__":
    main()
    