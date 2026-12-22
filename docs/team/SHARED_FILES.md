# Shared integration — role ownership and safe fresh-repo workflow

The uploaded backend contains **407 source files**. Three true shared executable source files require coordinated changes:

1. `backend/api/src/app.ts` — controller imports, dependency and NestJS module registration.
2. `backend/prisma/schema.prisma` — one global database schema with **112 models**. Model blocks are assigned to each member in `shared_contributions/prisma_models_owned.prisma.part` (relationships span owners).
3. `backend/worker/src/main.ts` — common BullMQ worker; auth/media tasks align with Member 1, booking-document/reminder tasks with Member 4, campaigns with Member 5, common dispatcher with Base.

Each `shared_contributions/` folder includes the respective source snippets/diffs. They are **reference fragments**, not files to overwrite the root `app.ts` or schema with. `project/` is the applied source overlay: its cumulative shared files are in integration order, with **the exact final uploaded original code in Stage 05**. Put the shared file changes on sequential branches, not five unrelated branches from the same Base.

Other shared resources such as `backend/shared/`, Docker configs, dependencies, CI and common scripts have a **Base integrating owner** or a documented feature owner. This is a practical responsibility split, not proof of historical authorship.

The file ownership report records **every uploaded file exactly once** (three shared files separately). All 99 original Prisma migration SQL files keep their original path and exact bytes. Migration timestamps interleave between roles; don't migrate a production DB from partial stages.

Do **not** run this member division against an existing integrated repo. This is for a NEW, EMPTY Git repo with empty GitHub setup (do not auto-create README on GitHub).
