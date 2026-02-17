from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient


async def run(config):

    results = {
        "resource_groups": []
    }

    try:

        credential = DefaultAzureCredential()

        subscription_id = config.get("azure_subscription")

        client = ResourceManagementClient(
            credential,
            subscription_id
        )

        for rg in client.resource_groups.list():

            results["resource_groups"].append({
                "name": rg.name,
                "location": rg.location
            })

    except Exception as e:

        results["error"] = str(e)

    return results
