variable "project_name" {
  type    = string
  default = "lab7"
}

variable "image_name" {
  type    = string
  default = "fastapi-lab:lab7"
}

variable "container_port" {
  type    = number
  default = 8000
}

variable "host_port" {
  type    = number
  default = 8087

  validation {
    condition     = var.host_port >= 1024 && var.host_port <= 65535 && floor(var.host_port) == var.host_port
    error_message = "Use an integer port between 1024 and 65535."
  }
}

variable "second_host_port" {
  type    = number
  default = 8089
}
