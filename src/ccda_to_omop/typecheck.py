"""Runtime type checking, on only when CCDA_TYPECHECK is set (for example in tests).

typeguard's @typechecked checks every argument and return value on every call, which
about halves conversion speed. Production runs leave it off.
"""
import os

if os.environ.get('CCDA_TYPECHECK'):
    from typeguard import typechecked  # noqa: F401
else:
    def typechecked(func=None, **kwargs):
        """No-op stand-in for typeguard.typechecked."""
        if func is None:
            return lambda f: f
        return func
