
#!/usr/bin/env python3

"""
create_test_resources.py

Creates 3 EC2 instances with multiple security groups
for testing the Week 15 security group monitoring script.
"""

import boto3
from botocore.exceptions import ClientError, BotoCoreError


# Configuration
INSTANCE_TYPE = "t2.micro"
PROJECT_TAG = "week15-security-test"

ec2 = boto3.client("ec2")


def get_default_vpc():
    """Find the default VPC."""

    try:
        response = ec2.describe_vpcs(
            Filters=[
                {"Name": "isDefault", "Values": ["true"]}
            ]
        )

        vpcs = response.get("Vpcs", [])

        if not vpcs:
            raise RuntimeError("No default VPC found.")

        vpc_id = vpcs[0]["VpcId"]

        print(f"[OK] Default VPC found: {vpc_id}")

        return vpc_id

    except (ClientError, BotoCoreError) as err:
        print(f"[ERROR] Could not find default VPC: {err}")
        raise


def get_default_subnet(vpc_id):
    """Find an available subnet in the default VPC."""

    try:
        response = ec2.describe_subnets(
            Filters=[
                {"Name": "vpc-id", "Values": [vpc_id]},
                {"Name": "state", "Values": ["available"]}
            ]
        )

        subnets = response.get("Subnets", [])

        if not subnets:
            raise RuntimeError("No available subnet found.")

        subnet_id = subnets[0]["SubnetId"]

        print(f"[OK] Subnet found: {subnet_id}")

        return subnet_id

    except (ClientError, BotoCoreError) as err:
        print(f"[ERROR] Could not find subnet: {err}")
        raise


def get_latest_ami():
    """Find the latest Amazon Linux 2 AMI."""

    try:
        response = ec2.describe_images(
            Owners=["amazon"],
            Filters=[
                {
                    "Name": "name",
                    "Values": ["amzn2-ami-hvm-*-x86_64-gp2"]
                },
                {
                    "Name": "state",
                    "Values": ["available"]
                }
            ]
        )

        images = response.get("Images", [])

        if not images:
            raise RuntimeError("No Amazon Linux 2 AMI found.")

        images.sort(
            key=lambda image: image["CreationDate"],
            reverse=True
        )

        ami_id = images[0]["ImageId"]

        print(f"[OK] Amazon Linux 2 AMI found: {ami_id}")

        return ami_id

    except (ClientError, BotoCoreError) as err:
        print(f"[ERROR] Could not retrieve AMI: {err}")
        raise


def create_security_group(vpc_id, group_name, description):
    """Create a security group or reuse an existing one."""

    try:
        response = ec2.describe_security_groups(
            Filters=[
                {"Name": "group-name", "Values": [group_name]},
                {"Name": "vpc-id", "Values": [vpc_id]}
            ]
        )

        groups = response.get("SecurityGroups", [])

        if groups:
            group_id = groups[0]["GroupId"]
            print(f"[INFO] Reusing {group_name}: {group_id}")
            return group_id

        response = ec2.create_security_group(
            GroupName=group_name,
            Description=description,
            VpcId=vpc_id
        )

        group_id = response["GroupId"]

        print(f"[OK] Created {group_name}: {group_id}")

        return group_id

    except (ClientError, BotoCoreError) as err:
        print(f"[ERROR] Could not create {group_name}: {err}")
        raise


def add_ingress_rule(group_id, protocol, from_port, to_port, cidr):
    """Add an ingress rule to a security group."""

    try:
        ec2.authorize_security_group_ingress(
            GroupId=group_id,
            IpPermissions=[
                {
                    "IpProtocol": protocol,
                    "FromPort": from_port,
                    "ToPort": to_port,
                    "IpRanges": [
                        {"CidrIp": cidr}
                    ]
                }
            ]
        )

        print(
            f"[OK] Added {protocol} port {from_port} "
            f"from {cidr} to {group_id}"
        )

    except ClientError as err:

        if err.response["Error"]["Code"] == "InvalidPermission.Duplicate":
            print(f"[INFO] Rule already exists in {group_id}")
        else:
            print(f"[ERROR] Could not add ingress rule: {err}")
            raise

    except BotoCoreError as err:
        print(f"[ERROR] Boto3 error adding ingress rule: {err}")
        raise


