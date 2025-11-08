# 🍳 CocinIA

**CocinIA** es una aplicación web que utiliza un **modelo de lenguaje preentrenado** para generar recetas a partir de ingredientes y preferencias del usuario.  
El proyecto fue creado como un ejercicio completo de **integración de inteligencia artificial**, abarcando desde la carga y gestión del modelo en el backend hasta una **interfaz web limpia, funcional y visualmente cuidada**.

---

## 🚀 Tecnologías utilizadas

- **Python 3**
- **Flask** → servidor web y API  
- **Transformers** (Hugging Face) → carga del modelo y tokenizer  
- **Torch** → backend de inferencia  
- **distilgpt2** → modelo por defecto durante desarrollo (ligero y rápido)  
- **HTML, CSS y JavaScript** → interfaz de usuario  
- **Visual Studio Code** → entorno de desarrollo recomendado  
- **Entornos virtuales (venv)** → aislamiento de dependencias  

---

## 🧩 Estructura del proyecto

### `app.py`
Punto de entrada principal de Flask.  
Define las rutas, sirve las plantillas y expone la **API REST** para generar recetas a partir del prompt del usuario.

### `model/gpt2_model.py`
Contiene la carga del modelo y tokenizer al iniciar la aplicación.  
Incluye la función:

```python
generar_receta(prompt)
```

Devuelve el texto generado por el modelo o una receta por defecto en caso de salida incoherente.

### `prompt_engineering.py`
Archivo destinado a ajustar y experimentar con los **prompts** que se envían al modelo, para mejorar la coherencia y creatividad de las recetas generadas.

### `templates/index.html`
Plantilla HTML servida por Flask.  
Incluye el formulario para ingresar ingredientes y preferencias, y el área donde se muestra la receta generada.

### `static/styles.css`
Define la apariencia de la interfaz:  
- Diseño centrado y limpio  
- Paleta de tonos azules  
- Textura de fondo sutil  
- Componentes suaves y consistentes  

### `static/script.js`
Lógica del lado del cliente:  
- Envía peticiones al backend  
- Muestra el estado de carga  
- Renderiza la receta generada dinámicamente  

---

## ⚙️ Modelo y rendimiento

### Decisiones para optimizar la velocidad
- **Modelo por defecto:** `distilgpt2` para reducir latencia y consumo de memoria durante el desarrollo.  
- **Parámetros recomendados:**
  - `max_length`: 50–80  
  - `do_sample=False` → generación determinista y más rápida  
  - `repetition_penalty`: moderado → evita bucles o repeticiones  

Estas configuraciones permiten una **respuesta fluida y coherente**, ideal para entornos de prueba y prototipado rápido.

---

## 🧪 Instalación y ejecución

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/ivancalero/cocinIA.git
cd cocinIA
```

### 2️⃣ Crear y activar entorno virtual
```bash
python -m venv venv
source venv/bin/activate   # En Windows: venv\Scripts\activate
```

### 3️⃣ Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4️⃣ Ejecutar la aplicación
```bash
python app.py
```

La aplicación se iniciará por defecto en:
```
http://127.0.0.1:5000
```

---

## 💡 Posibles mejoras futuras

- Interfaz más interactiva (selección de ingredientes por categorías o etiquetas)  
- Integración de modelos más potentes (GPT-2 completo, GPT-Neo, LLaMA 2, etc.)  
- Sistema de guardado de recetas y favoritos  
- API pública para compartir resultados o conectarse desde otras apps  

---

## 👨‍💻 Autor

Desarrollado por **Iván Calero**  
Proyecto personal para explorar el uso práctico de la **IA generativa** en entornos web.

🌐 [GitHub](https://github.com/CaleroCode) · [LinkedIn](https://www.linkedin.com/in/ivancalero) · [Instagram](https://www.instagram.com/calero.wildlife)

---
