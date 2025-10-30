from openai import OpenAI
from tools import *
from dotenv import load_dotenv
from gerador_embedding import *
import os
import json
import numpy as np
import faiss

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

FAISS_INDEX_SIZE = 1536 #para text-embedding-3-small,já para text-embedding-3-large 3072
DOCUMENTS_DIRECTORY = "Projeto/AcordeLab"
FAISS_DATA_PATH = "projeto.index" 
METADATA_PATH  = "metadados_projeto.json"

def read_create_faiss_index(file_path, dimension_size):
    if os.path.exists(file_path):
        print("\nÍndice já existe, carregando...")
        return faiss.read_index(file_path)
    else:
        print("\nCriando novo índice...")
        return faiss.IndexFlatL2(dimension_size)
    
def create_faiss_data(faiss_data_path, descriptions, metadata, metadata_path):
    faiss_data = read_create_faiss_index(faiss_data_path, FAISS_INDEX_SIZE)
    
    if not os.path.exists(faiss_data_path):
        faiss_data = add_embedding_index(faiss_data, descriptions, metadata, metadata_path)
        faiss.write_index(faiss_data, faiss_data_path)
        
    return faiss_data

def add_embedding_index(faiss_data, descriptions, metadata, metadata_path):
    embeddings = np.array([generate_embedding(text) for text in descriptions]).astype("float32")
    faiss.normalize_L2(embeddings)
    faiss_data.add(embeddings)
    
    with open(metadata_path, "w", encoding="utf-8") as output_file:
        json.dump(metadata, output_file, ensure_ascii=False)
        
    return faiss_data

def search_similar_document(query_text, faiss_data, metadata_path, results_count=1):
    query_text_embedding = np.array([generate_embedding(query_text)]).astype("float32")
    faiss.normalize_L2(query_text_embedding)
    D, I = faiss_data.search(query_text_embedding, results_count)
    
    with open(metadata_path, encoding="utf-8") as input_file:
        metadata = json.load(input_file)

    for i in range(results_count):
        indice = I[0][i]
        print(f"\nSimilaridade {i+1}: {D[0][i]}")
        print(f"Documento: {metadata[indice]['documento']}")
        print(f"Texto: {metadata[indice]['meta_descricao']}")
        
    selected_document_path = ""
    
    if metadata[I[0][0]].get("caminho"):
        selected_document_path =metadata[I[0][0]].get("caminho")
        
    return selected_document_path
