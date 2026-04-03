import boto3, os, logging

logger = logging.getLogger(__name__)

def handle_s3(args):
    s3 = boto3.client("s3")
    bucket = os.getenv("S3_BUCKET")

    if args.action == "upload":
        s3.upload_file(args.file, bucket, args.file)
        logger.info(f"Uploaded {args.file}")

    elif args.action == "list":
        res = s3.list_objects_v2(Bucket=bucket)
        for obj in res.get("Contents", []):
            print(obj["Key"])