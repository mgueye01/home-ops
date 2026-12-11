"""Keep Paperless' shared cache readable across the 3.5.1 / 3.6.0 boundary.

Backport the upstream signed-cache format to the old runtime before upgrading.
Only Django cache keys are namespaced; Celery queues/results remain unchanged.
Do not remove this backend on an image-only revert to 3.5.1.
"""
import logging

from django.core.cache.backends.redis import RedisCache
from paperless.signed_pickle import (
    SignedPickleError,
    signed_pickle_dumps,
    signed_pickle_loads,
)

logger = logging.getLogger(__name__)


class SignedSerializer:
    def dumps(self, obj):
        # Preserve Redis' atomic incr/decr behavior; bool must remain serialized.
        if type(obj) is int:
            return obj
        return signed_pickle_dumps(obj)

    def loads(self, data):
        try:
            return int(data)
        except ValueError:
            pass
        try:
            return signed_pickle_loads(data)
        except SignedPickleError:
            logger.warning("Ignoring cache entry with invalid signature")
            return None


class SignedRedisCache(RedisCache):
    def __init__(self, server, params):
        params = dict(params)
        params["OPTIONS"] = dict(params.get("OPTIONS", {}), serializer=SignedSerializer)
        # Never reinterpret legacy unsigned cache values as signed pickle.
        # Keep the SAME namespace on upgrade and image-only Git revert.
        params["KEY_PREFIX"] = params.get("KEY_PREFIX", "") + ":homelab-signed-v1"
        super().__init__(server, params)
