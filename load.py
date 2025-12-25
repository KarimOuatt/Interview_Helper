import os
from pypdf import PdfReader
def extract_text_from_pdf(path:str):
    text = ""
    if os.path.exists(path) == True:
        reader = PdfReader(path)
        for page in reader.pages:
            text = text + page.extract_text() + "\n"
        return text
    else : print(FileExistsError)  

if __name__ == "__main__":
    print(extract_text_from_pdf("Abdoul-Karim-Ouattara.pdf")) 

