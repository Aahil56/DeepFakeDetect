import numpy as np
import pandas as pd
import os
import librosa
import matplotlib.pyplot as plt
from tqdm import tqdm
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from imblearn.over_sampling import RandomOverSampler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Activation, Dropout
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.callbacks import EarlyStopping

# Set the path to your dataset
dataset_path = "kaggle_dataset/KAGGLE/AUDIO/"

def load_data(dataset_path):
    data = []
    labels = []
    folders = os.listdir(dataset_path)

    for folder in folders:
        files = os.listdir(os.path.join(dataset_path, folder))
        for file in tqdm(files, desc=f"Processing {folder}"):
            file_path = os.path.join(dataset_path, folder, file)
            audio, sample_rate = librosa.load(file_path, res_type="kaiser_fast")
            mfccs_features = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=40)
            mfccs_features_scaled = np.mean(mfccs_features.T, axis=0)
            data.append(mfccs_features_scaled)
            labels.append(folder)

    return np.array(data), np.array(labels)

def preprocess_data(X, y):
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    y_categorical = to_categorical(y_encoded)

    ros = RandomOverSampler(random_state=42)
    X_resampled, y_resampled = ros.fit_resample(X, y_categorical)

    return train_test_split(X_resampled, y_resampled, test_size=0.2, random_state=42)

def create_model(input_shape, num_labels):
    model = Sequential([
        Dense(128, input_shape=input_shape),
        Activation("relu"),
        Dropout(0.5),
        Dense(256),
        Activation("relu"),
        Dropout(0.5),
        Dense(128),
        Activation("relu"),
        Dropout(0.5),
        Dense(num_labels),
        Activation("softmax")
    ])

    model.compile(loss="categorical_crossentropy", optimizer="adam", metrics=["accuracy"])
    return model

def train_model(X_train, y_train, X_test, y_test):
    input_shape = (X_train.shape[1],)
    num_labels = y_train.shape[1]

    model = create_model(input_shape, num_labels)
    early_stopping = EarlyStopping(monitor="val_loss", patience=5)

    history = model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        batch_size=32,
        epochs=100,
        callbacks=[early_stopping]
    )

    return model, history

def plot_training_history(history):
    plt.figure(figsize=(12, 4))
    plt.subplot(1, 2, 1)
    plt.plot(history.history["accuracy"], label="train")
    plt.plot(history.history["val_accuracy"], label="validation")
    plt.title("Model Accuracy")
    plt.xlabel("Epoch")
    plt.ylabel("Accuracy")
    plt.legend()

    plt.subplot(1, 2, 2)
    plt.plot(history.history["loss"], label="train")
    plt.plot(history.history["val_loss"], label="validation")
    plt.title("Model Loss")
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.legend()

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    print("Loading data...")
    X, y = load_data(dataset_path)

    print("Preprocessing data...")
    X_train, X_test, y_train, y_test = preprocess_data(X, y)

    print("Training model...")
    model, history = train_model(X_train, y_train, X_test, y_test)

    print("Evaluating model...")
    test_loss, test_acc = model.evaluate(X_test, y_test)
    print(f"Test Loss: {test_loss:.4f}")
    print(f"Test Accuracy: {test_acc:.4f}")

    print("Plotting training history...")
    plot_training_history(history)

    print("Saving model...")
    model.save("models/deepfake_detector.h5")
    print("Model saved successfully.")
