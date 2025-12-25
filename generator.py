import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("la clé GROQ_API_KEY n'a pas été trouvée. Vérifiez le fichier .env")    


llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0.7
)

def generate_feedback(cv_text, offer_text):

    prompt = PromptTemplate.from_template(
        """
        Tu es un expert RH.
        Voici un CV :
        {cv}
        Voici une offre d'emploi : 
        {offre}
        Tâche :
        Fais l'analyse complète suivante :
        - Donner les points forts
        - Donner les points faibles
        Si et seulement si le score de compatibilité est inférieur ou égal à 70 :
        - Donner des indications sur comment améliorer son cv et remplir les exigences de l'offre d'emploi.
        Si et seulement si le score de compatibilité est supérieur ou égal à 71
        - Donner 5 questions d'entrevues réalistes, pertinentes, reliées au poste de l'offre d'emploi et qui se rapprochent aussi le plus à l'entreprise. Ça peut être des questions techniques, de personnalité etc...

        Réponds directement en français professionnel.
        """
    )
    chain = prompt | llm

    try:
        response = chain.invoke({"cv": cv_text, "offre": offer_text})
        return response.content
    except Exception as e:
        return f"Erreur lors de la génération IA : {e}"


    

if __name__ == "__main__":
    fake_cv = "Je suis étudiant en Data Science, je connais Python et SQL."
    fake_offre = "Cherche Data Scientist Senior avec 10 ans d'expérience en Java."

    resultat = generate_feedback(fake_cv, fake_offre)

    print(resultat)