# context/conventions.md  (read by the agent on every task)

## Rate limiting
- Key on (IP + username) together. Never IP alone (shared connections);
  never username alone (lets an attacker lock a victim out).
- Limits come from config, never hardcoded.
- Storage is Redis, never in-memory (must survive across instances).
- The login tests guard the key. To check the Redis rule, run two instances.
