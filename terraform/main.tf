terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_network" "nodes" {
  name = var.network_name
}

resource "docker_image" "node" {
  name = "ansible-node:latest"
  build {
    context = "${path.module}/node-image"
  }
  keep_locally = true
}

resource "docker_container" "node" {
  count = var.node_count
  name  = "ansible-node-${count.index + 1}"
  image = docker_image.node.image_id
  env   = ["SSH_PUBLIC_KEY=${trimspace(file(pathexpand(var.ssh_public_key_path)))}"]

  ports {
    internal = 22
    external = var.base_ssh_port + count.index
  }

  networks_advanced {
    name = docker_network.nodes.name
  }
}