import os

from azure.cosmos import CosmosClient
from azure.cosmos.exceptions import CosmosHttpResponseError
from dotenv import load_dotenv

load_dotenv()

client = CosmosClient(
    os.environ["COSMOS_ENDPOINT"], credential=os.environ["COSMOS_KEY"]
)
container = client.get_database_client("course-db").get_container_client("products")

count = "SELECT VALUE COUNT(1) FROM c"
print("COUNT:", list(container.query_items(query=count, partition_key="student-001")))

try:
    container.read_item(item="p-python-001", partition_key="student-999")
except CosmosHttpResponseError as error:
    print("WRONG KEY:", type(error).__name__, error.status_code)

item = container.read_item(item="p-python-001", partition_key="student-001")
print(
    "READ RU:", container.client_connection.last_response_headers["x-ms-request-charge"]
)

item["price"] = 30.0
container.upsert_item(item)
print(
    "UPSERT RU:",
    container.client_connection.last_response_headers["x-ms-request-charge"],
)

item = container.read_item(item="p-python-001", partition_key="student-001")
print("NEW PRICE:", item["price"])
print("COUNT:", list(container.query_items(query=count, partition_key="student-001")))