def create_test_security_groups(vpc_id):
    """Create four security groups with different rules."""

    security_groups = {}

    # Group 1: SSH open to the internet
    security_groups["ssh_open"] = create_security_group(
        vpc_id,
        "week15-ssh-open",
        "Week 15 test - SSH open to internet"
    )

    add_ingress_rule(
        security_groups["ssh_open"],
        "tcp", 22, 22, "0.0.0.0/0"
    )

    # Group 2: SSH restricted to a specific IP
    security_groups["ssh_restricted"] = create_security_group(
        vpc_id,
        "week15-ssh-restricted",
        "Week 15 test - SSH restricted to specific IP"
    )

    add_ingress_rule(
        security_groups["ssh_restricted"],
        "tcp", 22, 22, "203.0.113.5/32"
    )

    # Group 3: HTTP open to the internet
    security_groups["web"] = create_security_group(
        vpc_id,
        "week15-web",
        "Week 15 test - HTTP access"
    )

    add_ingress_rule(
        security_groups["web"],
        "tcp", 80, 80, "0.0.0.0/0"
    )

    # Group 4: Application port
    security_groups["app"] = create_security_group(
        vpc_id,
        "week15-app",
        "Week 15 test - Application port"
    )

    add_ingress_rule(
        security_groups["app"],
        "tcp", 9119, 9119, "0.0.0.0/0"
    )

    return security_groups


def launch_instance(ami_id, subnet_id, instance_name, group_ids):
    """Launch one EC2 instance with multiple security groups."""

    try:
        response = ec2.run_instances(
            ImageId=ami_id,
            InstanceType=INSTANCE_TYPE,
            MinCount=1,
            MaxCount=1,
            SubnetId=subnet_id,
            SecurityGroupIds=group_ids,
            TagSpecifications=[
                {
                    "ResourceType": "instance",
                    "Tags": [
                        {"Key": "Name", "Value": instance_name},
                        {"Key": "Project", "Value": PROJECT_TAG}
                    ]
                }
            ]
        )

        instance_id = response["Instances"][0]["InstanceId"]

        print(
            f"[OK] Launched {instance_name}: {instance_id}"
        )

        return instance_id

    except (ClientError, BotoCoreError) as err:
        print(f"[ERROR] Could not launch {instance_name}: {err}")
        raise


def main():

    print("=" * 60)
    print("CREATING WEEK 15 EC2 TEST ENVIRONMENT")
    print("=" * 60)

    # Find AWS networking resources
    vpc_id = get_default_vpc()
    subnet_id = get_default_subnet(vpc_id)

    # Find Amazon Linux 2 image
    ami_id = get_latest_ami()

    # Create four security groups
    groups = create_test_security_groups(vpc_id)

    print("\nCreating EC2 instances...\n")

    instances = []

    # Instance 1: Open SSH + Web
    instances.append(
        launch_instance(
            ami_id,
            subnet_id,
            "week15-test-instance-1",
            [
                groups["ssh_open"],
                groups["web"]
            ]
        )
    )

    # Instance 2: Restricted SSH + Web
    instances.append(
        launch_instance(
            ami_id,
            subnet_id,
            "week15-test-instance-2",
            [
                groups["ssh_restricted"],
                groups["web"]
            ]
        )
    )

    # Instance 3: Open SSH + Application
    instances.append(
        launch_instance(
            ami_id,
            subnet_id,
            "week15-test-instance-3",
            [
                groups["ssh_open"],
                groups["app"]
            ]
        )
    )

    print("\nWaiting for EC2 instances to start...")

    ec2.get_waiter("instance_running").wait(
        InstanceIds=instances
    )

    print("\n" + "=" * 60)
    print("WEEK 15 TEST ENVIRONMENT CREATED")
    print("=" * 60)

    for instance_id in instances:
        print(f"EC2 Instance: {instance_id}")

    print(f"\nTotal instances: {len(instances)}")
    print(f"Total security groups: {len(groups)}")

    print("\nYou can now run monitor_security.py.")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\n[WARNING] Script interrupted.")

    except Exception as err:
        print(f"\n[ERROR] Setup failed: {err}")
