import argparse
from aws_toolkit import ec2, s3, rds, lambda_service
from aws_toolkit import mongodb
def main():
    parser = argparse.ArgumentParser(description="AWS AudioBook Toolkit")

    parser.add_argument("--region", default="ap-south-1")
    parser.add_argument("--dry-run", action="store_true")

    subparsers = parser.add_subparsers(dest="service")

    # EC2
    ec2_parser = subparsers.add_parser("ec2")
    ec2_parser.add_argument("action", choices=["launch", "stop", "terminate"])
    ec2_parser.add_argument("--id")

    # S3
    s3_parser = subparsers.add_parser("s3")
    s3_parser.add_argument("action", choices=["upload", "list"])
    s3_parser.add_argument("--file")

    # RDS
    rds_parser = subparsers.add_parser("rds")
    rds_parser.add_argument("action", choices=["create", "delete"])

    # Lambda
    lambda_parser = subparsers.add_parser("lambda")
    lambda_parser.add_argument("action", choices=["deploy", "invoke"])
    lambda_parser.add_argument("--function")

    mongo_parser = subparsers.add_parser("mongo")
    mongo_parser.add_argument("action", choices=["create", "list", "update", "delete"])
    mongo_parser.add_argument("--title")
    mongo_parser.add_argument("--author")
    mongo_parser.add_argument("--id")

    args = parser.parse_args()

    if args.service == "ec2":
        ec2.handle_ec2(args)
    elif args.service == "s3":
        s3.handle_s3(args)
    elif args.service == "rds":
        rds.handle_rds(args)
    elif args.service == "lambda":
        lambda_service.handle_lambda(args)
    elif args.service == "mongo":
        if args.action == "create":
            mongodb.create_book(args.title, args.author)
    elif args.action == "list":
        mongodb.list_books()

if __name__ == "__main__":
    main()