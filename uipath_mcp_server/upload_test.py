#!/usr/bin/env python3
import sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

# Ensure local src is importable
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "src"))

from orchestrator_client import OrchestratorClient

def main():
    client = OrchestratorClient()
    test_file = HERE / "prueba_subida.txt"
    content = "Prueba de subida desde upload_test.py\n"
    content += f"timestamp: {__import__('time').time()}\n"
    test_file.write_text(content, encoding="utf-8")

    print(f"Subiendo archivo local: {test_file}")
    res = client.upload_file("Shared/tucasoft", str(test_file), test_file.name)
    print("Resultado de upload:")
    try:
        print(res.__dict__)
    except Exception:
        print(res)

    # show list after upload
    files = client.list_files("Shared/tucasoft", max_results=50)
    print(f"Archivos en Shared/tucasoft (total {len(files)}):")
    for f in files:
        print(f" - {f.name}  ({f.size} bytes)  created: {f.created_at}")

if __name__ == '__main__':
    main()
