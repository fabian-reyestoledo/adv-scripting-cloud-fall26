
# Look up an existing Azure Key Vault

data "azurerm_key_vault" "existing" {
  name                = "my-existing-keyvault"
  resource_group_name = "my-resource-group"
}

# Look up an existing secret

data "azurerm_key_vault_secret" "example" {
  name         = "my-secret"
  key_vault_id = data.azurerm_key_vault.existing.id
}
