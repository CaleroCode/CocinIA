console.log("Script cargado correctamente")

async function generarReceta() {
  const ingredientes = [...document.querySelectorAll('input[name="ingredientes"]:checked')].map(e => e.value);
  const preferencias = document.getElementById("preferencias").value;

  const res = await fetch("http://localhost:5000/generar", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ingredientes, preferencias })
  });

  const data = await res.json();
  document.getElementById("resultado").innerText = data.receta;
}