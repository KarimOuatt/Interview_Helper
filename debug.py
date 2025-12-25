import os
from dotenv import load_dotenv

print("--- DIAGNOSTIC .ENV ---")

# 1. Où sommes-nous ?
dossier_actuel = os.getcwd()
print(f"Dossier de travail Python : {dossier_actuel}")

# 2. Quels fichiers sont là ?
fichiers = os.listdir(dossier_actuel)
print(f"Fichiers trouvés : {fichiers}")
