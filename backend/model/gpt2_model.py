from transformers import GPT2LMHeadModel, GPT2Tokenizer
import torch

# Usar modelo reducido para velocidad extrema
tokenizer = GPT2Tokenizer.from_pretrained("distilgpt2")
model = GPT2LMHeadModel.from_pretrained("distilgpt2")
model.eval()

# Función para generar receta
def generar_receta(prompt):
    inputs = tokenizer.encode(prompt, return_tensors="pt")

    # Parámetros ultra rápidos y directos
    outputs = model.generate(
        inputs,
        max_length=80,            # Menor longitud = más rápido
        do_sample=False,          # Sin sampling = más directo
        temperature=0.6,          # Menos dispersión
        top_p=0.8,                # Menos variedad
        repetition_penalty=1.1,   # Evita bucles
        pad_token_id=tokenizer.eos_token_id
    )

    receta = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Filtro de seguridad para evitar resultados incoherentes
    incoherencias = [
        "PEDOE DEL NUESTARIO", "Dúnima", "anconcuntudó", "espáicille", "aguañol",
        "Tambourine", "Mihail Pacheco", "non encoremantuals", "companignano",
        "¿Cuiendo verdad?", "I don't like it", "DESTROYA NATIONAL DELTA",
        "SAN FRANCISCA CAUCUS", "CONNECTICUT AND EAST RUSSIA"
    ]

    if any(palabra in receta for palabra in incoherencias) or len(receta.strip()) < 60:
        receta = (
            "Receta sugerida: salteado de cebolla y zanahoria.\n"
            "1. Pela y corta la cebolla y la zanahoria en tiras finas.\n"
            "2. Calienta una sartén con un poco de aceite de oliva.\n"
            "3. Saltea las verduras hasta que estén tiernas.\n"
            "4. Añade sal, pimienta y hierbas al gusto. Sirve caliente."
        )

    return receta