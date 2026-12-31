---
name: oauth-oidc-integration
description: "Use when integrating OAuth authorization and OpenID Connect authentication through a trusted identity provider, callback validation, token handling and session management; not designing bespoke auth."
---

# Oauth Oidc Integration

## Purpose and inputs
Inputs: registered client, exact redirect URI, issuer, audience, scopes, client class, session policy and approved provider environment.

## Execution
1. Confirm provider metadata and supported authorization flow; use authorization code with PKCE as appropriate, exact registered redirect, state and OIDC nonce according to flow. Use known libraries, not custom crypto.
2. Validate token signature via trusted issuer keys, issuer, audience, expiry and nonce where applicable; distinguish ID token identity from access token resource authorization. Do not send tokens in URLs/logs.
3. Enforce application authorization independently of identity; handle session fixation, logout/revocation, refresh rotation and expiration using provider guidance.
4. Test callback mismatch, replay/state/nonce errors, wrong issuer/audience, expired token, rotated keys and provider outage in authorized sandbox. Never exercise another user's credentials.
5. Document scopes, token storage, incident/revocation and consent; hold production if integration behavior not verified.

## Responsibilities and review
Security lead reviews flow and token validation; senior verifies callback/state handling; reviewer exercises sandbox negative cases.

## Example
Authorized synthetic OIDC login completes with matching state/nonce and issuer; a token intended for a different app fails even if signed by a trusted key.

## Failure cases
Positive: valid callback produces authorized scoped session; negative: mismatched state or audience denied; revoked session cannot silently renew.

## Official references and constraints
https://www.rfc-editor.org/rfc/rfc9700.html ; https://openid.net/specs/openid-connect-core-1_0.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
