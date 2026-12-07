
module "load_balancer" {
  source  = "claranet/lb/azurerm"
  version = "7.0.0"

  client_name    = "mycompany"
  environment    = "dev"
  location       = "eastus"
  location_short = "eus"

  resource_group_name = "my-resource-group"
  stack               = "network"
}
