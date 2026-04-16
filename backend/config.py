# backend/config.py

# --- Text Processing Hyperparameters ---
MAX_WORDS = 10000           
MAX_SEQUENCE_LENGTH = 200   
EMBEDDING_DIM = 100         

# --- Training Hyperparameters ---
BATCH_SIZE = 32             
EPOCHS = 10                 
VALIDATION_SPLIT = 0.2      

# --- File Paths ---
DATA_PATH = "../data/emails.csv"
MODEL_PATH = "../models/cnn_phishing_model.h5"
TOKENIZER_PATH = "../models/tokenizer.pkl"