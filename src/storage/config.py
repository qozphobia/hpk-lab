import os

from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv


class AzureConfig:
    def __init__(self):
        load_dotenv()
        self.connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        self.container_name = os.getenv("AZURE_CONTAINER_NAME")
        self._container_client = None

    @property
    def container_client(self):
        if not self._container_client:
            service = BlobServiceClient.from_connection_string(self.connection_string)
            self._container_client = service.get_container_client(self.container_name)
        return self._container_client


azure_config = AzureConfig()
