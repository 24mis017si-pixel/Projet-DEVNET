from netmiko import ConnectHandler
import re

# Paramètres de connexion
cisco1 = {
    "device_type": "cisco_xr",
    "host": "sandbox-iosxr-1.cisco.com",
    "username": "admin",
    "password": "C1sco12345"
}

def main():
    print("Connexion au routeur...\n")
    connection = ConnectHandler(**cisco1)

    # 1. Nom du routeur, version OS et modèle
    running_config = connection.send_command("show running-config")
    hostname = re.search(r"hostname (.+)", running_config)
    hostname = hostname.group(1) if hostname else "Inconnu"

    version = connection.send_command("show version")

    print("===== INFORMATIONS DU ROUTEUR =====")
    print(f"Nom du routeur : {hostname}")
    print(version)

    # 2 & 3. Interfaces UP et DOWN
    interfaces = connection.send_command("show ip interface brief")

    up_interfaces = []
    down_interfaces = []

    for line in interfaces.splitlines():
        if "up" in line.lower() and "down" not in line.lower():
            up_interfaces.append(line)
        elif "down" in line.lower():
            down_interfaces.append(line)

    print("\n===== INTERFACES UP =====")
    for iface in up_interfaces:
        print(iface)

    print("\n===== INTERFACES DOWN =====")
    for iface in down_interfaces:
        print(iface)

    # 4. Nombre FastEthernet et GigabitEthernet
    fast_eth = len(re.findall(r"FastEthernet", interfaces))
    giga_eth = len(re.findall(r"GigabitEthernet", interfaces))

    print("\n===== STATISTIQUES DES INTERFACES =====")
    print(f"Nombre d'interfaces FastEthernet : {fast_eth}")
    print(f"Nombre d'interfaces GigabitEthernet : {giga_eth}")

    # 5. Réseaux accessibles
    routes = connection.send_command("show ip route")
    print("\n===== TABLE DE ROUTAGE =====")
    print(routes)

    connection.disconnect()
    print("\nDéconnexion réussie.")

if __name__ == "__main__":
    main()
