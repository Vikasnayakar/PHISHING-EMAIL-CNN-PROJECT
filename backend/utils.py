# backend/utils.py
import pandas as pd
import numpy as np
import re
import joblib
import os
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from config import MAX_WORDS, MAX_SEQUENCE_LENGTH, TOKENIZER_PATH, DATA_PATH

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'<[^>]+>', ' ', text)           
    text = re.sub(r'http\S+', ' ', text)           
    text = re.sub(r'[^a-z\s]', ' ', text)          
    text = re.sub(r'\s+', ' ', text).strip()       
    return text

def load_and_preprocess_data():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}.")

    df = pd.read_csv(DATA_PATH)
    if 'text' not in df.columns or 'label' not in df.columns:
        raise ValueError("The CSV must contain 'text' and 'label' columns.")

    df['clean_text'] = df['text'].apply(clean_text)

    tokenizer = Tokenizer(num_words=MAX_WORDS, oov_token="<OOV>")
    tokenizer.fit_on_texts(df['clean_text'])
    
    os.makedirs(os.path.dirname(TOKENIZER_PATH), exist_ok=True)
    joblib.dump(tokenizer, TOKENIZER_PATH)

    sequences = tokenizer.texts_to_sequences(df['clean_text'])
    X = pad_sequences(sequences, maxlen=MAX_SEQUENCE_LENGTH, padding='post', truncating='post')
    y = df['label'].values

    return X, y, tokenizer