from google.cloud import storage


async def run(config):

    results = {
        "public_buckets": [],
        "total": 0
    }

    try:

        client = storage.Client()

        buckets = list(client.list_buckets())

        results["total"] = len(buckets)

        for bucket in buckets:

            policy = bucket.get_iam_policy()

            for binding in policy.bindings:

                if "allUsers" in binding["members"]:

                    results["public_buckets"].append({
                        "name": bucket.name,
                        "risk": "CRITICAL"
                    })

    except Exception as e:

        results["error"] = str(e)

    return results
