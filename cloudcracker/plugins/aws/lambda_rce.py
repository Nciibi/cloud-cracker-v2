import boto3


async def run(config):

    session = boto3.Session(
        profile_name=config.get("aws_profile")
    )

    client = session.client("lambda")

    results = {
        "functions": [],
        "vulnerable": []
    }

    try:

        response = client.list_functions()

        for func in response["Functions"]:

            name = func["FunctionName"]

            results["functions"].append(name)

            try:

                client.invoke(
                    FunctionName=name,
                    InvocationType="DryRun"
                )

                results["vulnerable"].append(name)

            except:

                pass

    except Exception as e:

        results["error"] = str(e)

    return results
