# StageLink Backend - Member Ownership

The project is split by the **feature responsibility** of each member. Files that are
shared between modules are integrated in sequence and may contain contributions from
several members. Ownership does not imply historical authorship of every existing line.

| Stage | Owner | Branch | Main responsibility | Main areas |
| --- | --- | --- | --- | --- |
| 00 | Base / maintainer | `main` | Build foundation, CI, Docker, Prisma foundation and shared libraries | `.github/`, `backend/shared/`, `infra/`, `backend/scripts/` |
| 01 | Kodikara | `feature-visitor` | Auth, visitor/customer, event briefs, profiles, media and discovery | `backend/api/src/auth/`, `profiles/`, `events/`, `media/`, `catalog/` |
| 02 | Pabara | `feature-artist` | Artist gigs, packages, portfolio, calendars | `backend/api/src/catalog/`, `availability/`, `profiles/` |
| 03 | Disanayaka | `feature-renter` | Equipment rental catalog, renter inventory and fulfillment | `backend/api/src/catalog/`, `bookings/` |
| 04 | Hesitha | `feature-booking` | Bookings, messages, real-time chat, quotations, payments and settlement | `backend/api/src/bookings/`, `payments/`, `worker/` |
| 05 | Hettiarachchi | `feature-admin` | Admin, support, verification, AI, analytics and contracts | `backend/api/src/operations/`, `ai/`, `support/`, `verification/`, `backend/ai/` |

## Shared integrations that require coordination

- `backend/api/src/app.ts` - API controller imports and registrations.
- `backend/prisma/schema.prisma` - models, enums and relations.
- `backend/worker/src/main.ts` - background tasks and registrations.
- Prisma migrations, generated contracts, test fixtures and cross-cutting services may also span roles.

Each package contains `shared_contributions/` as a review aid and a `project/` tree
with the safe, cumulative runnable file snapshots for its integration stage.
**Copy the `project/` payload through the checker, not the `.part` files.**
