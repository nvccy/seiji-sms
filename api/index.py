import os
import sys
from urllib.parse import parse_qsl, urlencode

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app as flask_app


def app(environ, start_response):
    qs = environ.get("QUERY_STRING", "")
    if "__path" in qs:
        path = "/"
        kept = []
        for k, v in parse_qsl(qs, keep_blank_values=True):
            if k == "__path":
                path = v or "/"
            else:
                kept.append((k, v))
        environ["PATH_INFO"] = path
        environ["QUERY_STRING"] = urlencode(kept)
    return flask_app(environ, start_response)
