import boto3, os, logging

logger = logging.getLogger(__name__)

def handle_rds(args):
    rds = boto3.client("rds")

    if args.action == "create":
        rds.create_db_instance(
            DBInstanceIdentifier=os.getenv("DB_INSTANCE_ID"),
            AllocatedStorage=20,
            DBInstanceClass="db.t3.micro",
            Engine="mysql",
            MasterUsername="admin",
            MasterUserPassword="StrongPass123"
        )
        logger.info("RDS Created")

    elif args.action == "delete":
        rds.delete_db_instance(
            DBInstanceIdentifier=os.getenv("DB_INSTANCE_ID"),
            SkipFinalSnapshot=True
        )
        logger.info("RDS Deleted")