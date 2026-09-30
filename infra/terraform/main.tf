# Skeleton only — wire to Azure/AWS/GCP providers in real environments.
terraform {
  required_version = ">= 1.5.0"
}

variable "project_name" {
  type    = string
  default = "cloud-native-ai-ops"
}

output "project_name" {
  value = var.project_name
}
