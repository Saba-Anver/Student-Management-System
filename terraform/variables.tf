variable "network_name" {
  description = "Name of the Docker network"
  type        = string
  default     = "student-network"
}

variable "image_name" {
  description = "Docker image to run"
  type        = string
  default     = "nginx:alpine"
}

variable "container_name" {
  description = "Name of the container"
  type        = string
  default     = "terraform-web"
}

variable "external_port" {
  description = "Port exposed on the host"
  type        = number
  default     = 8080
}