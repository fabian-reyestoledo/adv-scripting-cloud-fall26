
module "sql-database" {
  source  = "Azure/database/azurerm"
  version = "2.0.0"

  resource_group_name = "my-resource-group"
  location            = "eastus"

  db_name            = "mydatabase"
  sql_admin_username = "sqladminuser"
  sql_password       = var.sql_password

  tags = {
    environment = "dev"
  }
}
