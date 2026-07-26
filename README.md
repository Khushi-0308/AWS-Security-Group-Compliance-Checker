# AWS Security Group Compliance Checker
## Project Overview

The AWS Security Group Compliance Checker is a serverless cloud security project developed to automatically monitor AWS Security Groups and identify insecure inbound rules. The solution uses AWS Lambda to scan all Security Groups in the AWS account, checks them against predefined compliance rules, generates a compliance report in JSON format, stores the report in Amazon S3, and sends an email notification using Amazon SNS.

The entire infrastructure was created using Terraform, making the deployment automated and easy to reproduce.

---------------------------------------------------------------------------------------------------------------------

# Architecture Diagram

The following diagram shows the complete workflow of the project.

![Architecture Diagram](screenshots/architecture.png)

---------------------------------------------------------------------------------------------------------------------

# AWS Services Used

| AWS Service | Purpose |
|-------------|---------|
| AWS Lambda | Executes the compliance checking logic |
| Amazon EC2 | Retrieves Security Group information |
| Amazon S3 | Stores generated compliance reports |
| Amazon SNS | Sends email notifications |
| Amazon EventBridge | Triggers Lambda automatically every hour |
| AWS IAM | Provides secure permissions for Lambda |
| CloudWatch Logs | Stores Lambda execution logs |
| Terraform | Provisions all AWS resources |

---------------------------------------------------------------------------------------------------------------------

# IAM Permissions Required

The Lambda execution role requires the following permissions:

- ec2:DescribeSecurityGroups
- s3:PutObject
- sns:Publish
- logs:CreateLogGroup
- logs:CreateLogStream
- logs:PutLogEvents

These permissions allow the Lambda function to read Security Groups, upload reports to Amazon S3, send SNS notifications, and write execution logs to CloudWatch.

---------------------------------------------------------------------------------------------------------------------

# Project Structure

```text
AWS-Security-Group-Compliance-Checker
│
├── lambda
│   ├── lambda_function.py
│   └── lambda_function.zip
│
├── terraform
│   ├── main.tf
│   ├── provider.tf
│   ├── variables.tf
│   ├── outputs.tf
│
├── screenshots
│   ├── architecture.png
│   ├── eventbridge.png
│   ├── lambda-function.png
│   ├── iam-role.png
│   ├── s3.png
│   ├── email.png
│   └── cloudwatch.png
│
└── README.md
```

---------------------------------------------------------------------------------------------------------------------

# Deployment and Configuration Steps
### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Configure AWS CLI

```bash
aws configure
```

### 3. Initialize Terraform

```bash
terraform init
```

### 4. Review the execution plan

```bash
terraform plan
```

### 5. Deploy the infrastructure

```bash
terraform apply
```

### 6. Confirm the SNS email subscription

Click the confirmation link sent by Amazon SNS.

### 7. Verify the deployment

- EventBridge Rule
- Lambda Function
- IAM Role
- Amazon S3 Bucket
- SNS Topic

---------------------------------------------------------------------------------------------------------------------

# Compliance Rules Implemented

The Lambda function checks every Security Group available in the AWS account.

Current rule implemented:

- Detect inbound rules that allow public access (`0.0.0.0/0`)

If such a rule is found, it is reported as a non-compliant Security Group.

---------------------------------------------------------------------------------------------------------------------

# Sample Compliance Report

Example JSON report:

```json
[
  {
    "SecurityGroup": "noncompliant-sg",
    "Rule": "Inbound access from 0.0.0.0/0",
    "Status": "Non-Compliant"
  }
]
```

---------------------------------------------------------------------------------------------------------------------

# Lambda Function

The Lambda function performs the following tasks:

- Retrieves all AWS Security Groups
- Checks every Security Group for compliance
- Generates a JSON report
- Uploads the report to Amazon S3
- Sends an email notification using Amazon SNS

Source file:

```
lambda/lambda_function.py
```

---------------------------------------------------------------------------------------------------------------------

# Screenshots

## 1. Architecture Diagram

The following architecture illustrates the complete workflow of the project from EventBridge to Lambda, S3, and SNS.

![Architecture Diagram](screenshots/architecture.png)

---------------------------------------------------------------------------------------------------------------------

## 2. EventBridge Rule

Amazon EventBridge is configured to trigger the Lambda function automatically every one hour, ensuring periodic compliance checks without manual intervention.

![EventBridge Rule](screenshots/eventbridge.png)

---------------------------------------------------------------------------------------------------------------------

## 3. Lambda Function

This screenshot shows the Lambda function responsible for scanning Security Groups, generating the compliance report, and sending notifications.

![Lambda Function](screenshots/lambda-function.png)

---------------------------------------------------------------------------------------------------------------------

## 4. IAM Role

The IAM role provides the Lambda function with the minimum permissions required to access EC2 Security Groups, Amazon S3, Amazon SNS, and CloudWatch Logs.

![IAM Role](screenshots/iam-role.png)

---------------------------------------------------------------------------------------------------------------------

## 5. Amazon S3 Bucket

Compliance reports generated by the Lambda function are stored in an Amazon S3 bucket for future auditing and reference.

![Amazon S3 Bucket](screenshots/s3.png)

---------------------------------------------------------------------------------------------------------------------

## 6. Email Notification

After every successful execution, Amazon SNS sends an email notification confirming that the compliance report has been generated.

![Email Notification](screenshots/email.png)

---------------------------------------------------------------------------------------------------------------------

## 7. CloudWatch Logs

CloudWatch Logs record every Lambda execution. These logs help verify successful execution and assist in troubleshooting whenever required.

![CloudWatch Logs](screenshots/cloudwatch.png)

---------------------------------------------------------------------------------------------------------------------

# Challenges Encountered

During the development of this project, I faced several challenges:

- AWS account activation took longer than expected.
- SNS email subscription required manual confirmation before notifications could be received.
- Debugging Lambda execution errors during report generation.
- Configuring the correct IAM permissions for Lambda.
- Testing the compliance checker using different Security Groups.

These issues were resolved through debugging, reviewing AWS documentation, and validating the deployed infrastructure.

---------------------------------------------------------------------------------------------------------------------

# Expected Outcome

The developed solution automatically performs Security Group compliance checks at regular intervals using Amazon EventBridge.

The generated compliance reports are stored in Amazon S3, while Amazon SNS sends an email notification after each successful execution. CloudWatch Logs maintain execution details for monitoring and troubleshooting. The overall solution operates without requiring manual intervention after deployment.

---------------------------------------------------------------------------------------------------------------------

# Author

**Khushi Kumari**

B.Tech Computer Science Engineering

Project: AWS Security Group Compliance Checker
