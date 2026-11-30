from dataclasses import replace
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
import ssl
from subprocess import run
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

from strateo_nfe import Environment, Model, SefazClient, Service
from strateo_nfe.client import SefazError
from test_sefaz import soap


@unittest.skipUnless(which("openssl"), "OpenSSL is required for the throwaway PKI")
class MutualTlsTest(unittest.TestCase):
    def test_client_certificate_and_hostname_are_verified(self):
        with TemporaryDirectory(prefix="strateo-sefaz-tls-") as path:
            key = Path(path, "key.pem")
            cert = Path(path, "cert.pem")
            run(["openssl", "req", "-new", "-x509", "-newkey", "rsa:2048", "-nodes",
                 "-days", "1", "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost",
                 "-keyout", str(key), "-out", str(cert)], check=True, capture_output=True)
            requests = []

            class Authority(BaseHTTPRequestHandler):
                def log_message(self, *_):
                    pass

                def do_POST(self):
                    requests.append((self.path, self.connection.getpeercert()["subject"]))
                    self.rfile.read(int(self.headers["Content-Length"]))
                    payload = soap("retConsStatServ", "<tpAmb>2</tpAmb><cStat>107</cStat>")
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(payload)

            with ThreadingHTTPServer(("127.0.0.1", 0), Authority) as server:
                authority = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                authority.load_cert_chain(cert, key)
                authority.load_verify_locations(cert)
                authority.verify_mode = ssl.CERT_REQUIRED
                server.socket = authority.wrap_socket(server.socket, server_side=True)
                thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
                thread.start()
                try:
                    endpoint = f"https://localhost:{server.server_port}/status"
                    caller = ssl.create_default_context(cafile=cert)
                    client = SefazClient("SP", Model.NFE, Environment.HOMOLOGATION, caller)
                    client.route = replace(client.route, endpoints={Service.STATUS: endpoint})
                    with self.assertRaises(SefazError):
                        client.status()
                    caller.load_cert_chain(cert, key)
                    self.assertEqual(client.status().code, 107)
                    client.route = replace(client.route, endpoints={
                        Service.STATUS: endpoint.replace("localhost", "127.0.0.1"),
                    })
                    with self.assertRaises(SefazError):
                        client.status()
                    self.assertEqual(requests, [("/status", ((("commonName", "localhost"),),))])
                finally:
                    server.shutdown()
                    thread.join()
