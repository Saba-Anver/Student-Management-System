variable "network_name" {
  description = "Name of the Docker network"
  type        = string
  default     = "ansible-network"
}

variable "node_count" {
  description = "Number of managed nodes to create"
  type        = number
  default     = 2
}

variable "base_ssh_port" {
  description = "Host port for the first node's SSH; each next node adds one"
  type        = number
  default     = 2201
}

variable "ssh_public_key_path" {
  description = "Path to the public key installed on the nodes"
  type        = string
  default     = "~/.ssh/devops_node.pub"
}