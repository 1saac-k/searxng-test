import ssl
import sys

_orig_create_default_context = ssl.create_default_context


def _patched_create_default_context(*args, **kwargs):
    ctx = _orig_create_default_context(*args, **kwargs)
    ctx.verify_flags &= ~ssl.VERIFY_X509_STRICT
    return ctx


ssl.create_default_context = _patched_create_default_context

print("[sitecustomize] VERIFY_X509_STRICT disabled on default SSL contexts", file=sys.stderr, flush=True)
