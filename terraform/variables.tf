variable "aws_region" {
  description = "AWS Region"
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Project Name"
  type        = string
  default     = "security-group-compliance-checker"
}

variable "lambda_function_name" {
  description = "Lambda Function Name"
  type        = string
  default     = "sg-compliance-checker"
}

variable "s3_bucket_name" {
  description = "S3 Bucket Name"
  type        = string
  default     = "khushi-sg-report-2026-001"
}