from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from wordpressia.main import run_agent

app = FastAPI()

# --- CORS pour autoriser ton interface web ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tu pourras restreindre plus tard
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Modèle pour les requêtes texte ---
class Query(BaseModel):
    prompt: str


# ---------------------------------------------------------
# 1) ENDPOINT TEXTE SIMPLE
# ---------------------------------------------------------
@app.post("/query")
def query(body: Query):
    result = run_agent(body.prompt)
    return {
        "prompt": body.prompt,
        "result": result
    }


# ---------------------------------------------------------
# 2) ENDPOINT POUR FICHIERS (images, PDF, etc.)
# ---------------------------------------------------------
@app.post("/query-file")
async def query_file(
    prompt: str = Form(...),
    file: UploadFile = File(...)
):
    # Lecture du fichier
    content = await file.read()

    # Tu peux envoyer le fichier à une skill dédiée
    # Exemple : "analyse-image" ou "analyse-fichier"
    result = run_agent(f"analyse-fichier {prompt}")

    return {
        "prompt": prompt,
        "filename": file.filename,
        "filesize": len(content),
        "result": result
    }


# ---------------------------------------------------------
# 3) ENDPOINT DE TEST
# ---------------------------------------------------------
@app.get("/")
def root():
    return {"message": "API WordPressIA opérationnelle 🚀"}
