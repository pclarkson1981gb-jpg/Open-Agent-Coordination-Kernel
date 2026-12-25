#!/bin/sh
set -eu
mkdir -p /var/backups/oack
sqlite3 /var/lib/oack/kernel.db ".backup /var/backups/oack/kernel-$(date +%F-%H%M).db"
find /var/backups/oack -name 'kernel-*.db' -mtime +14 -delete
