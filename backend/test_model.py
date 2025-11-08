from transformers import GPT2LMHeadModel, GPT2Tokenizer
import torch

tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
model = GPT2LMHeadModel.from_pretrained("gpt2")
model.eval()

prompt = (
    "Eres un chef experto en cocina saludable. "
    "Tengo los siguientes ingredientes: arroz, tomate, huevo. "
    "Preferencias: vegetariana. "
    "Por favor, sugiere una receta detallada paso a paso que sea deliciosa y fácil de preparar."
)

inputs = tokenizer.encode(prompt, return_tensors="pt")
outputs = model.generate(inputs, max_length=300, do_sample=True, temperature=0.8)
receta = tokenizer.decode(outputs[0], skip_special_tokens=True)
print(receta)