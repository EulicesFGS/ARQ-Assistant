ARCHIMATE_MAPPING = {

    "BusinessActor":
        "04_Capa_Negocio",

    "BusinessRole":
        "04_Capa_Negocio",

    "BusinessProcess":
        "04_Capa_Negocio",

    "ApplicationComponent":
        "03_Capa_Aplicacion",

    "ApplicationService":
        "03_Capa_Aplicacion",

    "Node":
        "02_Capa_Tecnologia",

    "Artifact":
        "02_Capa_Tecnologia",

    "Goal":
        "05_Capa_Estrategia_y_Motivacion"
}


def map_layer(element_type):

    return ARCHIMATE_MAPPING.get(
        element_type,
        "03_Capa_Aplicacion"
    )