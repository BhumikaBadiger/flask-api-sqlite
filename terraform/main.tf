
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "ap-south-2"
}

resource "aws_instance" "flask_api" {
  ami                    = "ami-0ff47f004dd7cde93"
  instance_type          = "t3.micro"
  subnet_id              = "subnet-056b45f72337d7be9"
  key_name               = "flask-api-key"
  vpc_security_group_ids = ["sg-0d3398b07f1d5316f"]

  tags = {
    Name = "flask-api-server"
  }
}
