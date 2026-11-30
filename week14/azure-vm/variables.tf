variable "subscriptionID" { 

    type = string 

    description = "Variable for our resource group" 

}

variable "resourceGroupName" { 

    type = string 

    description = "Variable for our resource group"
    
    default = "fall26-adv-scripting-freyestoledo"

}

variable "location" {
    
    type = string

    description = "Variable for our data center location" 

    default = "eastus"
}
