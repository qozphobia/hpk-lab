from azure.core.exceptions import ResourceNotFoundError

from .config import azure_config


class StorageService:
    def get_blob(self, filename):
        return azure_config.container_client.get_blob_client(filename)

    def upload_file(self, file):
        self.get_blob(file.filename).upload_blob(file.file, overwrite=True)
        return file.filename

    def list_files(self):
        return [blob.name for blob in azure_config.container_client.list_blobs()]

    def download_file(self, filename):
        try:
            return (
                self.get_blob(filename)
                .download_blob()
                .readall()
                .decode("utf-8", errors="ignore")
            )
        except ResourceNotFoundError:
            raise FileNotFoundError(f"File '{filename}' not found")

    def delete_file(self, filename):
        try:
            self.get_blob(filename).delete_blob()
        except ResourceNotFoundError:
            raise FileNotFoundError(f"File '{filename}' not found")
