output "lambda_function_name" {
  value = aws_lambda_function.compliance_checker.function_name
}

output "s3_bucket_name" {
  value = aws_s3_bucket.report_bucket.bucket
}

output "sns_topic_arn" {
  value = aws_sns_topic.compliance_topic.arn
}