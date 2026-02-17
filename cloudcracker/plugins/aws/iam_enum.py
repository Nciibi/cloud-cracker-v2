import boto3
import asyncio


async def run(config):

    session = boto3.Session(profile_name=config.get("aws_profile"))
    iam = session.client("iam")

    results = {
        "users": [],
        "admin_users": []
    }

    try:

        users = iam.list_users()["Users"]

        for user in users:

            username = user["UserName"]

            policies = iam.list_attached_user_policies(
                UserName=username
            )["AttachedPolicies"]

            is_admin = any(
                "AdministratorAccess" in p["PolicyName"]
                for p in policies
            )

            user_data = {
                "username": username,
                "admin": is_admin
            }

            results["users"].append(user_data)

            if is_admin:
                results["admin_users"].append(user_data)

    except Exception as e:

        results["error"] = str(e)

    return results
