# Synthetic evaluation fixtures — not run

- Positive: One synthetic user action and a response lost after commit, same
  supported operation key across app restart, authoritative receipt confirms
  exactly one effect; no duplicate write on repeated tap.
- Negative: Unsupported idempotency on a timed-out fictional payment/order;
  mark uncertain, query authorized status, do not create a fresh retry.
- Negative: The same local state appears after tenant/session switch; do not
  replay the prior tenant's request. Authorization and identity checks remain.
- Negative: User cancels wait; client cancellation is not a server-effect
  cancellation. Preserve truthful pending/unknown state until reconciled.
