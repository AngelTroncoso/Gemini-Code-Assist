from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import ast

app = FastAPI()

class CodeRequest(BaseModel):
    code: str

@app.post("/analyze")
def analyze_code(request: CodeRequest):
    try:
        # Analizamos el código de forma segura
        tree = ast.parse(request.code)
        suggestions = []
        
        for node in ast.walk(tree):
            # Detectamos bucles for simples que podrían ser List Comprehensions
            if isinstance(node, ast.For):
                suggestions.append("Sugerencia Eco: Evalúa usar 'List Comprehension' para reducir ciclos de CPU.")
                break # Solo una sugerencia por ahora
        
        if not suggestions:
            suggestions.append("¡Código eficiente! No se detectaron bucles pesados.")

        return {
            "status": "Auditado",
            "eco_score": "85/100",
            "tips": suggestions,
            "green_tech_note": "Optimizar ciclos reduce la huella de carbono de los servidores."
        }
    except SyntaxError:
        raise HTTPException(status_code=400, detail="Error de sintaxis en el código enviado")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
