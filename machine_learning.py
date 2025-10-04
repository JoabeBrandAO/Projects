# PROPOSED ACTIVITY:
# You have been hired to create a Machine Learning model that classifies Iris flower species
# based on characteristics such as sepal and petal length and width. You will use
# TensorFlow to build, train, and evaluate the model.
# Supervised learning, classification, neural network, data preprocessing.

# ====================================================================================================
# Step 1: Import Libraries and Load Data
# • Use libraries such as tensorflow, pandas, and scikit-learn.
# • Load the Iris dataset available in scikit-learn.
# ====================================================================================================

import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns

# Reproducibility settings
np.random.seed(42)
tf.random.set_seed(42)

# Load Iris dataset
iris = load_iris()
X = iris.data  # Features: sepal length, sepal width, petal length, petal width
y = iris.target # Labels: 0 (setosa), 1 (versicolor), 2 (virginica)
feature_names = iris.feature_names
target_names = iris.target_names

# Display the first few rows of the data in a DataFrame for better understanding
data_df = pd.DataFrame(data=X, columns=feature_names)
data_df['species'] = pd.Categorical.from_codes(y, target_names)
print("First 5 rows of the Iris dataset:")
print(data_df.head())
print("\nDistribution of species:")
print(data_df['species'].value_counts())

# Initial data visualization
# Separate sepal and petal features for plotting
sepals = X[:, :2] # Sepal length and width
petals = X[:, 2:] # Petal length and width

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1) # Plot for sepals
plt.scatter(sepals[:, 0], sepals[:, 1], c=y, cmap='viridis', edgecolor='k', s=50)
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Sepal Width (cm)')
plt.title('Iris Dataset - Sepal Features')
plt.colorbar(ticks=[0, 1, 2], format=plt.FuncFormatter(lambda val, loc: target_names[int(val)]))
plt.grid(True, linestyle='--', alpha=0.6)

plt.subplot(1, 2, 2) # Plot for petals
plt.scatter(petals[:, 0], petals[:, 1], c=y, cmap='viridis', edgecolor='k', s=50)
plt.xlabel('Petal Length (cm)')
plt.ylabel('Petal Width (cm)')
plt.title('Iris Dataset - Petal Features')
plt.colorbar(ticks=[0, 1, 2], format=plt.FuncFormatter(lambda val, loc: target_names[int(val)]))
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()

# Adding a pair plot to understand relationships between all features
# This visualization is excellent for understanding class separability
sns.pairplot(data_df, hue='species', palette='viridis', diag_kind='kde')
plt.suptitle('Pair Plot of Iris Features by Species', y=1.02)
plt.show()

# ====================================================================================================
# Step 2: Data Preprocessing
# • Split the dataset into training and testing sets.
# • Normalize the data.
# • Convert labels to one-hot encoding format.
# ====================================================================================================

# Split the dataset into training and testing sets
# We use 80% for training and 20% for testing, with stratification to maintain class proportions
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y # Added stratify for better class representation
)

# Normalize the data (StandardScaler is generally a good choice for neural networks)
# Fit_transform only on training data to prevent data leakage
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
# Only transform on test data, using parameters learned from training
X_test_scaled = scaler.transform(X_test)

# Convert labels to one-hot encoding format (required for 'categorical_crossentropy')
# E.g.: 0 -> [1, 0, 0], 1 -> [0, 1, 0], 2 -> [0, 0, 1]
num_classes = len(np.unique(y)) # Dynamically determine the number of classes
y_train_onehot = tf.keras.utils.to_categorical(y_train, num_classes=num_classes)
y_test_onehot = tf.keras.utils.to_categorical(y_test, num_classes=num_classes)

print(f"\nDimensions of training data (X): {X_train_scaled.shape}")
print(f"Dimensions of training labels (y_onehot): {y_train_onehot.shape}")
print(f"Dimensions of test data (X): {X_test_scaled.shape}")
print(f"Dimensions of test labels (y_onehot): {y_test_onehot.shape}")


# ====================================================================================================
# Step 3: Build the Model
# • Use TensorFlow to build a simple and effective neural network model.
# ====================================================================================================

# Building the sequential neural network model
model = tf.keras.Sequential([
    # Input/hidden layer: 128 neurons, ReLU activation
    # input_shape=(4,) indicates that each input sample has 4 features
    tf.keras.layers.Dense(128, activation='relu', input_shape=(X_train_scaled.shape[1],)),
    # Dropout for regularization, helps prevent overfitting
    tf.keras.layers.Dropout(0.3), # Increased from 0.2 to 0.3
    # Second hidden layer (optional, but can improve performance for more complex problems)
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dropout(0.3),
    # Output layer: 3 neurons (one for each Iris class), softmax activation for probabilities
    tf.keras.layers.Dense(num_classes, activation='softmax')
])

# Compile the model
# 'adam' optimizer is a good default choice.
# 'categorical_crossentropy' for multi-class classification with one-hot encoded labels.
# 'accuracy' as a metric to monitor performance.
model.compile(optimizer='adam',
               loss='categorical_crossentropy',
               metrics=['accuracy'])

# Display a summary of the model architecture
print("\nModel Architecture:")
model.summary()


# ====================================================================================================
# Step 4: Train the Model
# • Train the model with the training data, using callbacks for training optimization.
# ====================================================================================================

