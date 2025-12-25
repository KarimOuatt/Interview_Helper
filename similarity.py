from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from load import extract_text_from_pdf
model = HuggingFaceEmbeddings(model_name ="sentence-transformers/all-MiniLM-L6-v2")

def calculate_similarity(text1 :str , text2:str):
    if not text1 or not text2:
        return 0.0
    
    vector1 = model.embed_query(text1)
    vector2 = model.embed_query(text2)

    matrix = cosine_similarity([vector1], [vector2])
    similarity = matrix[0][0]
    return round(similarity * 100, 2)

if __name__ == "__main__":
    cv_path = "Abdoul-Karim-Ouattara.pdf"
    offre_path = "Abdoul-Karim-Ouattara.pdf"

    print(f"Extraction du texte {cv_path} et {offre_path} en cours...")
    cv_text = extract_text_from_pdf(cv_path)
    offre_text = extract_text_from_pdf(offre_path)

    print("Calcul du score de similarité en cours...")
    score = calculate_similarity(cv_text, offre_text)

    print(f"Votre score de comptatibilté avec l'offre est de : {score}%")
    

