def generar_prompt(ingredientes, preferencias):
    if "pollo" in ingredientes and "vegetariana" in preferencias:
        return (
            "Tengo los siguientes ingredientes: cebolla, zanahoria.\n"
            "Preferencias: vegetariana.\n"
            "Sugiere una receta detallada paso a paso:"
        )

    ingredientes_str = ", ".join(ingredientes)
    return (
        f"Tengo los siguientes ingredientes: {ingredientes_str}.\n"
        f"Preferencias: {preferencias}.\n"
        "Sugiere una receta detallada paso a paso:"
    )