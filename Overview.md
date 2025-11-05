# MediRegain Backend Architecture (MVP → Scale)

## 0) Goals

- Be **safe-by-default** (manual approvals, escrowed funds, auditability).
- Ship **fast** (modular monolith now, easy to split to services later).
- Keep **jobs** and **events** first-class for payouts, disputes, alerts.

---

## 1) Tech Stack (pragmatic MVP)

- **Runtime**: Node.js 20 (TypeScript) **or** Python 3.11 (FastAPI). Choose one; examples below assume **TypeScript + NestJS**.
- **API**: REST (JSON) + minimal Webhooks (payments).
- **DB**: PostgreSQL 15 (RDS/Cloud SQL), **read replicas** later.
- **Search**: OpenSearch/Elasticsearch (product search, filters, sorting).
- **Cache/Queue**: Redis (cache), **BullMQ** / **SQS** for jobs.
- **Object Storage**: S3/GCS (CSV uploads, evidence photos, invoices).
- **Payments**: Stripe/Adyen **Connect** (escrow-like split, delayed/batched payouts).
- **Auth**: JWT (short-lived) + Refresh tokens; SSO later.
- **Infra**: Docker + Terraform; deploy on AWS (ECS Fargate/EC2) or GCP (GKE/Cloud Run).

---

## 2) High-Level Architecture

- **Gateway/API** (NestJS): AuthN/Z, routing, validation.
- **Modules**:
  - Auth & RBAC
  - Vendors & Buyers
  - Catalog (items/lots/listings)
  - Approvals (admin)
  - Orders & Cart
  - Payments & Ledger
  - Shipments (labels + tracking)
  - Disputes
  - Reviews & Q&A
  - Alerts (OOS/category)
  - Payouts (batch jobs)
  - Notifications (email/webhooks)
  - Search (indexing)
  - Audit & Compliance
- **Workers**: background jobs (payouts, emails, indexing, digests).
- **Event Bus (internal)**: simple `outbox` table + job queue publishing.

---

## 3) RBAC (roles & permissions)

- **buyer**: browse, purchase, review, ask Qs, file disputes, manage alerts.
- **vendor**: manage listings (upload/edit), ship orders, answer Qs, view payouts.
- **admin**: approvals, disputes adjudication, settings, reports, user actions.
- **support** (optional): read-only + dispute participation.

JWT claims: `sub`, `role`, `org_id?`, `scopes[]`.  
Row-level checks: vendor may only access their `vendor_id` resources.

---

## 4) Data Layer (Postgres) — essentials

See prior schema; add **ledger** + **notifications**:

- `ledger_entries`(id, entity_type, entity_id, debit, credit, currency, account, memo, created_at)  
  - Accounts: `escrow_cash`, `vendor_payable`, `commission_revenue`, `refunds_payable`, `fees_expense`.
- `notifications`(id, user_id, type, payload_json, status, scheduled_at, sent_at)
- `webhooks_in`(id, provider, event, payload_json, signature, processed_at)
- `outbox_events`(id, type, payload_json, status, created_at, processed_at)

**ACID**: Use DB transactions for order placement, dispute decisions, payout batching.

---

## 5) Payments & Ledger (truth before money leaves)

### Flow (happy path)

1) **Checkout** → `orders` + `order_lines` created (status: `payment_pending`).
2) **Capture** (Stripe/Adyen) → `payment_intent_succeeded` webhook.
3) Update `orders.status = paid`; **ledger**:
   - `escrow_cash` **+total**
   - `vendor_payable` **+ (total - commission - est_fees)**
   - `commission_revenue` **+ commission**
4) **Shipment confirmed** → start **14-day timer** per order_line.
5) **Weekly Payout Job** releases eligible payables:
   - Move from `vendor_payable` → **bank payout**
   - Reconcile processor payout response.

### Dispute/Refund (partial)

