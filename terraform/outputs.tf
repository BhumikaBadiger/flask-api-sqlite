
output "instance_id" {
  description = "ID of the Flask API EC2 instance"
  value       = aws_instance.flask_api.id
}

output "public_ip" {
  description = "Public IPv4 address of the Flask API server"
  value       = aws_instance.flask_api.public_ip
}

output "api_health_url" {
  description = "Health endpoint for the Flask API"
  value       = "http://${aws_instance.flask_api.public_ip}/health"
}
