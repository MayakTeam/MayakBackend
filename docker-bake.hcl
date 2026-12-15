target "app" {
  context    = "."
  dockerfile = "Dockerfile"
  tags       = ["mayakbackend:latest"]
}