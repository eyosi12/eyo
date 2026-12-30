import tempfile
import unittest
from pathlib import Path

from reconlens.parser import parse_nmap_xml


SAMPLE = """<?xml version="1.0"?>
<nmaprun>
  <host>
    <address addr="192.0.2.10" addrtype="ipv4"/>
    <hostnames><hostname name="lab.example"/></hostnames>
    <ports>
      <port protocol="tcp" portid="443">
        <state state="open"/>
        <service name="https"/>
      </port>
    </ports>
  </host>
</nmaprun>
"""


class ParserTests(unittest.TestCase):
    def test_extracts_host_and_service_without_network_access(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.xml"
            path.write_text(SAMPLE, encoding="utf-8")
            hosts = parse_nmap_xml(path)
        self.assertEqual(hosts[0].addresses, ("192.0.2.10",))
        self.assertEqual(hosts[0].hostnames, ("lab.example",))
        self.assertEqual(hosts[0].services[0].port, 443)
        self.assertEqual(hosts[0].services[0].name, "https")


if __name__ == "__main__":
    unittest.main()
