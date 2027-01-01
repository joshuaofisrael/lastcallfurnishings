# Legal holds (reversible)

Joshua Israel Ventures LLC legal-gate sprint, January 2027.

Held copies live under this tree so prior content is preserved without deleting evidence.

## Mounting / load advice (`mounting-load-guide/`)

- **Flag:** `LEGAL_HOLD_MOUNTING_LOAD` in `site/legal-holds.js` (default `true`).
- **Why:** Public numeric wall/ceiling load, anchor rating, and DIY mounting advice on guide pages can be followed as structural guidance without a qualified review.
- **Live pages kept at 200:** the public URLs still resolve; held numeric advice is withheld and replaced with manufacturer / CPSC / installer referrals.
- **Restore:** set `LEGAL_HOLD_MOUNTING_LOAD` to `false` only after qualified review, then restore from the `*.held.html` files here (or re-enable held blocks if reintroduced behind the flag).

Do not deploy this branch until the owner approves.
