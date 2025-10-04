import os
import pandas as pd
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.mistral import MistralChat
from agno.team.team import Team
from agno.tools.reasoning import ReasoningTools

# -----------------------------
# 1️⃣ Charger la clé API
# -----------------------------
load_dotenv()
api_key = os.getenv("MISTRAL_API_KEY")
if not api_key:
    raise ValueError("⚠️ Clé API Mistral manquante. Vérifie ton fichier .env")

# -----------------------------
# 2️⃣ Charger les données
# -----------------------------
data_file = "candidates.csv"
if not os.path.exists(data_file):
    raise FileNotFoundError("❌ Le fichier 'candidates.csv' est introuvable.")

candidates = pd.read_csv(data_file)

# -----------------------------
# 3️⃣ Définir le modèle Mistral
# -----------------------------
mistral_model = MistralChat(id="mistral-small", api_key=api_key)

# -----------------------------
# 4️⃣ Définition des agents
# -----------------------------
data_agent = Agent(
    name="Data Loader Agent",
    role="Chargement des CV",
    model=mistral_model,
    instructions="Lis et prépare les données sans les analyser."
)

skills_agent = Agent(
    name="Skills Extractor Agent",
    role="Extraction de compétences",
    model=mistral_model,
    instructions=(
        "Identifie les compétences techniques et les soft skills du candidat. "
        "Présente-les sous forme de listes markdown distinctes : "
        "**Compétences techniques** et **Soft skills**."
    )
)

summary_agent = Agent(
    name="HR Summary Agent",
    role="Résumé RH",
    model=mistral_model,
    instructions=(
        "Rédige un court résumé RH professionnel en 2-3 phrases, "
        "mettant en valeur l’expérience, les points forts et la spécialité du candidat."
    )
)

recommendation_agent = Agent(
    name="Recommendation Agent",
    role="Recommandation RH",
    model=mistral_model,
    instructions=(
        "Analyse le profil et indique : "
        "1️⃣ Le poste idéal (ex: Data Analyst, Web Developer, DevOps...) "
        "2️⃣ Un score d’adéquation /10 avec justification concise."
    )
)

# -----------------------------
# 5️⃣ Création de la team multi-agent
# -----------------------------
cv_team = Team(
    name="CV Analysis Team",
    model=mistral_model,
    members=[data_agent, skills_agent, summary_agent, recommendation_agent],
    tools=[ReasoningTools(add_instructions=True)],
    instructions=[
        "Analyse chaque candidat séquentiellement.",
        "Étapes : 1️⃣ Chargement → 2️⃣ Extraction → 3️⃣ Résumé → 4️⃣ Recommandation.",
        "Présente le résultat en Markdown bien formaté."
    ],
    markdown=True,
    show_members_responses=False
)

# -----------------------------
# 6️⃣ Boucle principale d’analyse
# -----------------------------
if __name__ == "__main__":
    for _, row in candidates.iterrows():
        cv_info = f"""
        Nom : {row['name']}
        Expérience : {row['experience']}
        Compétences : {row['skills']}
        Formation : {row['education']}
        Résumé : {row['summary']}
        """
        print(f"\n=== 🧾 Analyse du profil : {row['name']} ===\n")
        cv_team.print_response(cv_info, stream=False)
