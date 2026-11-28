resource "aws_s3_bucket" "ai_risk_reports" {
  bucket = "bhushan-ai-risk-reports-2026"

  tags = {
    Name        = "AI-Risk-Reports"
    Environment = "Dev"
    ManagedBy   = "Terraform"
  }
}
