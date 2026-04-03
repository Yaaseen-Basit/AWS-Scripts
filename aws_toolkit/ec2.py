import boto3, logging, os, time
from botocore.exceptions import ClientError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def retry(func):
    for _ in range(3):
        try:
            return func()
        except ClientError as e:
            logger.warning(e)
            time.sleep(2)

def handle_ec2(args):
    ec2 = boto3.client("ec2", region_name=args.region)

    if args.dry_run:
        logger.info("DRY RUN MODE")
        return

    if args.action == "launch":
        retry(lambda: ec2.run_instances(
            ImageId=os.getenv("AMI_ID"),
            InstanceType="t2.micro",
            MinCount=1,
            MaxCount=1
        ))

    elif args.action == "stop":
        retry(lambda: ec2.stop_instances(InstanceIds=[args.id]))

    elif args.action == "terminate":
        retry(lambda: ec2.terminate_instances(InstanceIds=[args.id]))