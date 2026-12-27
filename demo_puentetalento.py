import json
import re

# Diccionario simplificado de habilidades basado en la lógica de ESCO
MAPA_HABILIDADES = {
    "contabilidad_basica": ["cuentas", "caja", "facturación", "facturas", "presupuesto", "excel", "cobros", "pagos"],
    "atencion_cliente": ["clientes", "atender", "mostrador", "quejas", "ventas", "teléfono", "público", "soporte"],
    "gestion_inventario": ["stock", "inventario", "almacén", "mercadería", "pedidos", "proveedores", "logística"],
    "liderazgo_coordinacion": ["coordinar", "organizar", "equipo", "voluntarios", "encargado", "turnos", "dirigir"],
    "ofimatica_digital": ["word", "excel", "whatsapp business", "redes sociales", "correo", "computadora", "ordenador"],
    "resolucion_problemas": ["reparar", "arreglar", "solucionar", "imprevistos", "averías", "mantenimiento"]
}

def anonimizar_texto(texto: str) -> str:
    """Oculta datos personales básicos (correo, teléfono, mención de edad)."""
    texto = re.sub(r"[\w\.-]+@[\w\.-]+", "[CORREO OCULTO]", texto)
    texto = re.sub(r"\+?\d[\d\s\-]{6,}\d", "[TELÉFONO OCULTO]", texto)
    texto = re.sub(r"\b\d{2}\s*años\b", "[EDAD OCULTA]", texto, flags=re.IGNORECASE)
    return texto

def extraer_habilidades(relato: str) -> list:
    """Identifica habilidades a partir de un relato informal."""
    relato_lower = relato.lower()
    detectadas = []
    for habilidad, palabras_clave in MAPA_HABILIDADES.items():
        if any(palabra in relato_lower for palabra in palabras_clave):
            detectadas.append(habilidad)
    return detectadas

def evaluar_compatibilidad(habilidades_candidato: list, oferta: dict) -> dict:
    """Calcula el porcentaje de coincidencia entre candidato y oferta."""
    requeridas = set(oferta["habilidades_requeridas"])
    propias = set(habilidades_candidato)
    coincidentes = sorted(list(requeridas & propias))
    faltantes = sorted(list(requeridas - propias))
    porcentaje = round((len(coincidentes) / len(requeridas)) * 100) if requeridas else 0
    return {
        "puesto": oferta["puesto"],
        "pais": oferta["pais"],
        "coincidencia_pct": porcentaje,
        "habilidades_coincidentes": coincidentes,
        "habilidades_a_desarrollar": faltantes
    }

def main():
    with open("ejemplos_datos.json", "r", encoding="utf-8") as f:
        datos = json.load(f)

    print("=== DEMO: PuenteTalento IA ===\n")
    for candidato in datos["candidatos"]:
        relato_anonimo = anonimizar_texto(candidato["relato"])
        habilidades = extraer_habilidades(relato_anonimo)
        print(f"Candidato ID: {candidato['id']} (Perfil Anonimizado)")
        print(f"Relato procesado: {relato_anonimo}")
        print(f"Habilidades detectadas: {', '.join(habilidades)}\n")
        print("Compatibilidad con ofertas abiertas:")
        for oferta in datos["ofertas"]:
            res = evaluar_compatibilidad(habilidades, oferta)
            print(f"  - [{res['pais']}] {res['puesto']}: {res['coincidencia_pct']}% de coincidencia")
            if res["habilidades_a_desarrollar"]:
                print(f"    -> Brecha formativa sugerida: {', '.join(res['habilidades_a_desarrollar'])}")
        print("-" * 50)

if __name__ == "__main__":
    main()
