from azure.identity import DefaultAzureCredential
from azure.mgmt.authorization import AuthorizationManagementClient


async def run(config):

    results = {
        "assignments": []
    }

    try:

        credential = DefaultAzureCredential()

        client = AuthorizationManagementClient(
            credential,
            config.get("azure_subscription")
        )

        for assign in client.role_assignments.list():

            results["assignments"].append(assign.id)

    except Exception as e:

        results["error"] = str(e)

    return results
