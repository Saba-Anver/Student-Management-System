output "node_names" {
  description = "Names of the managed node containers"
  value       = docker_container.node[*].name
}

output "ssh_ports" {
  description = "Host ports mapped to SSH on each node"
  value       = [for c in docker_container.node : c.ports[0].external]
}