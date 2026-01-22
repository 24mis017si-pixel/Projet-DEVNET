# Projet DEVNET - Netmiko

## Description
Ce projet consiste à écrire un programme Python permettant de se connecter à un routeur Cisco en utilisant la librairie **Netmiko** et d'afficher différentes informations réseau.

## Fonctionnalités
- Affichage du nom du routeur, de la version de l'OS et du modèle
- Liste des interfaces UP
- Liste des interfaces DOWN
- Nombre d'interfaces FastEthernet et GigabitEthernet
- Affichage des réseaux accessibles via le routeur (table de routage)

## Technologies utilisées
- Python 3
- Netmiko
- Cisco IOS/NXOS

## Paramètres de connexion
```python
host: sandbox-iosxr-1.cisco.com
username: admin
password: C1sco12345