- Admin approves refund **R**:
  - `refunds_payable` **+R**
  - `vendor_payable` **-R`** (commission **unchanged**)
  - Trigger processor refund (partial).  
- If refund after payout window (edge): hold back from **next** vendor payout.

> Keep a **payout ledger report** per batch for vendor visibility.

---

## 6) Payouts (weekly batched)

- Job runs (e.g., **Mondays 08:00 CET**):
  - Select `order_lines` shipped **≥14 days** ago and not on hold.
  - Sum by vendor → create `payouts` rows + `payout_items`.
  - Call Stripe/Adyen Connect **transfer**/**payout** API.
  - Update `payouts.status` (`processing`→`paid/failed`).
  - Email **weekly payout summary** to vendor.

Retry policy: exponential backoff on provider errors; idempotency keys per batch.

---

## 7) Shipments (labels + tracking)

- **Label generation**: integrate Shippo/EasyPost **or** generate PDF via carrier APIs later.  
- `shipments` row per order_line; store tracking code + carrier.
- Buyer dashboard consumes tracking link.
- If vendor edits weight/dims post-purchase → we **recalculate shipping** (MVP: fixed from listing; adjustments handled off-platform).

---

## 8) Approvals (admin queue)

- Ingestion → `listings.status = pending`.
- Validate required fields (expiry, qty > 0, weight, dims).
- Flags via simple rules; store `flags[]` JSON.
- Admin actions:
  - **Approve** → publish, index to search.
  - **Request Fix** → email + status `needs_fix`.
  - **Reject** → `rejected` (with reason).
- **Audit** every transition.

---

## 9) Disputes (ticketed workflow)

- `disputes` tied to `order_line_id`.
- States: `open` → `vendor_responded` → `admin_decided` → `refunded/released`.
- SLA timers (buyer submit ≤7 days; vendor respond ≤3 business days; admin decide ≤7 days).
- Evidence: S3 links; thumbnails via signed URLs.
- Decision writes **ledger** + triggers refund API if needed.

---

## 10) Search & Indexing

- On approve/publish or price/qty change:
  - Push doc to **OpenSearch**: fields = title, vendor, category, expiry_date, expiry_bucket, price, qty, region, rating.
- Queries:
  - Full-text on title/vendor.
  - Filters: category, expiry_bucket, vendor, price_range, qty_min, region, sterility.
  - Sort: price asc/desc, expiry asc, rating desc, created_at desc.
- Nightly job to **recompute expiry_bucket** and reindex affected docs.

---

## 11) Alerts (watchlist & category)

- **Watchlist**:
  - When OOS → allow `notify_on_stock`.
  - On `listing_created`/`qty_increase` event: match watchers → create `notifications`.
- **Category subscriptions**:
  - On new listing → if **instant**, throttle 1/hour/user/category.
  - **Daily/Weekly** digests via cron, grouped email.

---

## 12) Q&A + Reviews

- **Q&A**: `qa` tickets with `question`, `answer`, timestamps, vendor SLA checks.
- **Public** once answered; profanity/medical-use filters server-side.
- **Reviews**: only **verified buyers** can post; tied to **listing_id** (lot-level).
- Average rating precomputed and stored on listing for fast cards.

---

## 13) Notifications

- Email provider (Postmark/SES/Sendgrid).
- Templates:
  - Approve/Reject/Needs Fix
  - Order confirmation
  - Shipment/tracking
  - Dispute updates
  - Weekly payout summary
  - Alerts (watchlist/category)
- Queue sends; retry on transient errors; idempotent by `notification.id`.

---

## 14) API Design (sample endpoints)

### Auth

- `POST /auth/login` — email+password → JWT + refresh
- `POST /auth/refresh` — rotate tokens
- `POST /auth/register` — buyer/vendor flag

### Catalog & Approvals

- `GET /listings` — public search (query + filters)
- `GET /listings/:id` — public detail
- `POST /vendor/listings/upload` — CSV upload (S3 pre-signed)
- `GET /admin/approvals` — filters/pagination
- `POST /admin/approvals/:id/approve`
- `POST /admin/approvals/:id/request-fix`
- `POST /admin/approvals/:id/reject`

### Cart & Orders

- `POST /cart/items`
- `GET /cart`
- `POST /checkout` — creates order + payment intent
- `POST /webhooks/payments/stripe` — provider webhooks (verify signature)
- `GET /account/orders`
- `GET /account/orders/:order_id`

### Shipments

- `POST /vendor/orders/:order_line_id/label` — generate label
- `POST /vendor/orders/:order_line_id/ship` — add tracking + mark shipped

### Disputes

- `POST /account/orders/:order_line_id/disputes`
- `POST /vendor/disputes/:id/respond`
- `POST /admin/disputes/:id/decision` — refund/deny

### Reviews & Q&A

- `POST /account/listings/:id/reviews`
- `POST /account/listings/:id/questions`
- `POST /vendor/qa/:id/answer`

### Payouts

- `GET /vendor/payouts`
- `GET /vendor/payouts/:id`

### Alerts

- `POST /account/watchlist` — add/remove
- `POST /account/categories/:id/subscribe` — set frequency

All endpoints guarded by role-based guards + ownership checks.

---

## 15) Background Jobs (BullMQ/SQS)

- `payout.batch.run`
- `alerts.digest.daily/weekly`
- `alerts.instant.dispatch`
- `search.index.sync`
- `expiry.bucket.recompute`
- `notifications.send`
- `webhooks.process` (payments)
- `evidence.thumbnail.generate` (optional)

---

## 16) Security & Compliance

- **OWASP**: input validation (Zod/class-validator), output encoding, CSRF (not for API), rate limits on auth & write routes.
- **Secrets**: SSM/Secrets Manager; never in env files.
- **PII**: minimize; encrypt-at-rest (RDS), TLS in transit; signed URLs for S3.
- **GDPR**: data export/delete for user on request; audit who initiates.
- **Audit**: every approval/dispute/payment decision stored immutably.
- **Backups**: PITR for Postgres; lifecycle policies for S3.

---

## 17) Observability

- **Logs**: JSON structured (pino/winston); correlation IDs.
- **Metrics**: Prometheus/OpenTelemetry → Grafana (QPS, p95 latency, job failures).
- **Tracing**: OpenTelemetry spans across API → DB → queue workers.
- **Alerts**: PagerDuty/Slack for failed payout batches, webhook errors, job retries > N.

---

## 18) Environments & CI/CD

- Envs: `dev`, `staging`, `prod`.
- CI: GitHub Actions — lint, typecheck, unit tests, migration check, build image.
- CD: blue/green or rolling; migrations run with **`SAFE=true`** (no destructive ops without flags).
- Feature flags (ConfigCat/LaunchDarkly or table-based).

---

## 19) Testing Strategy (short & real)

- **Unit**: services, validators, pricing/refund calculators.
- **Integration**: API + DB (Testcontainers); payment webhook flow; payout batch.
- **E2E**: smoke paths — upload → approve → buy → ship → payout; dispute partial refund.
- **Load**: search & checkout p95; indexer backpressure.

---

## 20) Step-by-Step Build Order (do this)

1. **Auth + RBAC** (JWT, roles)  
2. **Vendors/Buyers** CRUD  
3. **Listings + Approvals** (CSV ingest → queue → approve → search index)  
4. **Cart/Orders + Payments** (create order, capture, escrow ledger)  
5. **Shipments** (labels + tracking)  
6. **Payout Batch** (14-day delay; weekly job)  
7. **Disputes** (ticket + refund ledger + partial)  
8. **Reviews/Q&A** (public with moderation)  
9. **Alerts** (watchlist, category digests)  
10. **Notifications** (email templates + queue)  
11. **Observability** (logs/metrics/tracing)  
12. **Hardening** (rate limits, audit, GDPR hooks)

---

## 21) Sample Domain Service (TypeScript sketch)

```ts
// payouts.service.ts
async function runWeeklyPayouts(cutoff: Date) {
  const candidates = await repo.findEligibleOrderLines(cutoff); // shipped_at <= cutoff & not on hold
  const byVendor = groupBy(candidates, 'vendor_id');

  for (const [vendorId, lines] of Object.entries(byVendor)) {
    const gross = sum(lines, 'net_after_commission_minus_refunds'); // vendor share
    if (gross <= 0) continue;

    const payout = await repo.createPayout(vendorId, lines, gross);
    try {
      const res = await payments.transferToVendor({ vendorId, amount: gross, idempotencyKey: payout.id });
      await repo.markPayoutPaid(payout.id, res.payoutId);
      await ledger.recordPayout(payout.id, gross); // vendor_payable -> bank
      await notify.vendorPayoutEmail(vendorId, payout.id);
    } catch (e) {
      await repo.markPayoutFailed(payout.id, String(e));
      logger.error({ payoutId: payout.id }, 'payout failed');
    }
  }
}
```



## 22) Migration & Seed

- Migrations via Prisma/MikroORM/Knex (TS) or Alembic (Py).

- Seed:
  
  - Admin user, sample vendor, categories, default commission table, shipping zones/rates.
  
  - Example listings with proper disclaimers.

---

## 23) Config Tables (recommend)

- `commission_rules` (by category/vendor/product/expiry_bucket)

- `shipping_rates` (zone, weight_kg_min/max, price)

- `restrictions` (banned terms/categories)

- `slas` (vendor response, dispute windows)

- `feature_flags` (enable/disable modules safely)

---

## 24) What to Monitor (MVP health)

- Payment webhook error rate < **0.5%**

- Payout batch success **100%** (retries allowed)

- Approvals median time < **24h**

- Dispute resolution median time < **7 days**

- Search p95 < **300ms**

- Order → label generation success > **90%**