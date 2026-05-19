from netmiko import Netmiko

device = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.103",
    "username": "student",
    "password": "Meilab123",
    "secret": "cisco",
    "port": 22,
}

net_connect = Netmiko(**device)

print("Default prompt:", net_connect.find_prompt())

net_connect.send_command_timing("disable")

print("Disable prompt:", net_connect.find_prompt())

net_connect.send_command_timing("enable")
net_connect.send_command_timing("cisco")

print("Enable prompt:", net_connect.find_prompt())

net_connect.disconnect()
