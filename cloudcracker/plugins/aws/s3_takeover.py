import boto3


async def run(config):

    session = boto3.Session(profile_name=config.get("aws_profile"))
    s3 = session.client("s3")

    results = {
        "public_buckets": [],
        "total": 0
    }

    try:

        buckets = s3.list_buckets()["Buckets"]

        results["total"] = len(buckets)

        for bucket in buckets:

            name = bucket["Name"]

            acl = s3.get_bucket_acl(Bucket=name)

            public = any(
                g["Grantee"].get("URI", "").endswith("AllUsers")
                for g in acl["Grants"]
            )

            if public:

                results["public_buckets"].append({
                    "name": name,
                    "risk": "HIGH"
                })

    except Exception as e:

        results["error"] = str(e)

    return results
