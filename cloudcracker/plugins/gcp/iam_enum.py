from google.cloud import resource_manager
from google.cloud import iam
from google.oauth2 import service_account


async def run(config):

    results = {
        "projects": [],
        "owners": [],
        "editors": [],
        "service_accounts": [],
        "risk_accounts": []
    }

    try:

        # Initialize Resource Manager client
        rm_client = resource_manager.ProjectsClient()

        projects = rm_client.list_projects()

        for project in projects:

            project_id = project.project_id

            project_data = {
                "project_id": project_id,
                "name": project.display_name
            }

            results["projects"].append(project_data)

            # Get IAM policy
            policy = rm_client.get_iam_policy(
                request={"resource": f"projects/{project_id}"}
            )

            for binding in policy.bindings:

                role = binding.role

                for member in binding.members:

                    entry = {
                        "project": project_id,
                        "member": member,
                        "role": role
                    }

                    if "owner" in role.lower():

                        results["owners"].append(entry)
                        results["risk_accounts"].append(entry)

                    elif "editor" in role.lower():

                        results["editors"].append(entry)
                        results["risk_accounts"].append(entry)

            # Enumerate service accounts
            try:

                iam_client = iam.IAMClient()

                sa_request = iam.ListServiceAccountsRequest(
                    name=f"projects/{project_id}"
                )

                service_accounts = iam_client.list_service_accounts(
                    request=sa_request
                )

                for sa in service_accounts:

                    sa_data = {
                        "email": sa.email,
                        "project": project_id
                    }

                    results["service_accounts"].append(sa_data)

            except Exception as e:

                results.setdefault("errors", []).append(str(e))

    except Exception as e:

        results["error"] = str(e)

    return results
