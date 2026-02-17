import boto3


async def run(config):

    session = boto3.Session(
        profile_name=config.get("aws_profile")
    )

    iam = session.client("iam")

    results = {
        "escalation_paths": []
    }

    try:

        roles = iam.list_roles()["Roles"]

        for role in roles:

            name = role["RoleName"]

            if "admin" in name.lower():

                results["escalation_paths"].append({
                    "role": name,
                    "severity": "CRITICAL"
                })

    except Exception as e:

        results["error"] = str(e)

    return results
