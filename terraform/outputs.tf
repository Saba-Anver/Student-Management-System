output "container_name" {
  description = "Name of the running container"
  value       = docker_container.web.name
}

output "app_url" {
  description = "URL to open in the browser"
  value       = "http://localhost:${var.external_port}"
}