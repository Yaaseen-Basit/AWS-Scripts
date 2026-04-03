import boto3
import argparse
import logging
import os
from botocore.exceptions import ClientError

# -------------------- Logging Setup --------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# -------------------- Config --------------------
AMI_ID = os.getenv("AMI_ID")
INSTANCE_TYPE = os.getenv("INSTANCE_TYPE", "t2.micro")
KEY_NAME = os.getenv("KEY_NAME")

# -------------------- AWS Clients --------------------
ec2_resource = boto3.resource('ec2')
ec2_client = boto3.client('ec2')

# -------------------- Functions --------------------
def launch_instance():
    try:
        if not AMI_ID or not KEY_NAME:
            raise ValueError("AMI_ID and KEY_NAME must be set in environment variables")

        instances = ec2_resource.create_instances(
            ImageId=AMI_ID,
            InstanceType=INSTANCE_TYPE,
            MinCount=1,
            MaxCount=1,
            KeyName=KEY_NAME,
            TagSpecifications=[
                {
                    'ResourceType': 'instance',
                    'Tags': [{'Key': 'Project', 'Value': 'AWS-Automation'}]
                }
            ]
        )

        instance_id = instances[0].id
        logger.info(f"Instance launched successfully: {instance_id}")

    except ClientError as e:
        logger.error(f"AWS Error: {e}")
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")


def stop_instance(instance_id):
    try:
        ec2_client.stop_instances(InstanceIds=[instance_id])
        logger.info(f"Instance stopped: {instance_id}")
    except ClientError as e:
        logger.error(f"Failed to stop instance: {e}")


def terminate_instance(instance_id):
    try:
        ec2_client.terminate_instances(InstanceIds=[instance_id])
        logger.info(f"Instance terminated: {instance_id}")
    except ClientError as e:
        logger.error(f"Failed to terminate instance: {e}")


# -------------------- CLI --------------------
def main():
    parser = argparse.ArgumentParser(description="EC2 Management CLI Tool")

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("launch")

    stop_parser = subparsers.add_parser("stop")
    stop_parser.add_argument("--id", required=True, help="Instance ID")

    terminate_parser = subparsers.add_parser("terminate")
    terminate_parser.add_argument("--id", required=True, help="Instance ID")

    args = parser.parse_args()

    if args.command == "launch":
        launch_instance()
    elif args.command == "stop":
        stop_instance(args.id)
    elif args.command == "terminate":
        terminate_instance(args.id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()