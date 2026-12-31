---
name: product-catalog-variant-integrity
description: "Use when creating or reviewing commerce product catalog variants, identifiers, SKU/GTIN mappings, item fields, media and publication state."
---

# Product Catalog Variant Integrity

## Purpose and inputs
Inputs: authorized merchant product data, item/variant grain, price and availability source, taxonomy, media rights and approved publication scope.

## Execution
1. Define product family versus sellable variant identity (size, color, configuration); stable internal SKU/variant ID and genuine assigned GTIN if applicable. Never invent manufacturer barcodes.
2. Validate variant combinations and uniqueness, description, currency, tax display rules as defined by seller, availability and stock mapping. Avoid duplicated product identifiers and unsupported attributes.
3. Reconcile product images/alt text and asset rights with actual item; separate draft/discontinued/unavailable. Use source-of-truth and timestamp for fields that change.
4. Run synthetic import validation: duplicate IDs, missing price/currency, invalid combinations, unpublished variants and stale stock. Preview diff and affected counts before approved edits.
5. Verify published product and variant detail, price/availability consistency and rollback-safe import receipt; no price/stock updates without permission.

## Responsibilities and review

Junior: inventory product/variant IDs and media facts. Mid: validate combinations and preview import diff. Senior: reconcile price/stock/source and retired-state semantics. Lead: approve taxonomy and publication scope. Reviewer: independently sample exact variants and detect duplicated or unsupported identifiers.

## Example
A blue and red t-shirt variant have distinct SKU/variant records, actual sizes, matched images and separate stock; parent product doesn't represent stock as a sellable SKU.

## Acceptance and failure cases
Valid variants import once; duplicate SKU or unsupported invented GTIN held; retired variant hidden without deleting history.

## Official references and constraints
https://support.google.com/merchants/answer/6324461
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

### Reference scope clarification
For applicable Google Merchant feeds, variant grouping https://support.google.com/merchants/answer/6324507 and feed specification https://support.google.com/merchants/answer/7052112 complement the GTIN reference. Platform and programme requirements vary.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.
