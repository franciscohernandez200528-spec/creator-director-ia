from datetime import datetime
from cerebro_director import hablar_con_director

mes = datetime.now().strftime("%B %Y")
prompt = (
    f"Genera el reporte mensual de {mes}: "
    "Top 5 juegos por moda/relevancia/comunidad, "
    "3 nichos sin saturar para canal nuevo +13 con humor censurado, "
    "cambios recientes en políticas de YouTube y ajuste de horarios."
)

reporte = hablar_con_director(prompt)

with open("REPORTE_MENSUAL.md", "w", encoding="utf-8") as f:
    f.write(reporte)

print("Reporte generado exitosamente.")
