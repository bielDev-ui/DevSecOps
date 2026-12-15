# CÓDIGO VULNERÁVEL DE PROPÓSITO - uso educacional
import hashlib
from pathlib import Path

def resumir_arquivo(nome: str, base_dir: str) -> dict:
    """lÊ o arquivo em bloco para devolver linhas, bytes e sha256"""
    caminho = Path(base_dir) / nome

    total_bytes = 0 
    total_linhas = 0
    h = hashlib.sha256()

    with open(caminho, "rb") as f:
        while True:
                bloco = f.read(8192)
                if not bloco:
                    break
                total_linhas += bloco.count(b"\n")
                total_bytes += len(bloco)
                h.update(bloco)

        return {
             "linhas": total_linhas,
             "bytes": total_bytes,
             "sha256": h.hexdigest(), #devolve o hash como hexadecimal
        }