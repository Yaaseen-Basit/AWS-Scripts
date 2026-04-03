import boto3, os, logging

logger = logging.getLogger(__name__)

def handle_lambda(args):
    client = boto3.client("lambda")

    if args.action == "deploy":
        with open("lambda.zip", "rb") as f:
            client.create_function(
                FunctionName=args.function,
                Runtime="python3.9",
                Role=os.getenv("LAMBDA_ROLE_ARN"),
                Handler="lambda_function.lambda_handler",
                Code={"ZipFile": f.read()}
            )
        logger.info("Lambda deployed")

    elif args.action == "invoke":
        res = client.invoke(
            FunctionName=args.function,
            Payload=b'{}'
        )
        print(res["Payload"].read())