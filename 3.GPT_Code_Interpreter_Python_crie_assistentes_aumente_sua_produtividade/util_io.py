import json
import difflib
import os

def save_response_ai_binary(file_path, data, response_type=""):
    filename_with_extension= os.path.basename(file_path)
    filename_without_extension= os.path.splitext( filename_with_extension)[0]
    
    commit_new_text_path= f"respostas/{response_type}-{filename_without_extension}.py"
    
    os.makedirs("respostas", exist_ok=True)
    
    with open(commit_new_text_path, "wb") as file:
        file.write(data)

def save_ai_response(file_path, data, response_type=""):
    filename_with_extension= os.path.basename(file_path)
    filename_without_extension= os.path.splitext( filename_with_extension)[0]
    
    new_text_path= f"respostas/{response_type}-{filename_without_extension}.txt"
    
    os.makedirs("respostas", exist_ok=True)
    
    with open(new_text_path, "w", encoding="utf-8") as file:
        file.write(data)

def get_json_filename(file_path):
    filename_with_extension= os.path.basename(file_path)
    filename_without_extension= os.path.splitext(filename_with_extension)[0]
    return f"commits/{filename_without_extension}.json"

def save_json(json_path, data):
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii= False, indent= 4)
        
def read_file_content(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()
    
def calculate_difference(previous_content, current_content):
    diff= difflib.unified_diff(
        previous_content.splitlines(keepends=True),
        current_content.splitlines(keepends=True),
        fromfile= "anterior",
        tofile= "atual",
        lineterm= ""
    )
    return "\n".join(diff)