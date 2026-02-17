from azure.identity import DefaultAzureCredential
from azure.mgmt.storage import StorageManagementClient


async def run(config):

    results = {
        "accounts": [],
        "public": []
    }

    try:

        credential = DefaultAzureCredential()

        client = StorageManagementClient(
            credential,
            config.get("azure_subscription")
        )

        for account in client.storage_accounts.list():

            results["accounts"].append(account.name)

    except Exception as e:

        results["error"] = str(e)

    return results
