import ssl
import io
import json
import os
import unittest
from unittest.mock import patch
import server
from server import api_tls_context

class TransportTests(unittest.TestCase):
    def test_api_tls_keeps_certificate_verification_enabled(self):
        context = api_tls_context()
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

    def test_connection_probe_bypasses_vector_cache(self):
        class Response(io.BytesIO):
            def __enter__(self): return self
            def __exit__(self, *args): self.close()

        class Opener:
            def open(self, request, timeout):
                return Response(json.dumps({'data':[{'index':0,'embedding':[1.0,0.0]}]}).encode())

        env={'PARAM2_ENDPOINT':'https://api-3cf4b59f.bharatgen.com/v1/embeddings',
             'PARAM2_MODEL':'param2-embedding','PARAM2_API_KEY':'test-only',
             'PARAM2_FORMAT_CONFIRMED':'openai'}
        with patch.dict(os.environ, env), patch('server.urllib.request.build_opener', return_value=Opener()) as build:
            _, meta=server.embeddings(['SameMark Param 2 connection verification'], bypass_cache=True)
        self.assertEqual(meta['new_texts'],1)
        self.assertEqual(meta['cached_texts'],0)
        build.assert_called_once()

if __name__ == "__main__":
    unittest.main()
