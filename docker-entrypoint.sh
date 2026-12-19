#!/bin/sh
# Samae AI: Railway mounts persistent volumes as root. Fix ownership of the
# data directory (courses media, audio, usage) before dropping to the
# unprivileged nextjs user, so generated assets survive restarts/redeploys.
set -e
mkdir -p /app/data
chown -R nextjs:nodejs /app/data 2>/dev/null || true
exec su-exec nextjs:nodejs "$@"
