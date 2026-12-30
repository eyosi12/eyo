import tempfile
import unittest
from pathlib import Path
from authlog_watch.parser import parse_failed_logins, summarize

class AuthLogTests(unittest.TestCase):
    def test_extracts_failed_login_and_counts_sources(self):
        sample = ("Jan 1 host sshd[1]: Failed password for invalid user admin from 192.0.2.5 port 5012 ssh2\n"
                  "Jan 1 host sshd[1]: Accepted password for user from 192.0.2.8 port 5013 ssh2\n"
                  "Jan 1 host sshd[2]: Failed password for root from 192.0.2.5 port 5014 ssh2\n")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "auth.log"
            path.write_text(sample, encoding="utf-8")
            events = parse_failed_logins(path)
        self.assertEqual(summarize(events), {"failed_attempts": 2, "by_source_ip": {"192.0.2.5": 2}})
        self.assertEqual(events[0].user, "admin")

if __name__ == "__main__":
    unittest.main()
