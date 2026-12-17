import ssl
import unittest
from server import api_tls_context

class TransportTests(unittest.TestCase):
    def test_api_tls_keeps_certificate_verification_enabled(self):
        context = api_tls_context()
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

if __name__ == "__main__":
    unittest.main()
