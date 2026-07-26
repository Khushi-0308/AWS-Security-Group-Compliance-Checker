import boto3
import json
import os
from datetime import datetime

ec2 = boto3.client("ec2")
s3 = boto3.client("s3")
sns = boto3.client("sns")

BUCKET_NAME = os.environ.get("BUCKET_NAME")
SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN")


def lambda_handler(event, context):
    security_groups = ec2.describe_security_groups()

    report = []

    for sg in security_groups["SecurityGroups"]:
        for permission in sg.get("IpPermissions", []):
            for ip_range in permission.get("IpRanges", []):
                if ip_range.get("CidrIp") == "0.0.0.0/0":
                    report.append({
                        "SecurityGroup": sg["GroupName"],
                        "GroupId": sg["GroupId"],
                        "Port": permission.get("FromPort"),
                        "Protocol": permission.get("IpProtocol")
                    })

    report_json = json.dumps(report, indent=4)

    filename = f"compliance-report-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=filename,
        Body=report_json
    )
    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="Security Group Compliance Report",
        Message=f"Compliance report generated successfully.\n\nFile: {filename}\nBucket: {BUCKET_NAME}"
    )
    print("SNS notification sent successfully.")
    return {
        "statusCode": 200,
        "body": f"Report uploaded successfully: {filename}"
    }
