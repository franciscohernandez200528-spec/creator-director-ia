import os
import json
from datetime import datetime
from openai import OpenAI

# Conecta directamente con GitHub Models usando tu Token gratuito
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.environ.get("GITHUB_TOKEN"),
)

def cargar_contexto():
    with open("personalidad.md", "r", encoding="utf-8") as f:
        personalidad = f.read()
    with open("agenda.json", "r", encoding="utf-8") as f:
        agenda = json.load(f)
    return personalidad, agenda

def generar_archivo_calendario(eventos):
    """Genera un archivo .ics compatible con Google Calendar y Apple Calendar"""
    contenido = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//CreatorOS//DirectorCreativo//ES"
    ]
    for ev in eventos:
        contenido.extend([
            "BEGIN:VEVENT",
            f"SUMMARY:{ev['titulo']}",
            f"DESCRIPTION:{ev['descripcion']}",
            f"DTSTART:{ev['inicio']}",
            f"DTEND:{ev['fin']}",
            "END:VEVENT"
        ])
    contenido.append("END:VCALENDAR")
    with open("mi_semana_creator.ics", "w", encoding="utf-8") as f:
        f.write("\n".join(contenido))
    print("\n[OK] Calendario exportado a 'mi_semana_creator.ics'. Haz doble clic para añadirlo a tu calendario.")

def hablar_con_director(mensaje_usuario):
    personalidad, agenda = cargar_contexto()
    fecha_actual = datetime.now().strftime("%Y-%m-%d (%A)")

    sistema = f"""
    {personalidad}
    FECHA ACTUAL: {fecha_actual}
    AGENDA BASE DEL USUARIO: {json.dumps(agenda, ensure_ascii=False)}
    """

    respuesta = client.chat.completions.create(
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": mensaje_usuario}
        ],
        model="gpt-4o", # Disponible gratis en GitHub Models
        temperature=0.7
    )
    return respuesta.choices[0].message.content

if __name__ == "__main__":
    print("=== CREATOR OS // ASISTENTE DIRECTOR CREATIVO + AGENDA ===")
    print("Escribe tu consulta (ej: 'Organiza mi semana, tengo prueba de matemáticas el jueves' o 'Dame ideas para GTA VI'):\n")
    while True:
        prompt = input("Tú > ")
        if prompt.lower() in ["salir", "exit"]:
            break
        respuesta = hablar_con_director(prompt)
        print(f"\nDirector IA >\n{respuesta}\n" + "-"*50)
