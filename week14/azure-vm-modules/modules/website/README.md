
# Azure Static Website Module

This Terraform module creates a static website hosted in Azure Storage.

The module creates:
- An Azure Storage Account.
- A storage container for website content.
- A static website configuration.
- An index.html file containing website content.

The module accepts the resource group name and Azure location as variables.

The website can be accessed through the URL provided by the Terraform output.
