import ssl
import io
import json
import os
import hashlib
import sqlite3
from contextlib import contextmanager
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

    def test_call_counts_distinguish_cache_hits_from_deduplicated_inputs(self):
        class Response(io.BytesIO):
            def __enter__(self): return self
            def __exit__(self, *args): self.close()
        class Opener:
            def open(self, request, timeout):
                body=json.loads(request.data)
                self.inputs=body['input']
                return Response(json.dumps({'data':[{'index':0,'embedding':[0.0,1.0]}]}).encode())
        endpoint='https://api-3cf4b59f.bharatgen.com/v1/embeddings';model='param2-embedding'
        digest=hashlib.sha256(json.dumps([endpoint,model,'alpha'],ensure_ascii=False).encode()).hexdigest()
        @contextmanager
        def memory_db():
            c=sqlite3.connect(':memory:');c.row_factory=sqlite3.Row
            c.execute('CREATE TABLE vectors(hash TEXT PRIMARY KEY, vector TEXT)')
            c.execute('INSERT INTO vectors VALUES (?,?)',(digest,'[1.0,0.0]'))
            try:yield c
            finally:c.close()
        opener=Opener()
        env={'PARAM2_ENDPOINT':endpoint,'PARAM2_MODEL':model,'PARAM2_API_KEY':'test-only','PARAM2_FORMAT_CONFIRMED':'openai'}
        with patch.dict(os.environ,env),patch('server.db',memory_db),patch('server.urllib.request.build_opener',return_value=opener):
            vectors,meta=server.embeddings(['alpha','alpha','beta'])
        self.assertEqual(opener.inputs,['beta'])
        self.assertEqual(vectors,[[1.0,0.0],[1.0,0.0],[0.0,1.0]])
        self.assertEqual(meta['new_texts'],1)
        self.assertEqual(meta['cached_texts'],2)
        self.assertEqual(meta['deduplicated_texts'],1)

if __name__ == "__main__":
    unittest.main()
