---
name: private-object-storage
description: "Use when designing or auditing private storage buckets, object ACLs, upload/download grants, short-lived signed URLs, tenant object isolation or lifecycle rules."
---

# Private Object Storage

## Purpose and inputs
Default non-public access for private objects; only a verified principal with object/action authorization can receive bounded access. Object keys are identifiers, not permissions.

## Execution
1. Inventory buckets/containers, sensitivity classes, public assets versus private records, access actors, IAM and resource policies, CDN/cache links, backups and replication.
2. Separate public media and private data; remove unintended anonymous/list access and configure encryption, region and retention based on approved policy. Check effective policies, not ACL alone.
3. Authorize requested object against tenant and action before minting any signed access. Bound expiry, method/object scope and allowed metadata as provider supports; treat signed URLs as bearer capabilities.
4. Use dedicated service identity with least privilege and avoid keys or tokens in logs/referrers. Handle revocation and lifecycle limits explicitly; prefer proxy checks if immediate revocation required.
5. Test synthetic object direct anonymous access, same-tenant allowed, cross-tenant denied, expired grant, wrong method, list denial and cached/private responses. Check policy with actual deployment identity.
6. Document cleanup and lifecycle/backup implications; do not delete real objects, change storage policy or test production without authorized scope.

## Responsibilities
- Junior: classify synthetic objects and inventory effective access.
- Mid: implement access-mediated signed grants and test boundaries.
- Senior: review token lifetime, CDN/cache and cross-service principals.
- Lead: own lifecycle, regional and retention policy.
- Reviewer: independently exercise anonymous/tenant/expiry cases and confirm real access controls.

## Standards and limits
ASVS 5.0.0 https://asvs.owasp.org/downloads/; AWS S3 Block Public Access https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html and presigned URLs https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html apply only to S3; use analogous exact provider docs elsewhere.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A synthetic invoice attachment resides in private container; viewer A receives short-lived GET grant for A's object after authorization. B cannot obtain grant, anonymous fetch fails, and protected response cannot be served from shared public cache.

## Failure cases
Storage path includes tenant name but policy allows anyone to list; issuing signed URL before checking owner; leaked URL used beyond expected access because expiry was misunderstood.

## Review and completion gate
Sensitivity/access inventory, effective policy and identity evidence, anonymous/role/tenant/expiry/cache negative tests, lifecycle and limits recorded.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
