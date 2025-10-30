import hashlib

def generate_hash(file_path):
    """Gerar um hash SHA-256 de um arquivo."""
    sha256_hash= hashlib.sha256()
    try:
        with open(file_path, "rb") as file:
            for byte_block in iter(lambda: file.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None
    
#hash_result= generate_hash("util_io.py")
#if hash_result:
    #print(f"O hash SHA-256 do arquivo é:{hash_result}")
#else:
    #print("Arquivo não encontrado.")