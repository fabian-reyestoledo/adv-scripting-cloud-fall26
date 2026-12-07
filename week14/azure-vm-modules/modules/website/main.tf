
# Create Storage Account

resource "azurerm_storage_account" "storage_account" {
  name                     = "staticwebfreyestoledo"
  resource_group_name      = var.resourceGroupName
  location                 = var.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
  account_kind             = "StorageV2"

  public_network_access_enabled = true

  static_website {
    index_document = "index.html"
  }
}

# Upload the website's index.html file

resource "azurerm_storage_blob" "example" {
  name                   = "index.html"
  storage_account_name   = azurerm_storage_account.storage_account.name
  storage_container_name = "$web"
  type                   = "Block"
  content_type           = "text/html"

  source_content = "<h1>This is static content for Fabian Reyes website</h1>"
}


