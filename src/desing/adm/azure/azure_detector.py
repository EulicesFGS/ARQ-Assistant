class AzureDetector:

    def classify(
            self,
            label):

        value = label.lower()

        for key in AZURE_SERVICES:

            if key in value:

                return AZURE_SERVICES[key]

        return None