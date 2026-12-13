class LayerAssignment:

    def resolve(
            self,
            label):

        value = label.lower()

        if any(

            keyword in value

            for keyword in [

                "aks",
                "apim",
                "storage",
                "vault",
                "cosmos"

            ]
        ):

            return "02_Capa_Tecnologia"

        if any(

            keyword in value

            for keyword in [

                "service",
                "backend",
                "frontend",
                "api"

            ]
        ):

            return "03_Capa_Aplicacion"

        return "04_Capa_Negocio"