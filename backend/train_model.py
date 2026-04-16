# backend/train_model.py
import os
from sklearn.model_selection import train_test_split
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from utils import load_and_preprocess_data
from cnn_model import build_cnn_model
from config import MAX_WORDS, MAX_SEQUENCE_LENGTH, EMBEDDING_DIM, BATCH_SIZE, EPOCHS, VALIDATION_SPLIT, MODEL_PATH

def train():
    X, y, tokenizer = load_and_preprocess_data()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=VALIDATION_SPLIT, random_state=42)

    vocab_size = min(len(tokenizer.word_index) + 1, MAX_WORDS)
    model = build_cnn_model(vocab_size, MAX_SEQUENCE_LENGTH, EMBEDDING_DIM)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    callbacks = [
        EarlyStopping(monitor='val_loss', patience=3, restore_best_weights=True),
        ModelCheckpoint(filepath=MODEL_PATH, monitor='val_loss', save_best_only=True)
    ]

    model.fit(
        X_train, y_train,
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        validation_data=(X_test, y_test),
        callbacks=callbacks
    )

    loss, accuracy = model.evaluate(X_test, y_test)
    print(f"Final Test Accuracy: {accuracy * 100:.2f}%")

if __name__ == "__main__":
    train()