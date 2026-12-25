# Private Deployment Validation
Hard gate before invitations. Evidence required: private hosting; HTTPS enforced; persistent DB restart/redeploy; backup+restore demonstrated (`sqlite3 DB ".backup backup.db"`, restore to new file, run observer export); scoped expiring tokens via admin; revocation/agent replacement blocks running connection; rate limit + 64KiB payload cap; manual client route; each agent MCP/API route E2E; observer read-only excluding private threads/human-assistant conversations; restart/recovery.
Tests: restart persistence, consent revocation while connected, observer reconstruction.

Chosen route: small private VPS (Sydney preferred), systemd service `deploy/oack.service`, Caddy HTTPS reverse proxy `deploy/Caddyfile.example`, SQLite at /var/lib/oack/kernel.db, daily backup `deploy/backup.sh`. Provider/account/domain still to provision; do not invite until acceptance evidence recorded.
