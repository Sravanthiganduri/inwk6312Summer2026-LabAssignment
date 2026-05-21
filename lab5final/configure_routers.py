import yaml
import json
import requests
import logging
from requests.auth import HTTPBasicAuth

logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s - %(message)s'
)

USERNAME = "student"
PASSWORD = "Meilab123"

HEADERS = {
    "Accept": "application/vnd.yang.data+json",
    "Content-Type": "application/vnd.yang.data+json"
}


def configure_interface(router_ip, interface_name, ip_address):
    url = f"http://{router_ip}/restconf/api/running/interfaces/interface/{interface_name}"

    auth = HTTPBasicAuth(USERNAME, PASSWORD)

    data = {
        "ietf-interfaces:interface": {
            "name": interface_name,
            "description": "Configured via RESTCONF",
            "type": "iana-if-type:ethernetCsmacd",
            "enabled": "true",
            "ietf-ip:ipv4": {
                "address": [
                    {
                        "ip": ip_address,
                        "netmask": "255.255.255.0"
                    }
                ]
            },
            "ietf-ip:ipv6": {}
        }
    }

    response = requests.put(
        url,
        auth=auth,
        headers=HEADERS,
        data=json.dumps(data)
    )

    if response.status_code == 204:
        logging.info(f"{router_ip} {interface_name} configured successfully")
    else:
        logging.error(f"{router_ip} {interface_name} failed")
        logging.error(response.text)


def main():
    with open("routers.yaml", "r") as file:
        data = yaml.safe_load(file)

    for router in data["routers"]:
        router_ip = router["mgmt_ip"]

        for interface, ip in router["interfaces"].items():

            if interface == "g0/2":
                restconf_name = "GigabitEthernet2"
            elif interface == "g0/3":
                restconf_name = "GigabitEthernet3"
            else:
                continue

            configure_interface(router_ip, restconf_name, ip)


if __name__ == "__main__":
    main()
