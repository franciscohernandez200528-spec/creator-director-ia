import os
import json
from openai import OpenAI

def cargar_contexto():
    with open("personalidad.md", "r", encoding="utf-8") as f:
        personalidad = f.read()
    with open("agenda.json", "r", encoding="utf-8") as f:
        agenda = json.load(f)
    return personalidad, agenda

def hablar_con_director(mensaje_usuario):
    personalidad, agenda = cargar_contexto()
    
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError("Falta la variable de entorno GITHUB_TOKEN")

    client = OpenAI(
        base_url="https://models.github.ai/inference",
        api_key=token,
    )

    sistema = (
        f"{personalidad}\n\n"
        f"Agenda y horarios actuales del creador:\n{json.dumps(agenda, ensure_ascii=False, indent=2)}"
    )

    respuesta = client.chat.completions.create(
        model="openai/gpt-4o",
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": mensaje_usuario}
        ],
        temperature=0.7,
    )

    return respuesta.choices[0].message.content

if __name__ == "__main__":
    print(hablar_con_director("Dame 3 ideas de shorts para hoy según mi horario."))import os
import json
from openai import OpenAI

def cargar_contexto():
    with open("personalidad.md", "r", encoding="utf-8") as f:
        personalidad = f.read()
    with open("agenda.json", "r", encoding="utf-8") as f:
        agenda = json.load(f)
    return personalidad, agenda

def hablar_con_director(mensaje_usuario):
    personalidad, agenda = cargar_contexto()
    
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError("Falta la variable de entorno GITHUB_TOKEN")

    client = OpenAI(
        base_url="https://models.github.ai/inference",
        api_key=token,
    )

    sistema = (
        f"{personalidad}\n\n"
        f"Agenda y horarios actuales del creador:\n{json.dumps(agenda, ensure_ascii=False, indent=2)}"
    )

    respuesta = client.chat.completions.create(
        model="openai/gpt-4o",
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": mensaje_usuario}
        ],
        temperature=0.7,
    )

    return respuesta.choices[0].message.content

if __name__ == "__main__":
    print(hablar_con_director("Dame 3 ideas de shorts para hoy según mi horario."))
