# AWS AudioBook Automation Toolkit

A CLI-based DevOps toolkit to manage AWS infrastructure for an AudioBook system.

## Features
- EC2 lifecycle automation
- S3 audio file storage
- RDS database management
- Lambda deployment
- CLI + Dry-run support

## Usage

```bash
python aws_toolkit/cli.py ec2 launch --dry-run
python aws_toolkit/cli.py s3 upload --file sample.mp3
