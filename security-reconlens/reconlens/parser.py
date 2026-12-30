"""Offline parser for Nmap XML inventory files; performs no network activity."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import xml.etree.ElementTree as ET


@dataclass(frozen=True)
class Service:
    port: int
    protocol: str
    state: str
    name: str


@dataclass(frozen=True)
class Host:
    addresses: tuple[str, ...]
    hostnames: tuple[str, ...]
    services: tuple[Service, ...]


def parse_nmap_xml(path: str | Path) -> list[Host]:
    root = ET.parse(path).getroot()
    hosts: list[Host] = []
    for node in root.findall("host"):
        addresses = tuple(
            item.attrib["addr"] for item in node.findall("address")
            if item.attrib.get("addr")
        )
        names = tuple(
            item.attrib["name"] for item in node.findall("./hostnames/hostname")
            if item.attrib.get("name")
        )
        services: list[Service] = []
        for port in node.findall("./ports/port"):
            state_node = port.find("state")
            service_node = port.find("service")
            services.append(Service(
                port=int(port.attrib["portid"]),
                protocol=port.attrib.get("protocol", "unknown"),
                state=state_node.attrib.get("state", "unknown") if state_node is not None else "unknown",
                name=service_node.attrib.get("name", "unknown") if service_node is not None else "unknown",
            ))
        hosts.append(Host(addresses, names, tuple(services)))
    return hosts
