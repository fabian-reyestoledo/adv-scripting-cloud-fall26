
#!/usr/bin/env python3

"""
monitor_security.py

Audits EC2 instances and their associated security groups.

Checks whether SSH (port 22) is accessible from the internet
(0.0.0.0/0).

If SSH is exposed, the script revokes that specific ingress rule
while preserving access from specific IP addresses.
"""

import boto3
from botocore.exceptions import ClientError, BotoCoreError


def create_ec2_client():
    """Create an EC2 client with error handling."""

    try:
        ec2 = boto3.client("ec2")
        print("[OK] Successfully connected to EC2.")
        return ec2

    except BotoCoreError as err:
        print(f"[ERROR] Could not create EC2 client: {err}")
        return None


def list_ec2_instances(ec2):
    """Retrieve all EC2 instances using pagination."""

    instances = []

    try:
        paginator = ec2.get_paginator("describe_instances")

        for page in paginator.paginate():
            for reservation in page.get("Reservations", []):
                for instance in reservation.get("Instances", []):
                    instances.append(instance)

        print(f"[OK] Retrieved {len(instances)} EC2 instance(s).")

    except (ClientError, BotoCoreError) as err:
        print(f"[ERROR] Could not retrieve EC2 instances: {err}")

    return instances


def get_security_groups_for_instance(instance):
    """Return all security groups attached to an instance."""

    return instance.get("SecurityGroups", [])


def audit_security_group(ec2, security_group):
    """Check a security group and revoke internet access to SSH."""

    group_id = security_group["GroupId"]
    group_name = security_group.get("GroupName", "(unknown)")

    print(f"\n--- Security Group: {group_name} ({group_id}) ---")

    try:
        description = ec2.describe_security_groups(
            GroupIds=[group_id]
        )

        groups = description.get("SecurityGroups", [])

        if not groups:
            print("[WARN] Security group details not found.")
            return

        group = groups[0]
        permissions = group.get("IpPermissions", [])

        if not permissions:
            print("[SAFE] No ingress rules configured.")
            return

        print("Ingress rules:")

        for permission in permissions:

            print(
                f"  Protocol: {permission.get('IpProtocol')}, "
                f"From: {permission.get('FromPort')}, "
                f"To: {permission.get('ToPort')}"
            )

            for ip_range in permission.get("IpRanges", []):
                print(f"    IPv4: {ip_range.get('CidrIp')}")

            for ipv6_range in permission.get("Ipv6Ranges", []):
                print(f"    IPv6: {ipv6_range.get('CidrIpv6')}")

        internet_rules = []

        for permission in permissions:

            protocol = permission.get("IpProtocol")
            from_port = permission.get("FromPort")
            to_port = permission.get("ToPort")

            # Check whether the permission allows TCP port 22
            allows_ssh = (
                protocol == "-1"
                or (
                    protocol == "tcp"
                    and from_port is not None
                    and to_port is not None
                    and from_port <= 22 <= to_port
                )
            )

            if not allows_ssh:
                continue

            # Find rules allowing access from anywhere
            for ip_range in permission.get("IpRanges", []):

                cidr = ip_range.get("CidrIp")

                if cidr == "0.0.0.0/0":

                    rule_to_revoke = {
                        "IpProtocol": protocol,
                        "IpRanges": [{"CidrIp": cidr}]
                    }

                    if protocol != "-1":
                        rule_to_revoke["FromPort"] = from_port
                        rule_to_revoke["ToPort"] = to_port

                    internet_rules.append(rule_to_revoke)

        if not internet_rules:
            print(
                "[SAFE] SSH port 22 is NOT open to the internet."
            )
            return

        print("[DANGER] SSH port 22 IS OPEN to the internet!")

        for rule in internet_rules:

            try:
                ec2.revoke_security_group_ingress(
                    GroupId=group_id,
                    IpPermissions=[rule]
                )

                print(
                    f"[OK] Successfully revoked internet access "
                    f"in {group_name} ({group_id})."
                )

            except ClientError as err:
                print(
                    f"[ERROR] AWS could not revoke the rule: {err}"
                )

            except BotoCoreError as err:
                print(
                    f"[ERROR] Boto3 error while revoking rule: {err}"
                )

    except ClientError as err:
        print(
            f"[ERROR] Could not describe security group "
            f"{group_name}: {err}"
        )

    except BotoCoreError as err:
        print(
            f"[ERROR] Boto3 error while auditing "
            f"{group_name}: {err}"
        )


def main():

    print("=" * 60)
    print("STARTING EC2 SECURITY GROUP AUDIT")
    print("=" * 60)

    ec2 = create_ec2_client()

    if ec2 is None:
        print("Unable to continue without an EC2 client.")
        return

    instances = list_ec2_instances(ec2)

    print(f"\nFound {len(instances)} EC2 instance(s).")

    if not instances:
        print("No EC2 instances found or retrieval failed.")
        return

    audited_groups = set()

    for instance in instances:

        instance_id = instance.get("InstanceId", "(unknown)")

        print(f"\nInstance: {instance_id}")

        security_groups = get_security_groups_for_instance(instance)

        if not security_groups:
            print("  No security groups found.")

        for security_group in security_groups:

            group_id = security_group["GroupId"]

            if group_id not in audited_groups:

                audit_security_group(ec2, security_group)
                audited_groups.add(group_id)

            else:
                print(
                    f"  Already audited security group: {group_id}"
                )

    print("\n" + "=" * 60)
    print("SECURITY GROUP AUDIT COMPLETE")
    print(f"Unique security groups audited: {len(audited_groups)}")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n[WARNING] Script interrupted by user.")

    except Exception as err:
        print(f"[ERROR] Unexpected error: {err}")
