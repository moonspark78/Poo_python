import http.client
import socket
import shutil

def check_connection(host):
    try:
        conn = http.client.HTTPSConnection(host, timeout=5)