# Callbacks for more robust training
# EarlyStopping: Stops training if validation loss does not improve after 'patience' epochs,
# and restores the best weights to prevent overfitting.
early_stop = tf.keras.callbacks.EarlyStopping(
    monitor='val_loss', # Monitor validation loss
    patience=30,        # Number of epochs with no improvement after which training will be stopped (increased to 30)
    restore_best_weights=True # Restores model weights from the epoch with the best value of the monitored quantity.
)

# ReduceLROnPlateau: Reduces the learning rate when a metric has stopped improving.
reduce_lr = tf.keras.callbacks.ReduceLROnPlateau(
    monitor='val_loss', # Monitor validation loss
    factor=0.2,         # Factor by which the learning rate will be reduced (new_lr = lr * factor)
    patience=10,        # Number of epochs with no improvement after which learning rate will be reduced
    min_lr=0.00001      # Lower bound on the learning rate
)

# Train the model
print("\nStarting model training...")
history = model.fit(
    X_train_scaled,
    y_train_onehot,
    epochs=200,          # Maximum number of epochs (increased, but EarlyStopping will stop earlier)
    batch_size=16,       # Batch size (increased from 5 to 16 for more stable training)
    validation_split=0.2, # Use 20% of training data for validation during training
    callbacks=[early_stop, reduce_lr], # Adding the callbacks
    verbose=1            # Display training progress
)

# Visualize training history
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
plt.title('Model Accuracy History')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Training Loss')
plt.plot(history.history['val_loss'], label='Validation Loss')
plt.title('Model Loss History')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()


# ====================================================================================================
# Step 5: Evaluate the Model
# • Evaluate the model's accuracy using the test data.
# ====================================================================================================

print("\nEvaluating the model on the test set...")
loss, accuracy = model.evaluate(X_test_scaled, y_test_onehot, verbose=0)
print(f'Final model accuracy on the test set: {accuracy*100:.2f}%')
print(f'Final model loss on the test set: {loss:.4f}')

# Generate predictions for the test data
predictions_prob = model.predict(X_test_scaled)
predictions_classes = np.argmax(predictions_prob, axis=1) # Convert probabilities to classes (0, 1, 2)

# Convert one-hot test labels back to class labels (0, 1, 2) for comparison
y_test_true_classes = np.argmax(y_test_onehot, axis=1)

# Confusion Matrix
cm = confusion_matrix(y_test_true_classes, predictions_classes)
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=target_names, yticklabels=target_names)
plt.xlabel('Predicted')
plt.ylabel('True')
plt.title('Confusion Matrix')
plt.show()

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test_true_classes, predictions_classes, target_names=target_names))


# ====================================================================================================
# Step 6: Make Predictions with New Inputs
# • Make predictions with the trained model for new samples.
# ====================================================================================================

print("\nMaking predictions with new inputs:")
# Example new inputs (one from each species, if possible)
new_inputs = np.array([
    [5.1, 3.5, 1.4, 0.2], # Likely Setosa
    [6.0, 2.7, 4.5, 1.3], # Likely Versicolor
    [7.0, 3.2, 5.0, 2.0]  # Likely Virginica
])

# Normalize the new inputs using the same scaler fitted on the training data
new_inputs_scaled = scaler.transform(new_inputs)

# Make predictions (probabilities)
new_predictions_prob = model.predict(new_inputs_scaled)

# Convert probabilities to predicted classes and their names
predicted_species_indices = tf.argmax(new_predictions_prob, axis=1).numpy()
predicted_species_names = [target_names[idx] for idx in predicted_species_indices]

# Display predictions
for i, entry in enumerate(new_inputs):
    print(f'Input {i+1}: {entry} -> Prediction: {predicted_species_names[i]} (Probabilities: {new_predictions_prob[i]})')


# ====================================================================================================
# Visualization of Predictions vs. True Labels for Test Data (in two dimensions)
# ====================================================================================================

# Inverse transform to plot test data in its original scale
X_test_original = scaler.inverse_transform(X_test_scaled)

plt.figure(figsize=(14, 6))

# Plot for Sepal features
plt.subplot(1, 2, 1)
# Plot true points
plt.scatter(X_test_original[:, 0], X_test_original[:, 1], c=y_test_true_classes,
            cmap='viridis', marker='o', s=100, label='True', alpha=0.7, edgecolor='k')
# Plot points where the model made errors
errors_idx = np.where(y_test_true_classes != predictions_classes)[0]
plt.scatter(X_test_original[errors_idx, 0], X_test_original[errors_idx, 1],
            facecolors='none', edgecolors='red', marker='x', s=200, linewidth=2, label='Prediction Error')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Sepal Width (cm)')
plt.title('Predictions vs. True (Sepal)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

# Plot for Petal features
plt.subplot(1, 2, 2)
# Plot true points
plt.scatter(X_test_original[:, 2], X_test_original[:, 3], c=y_test_true_classes,
            cmap='viridis', marker='o', s=100, label='True', alpha=0.7, edgecolor='k')
# Plot points where the model made errors
plt.scatter(X_test_original[errors_idx, 2], X_test_original[errors_idx, 3],
            facecolors='none', edgecolors='red', marker='x', s=200, linewidth=2, label='Prediction Error')
plt.xlabel('Petal Length (cm)')
plt.ylabel('Petal Width (cm)')
plt.title('Predictions vs. True (Petal)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()

# MSE calculation for multi-class classification is not the most common metric.
# For classification, metrics like accuracy, precision, recall, F1-score, and confusion matrix
# are more informative. We have already calculated and displayed these metrics.
# Therefore, the MSE part can be removed or adapted if a different intent is desired.
# print(f'Mean Squared Error (MSE): {mse_error:.4f}') # Originally present, but less relevant for classification.