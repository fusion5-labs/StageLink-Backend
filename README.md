<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b0f19,30:171d32,70:27214e,100:0b0f19&height=180&section=header&text=STAGELINK&fontSize=62&fontColor=f1f5f9&fontAlignY=38&desc=Backend%20Services%20for%20Live%20Entertainment&descAlignY=62&descSize=18" alt="StageLink Backend" width="100%" />

# StageLink Backend

**Fusion-5 | NestJS + TypeScript + Prisma + PostgreSQL + FastAPI**

![Project](https://img.shields.io/badge/Project-StageLink-6366f1?style=flat-square)
![Phase](https://img.shields.io/badge/Phase-Initial_Scaffold-orange?style=flat-square)
![Node](https://img.shields.io/badge/Node.js-24.x-339933?style=flat-square)

</div>

## Repository status: initial scaffold

This is the **base commit for a NEW backend repository**. It includes real configuration,
dependency lockfile, shared services, Prisma foundation, Docker infrastructure, CI,
setup scripts and feature-folder placeholders. Member business logic arrives through
subsequent feature branches. **Do not deploy or migrate a partial stage.**

## Project structure

```text
fusion5-backend-stagelink/
|-- .github/                   GitHub Actions and PR template
|-- backend/
|   |-- api/src/               NestJS HTTP API and feature modules
|   |-- worker/src/            Background jobs and queue consumers
|   |-- shared/                Config, database, storage and logging
|   |-- prisma/                Schema and chronological migrations
|   |-- ai/                    Internal FastAPI service (member 5)
|   |-- scripts/               Backend setup and integration checks
|   |-- tests/                 TypeScript tests
|   |-- package.json           Node workspace (run npm here)
|   `-- package-lock.json
|-- contracts/                 OpenAPI contract output
|-- packages/contracts/        Generated frontend types
|-- docs/
|   |-- backend/               Technical design and operations
|   |-- team/                  Five-member contribution guide
|   |-- validation/            Source integrity and checks
|   `-- reference/             Original upstream README backup
|-- infra/                     Docker Compose and hosting setup
|-- scripts/                   Repository-level Git/validation helpers
|-- CONTRIBUTING.md            Team development process
|-- MEMBER_SCOPE.md            Member-by-member ownership
|-- AGENTS.md                  Development conventions
`-- README.md                  This repository landing page
```

## Five members and branches

| Order | Owner | Responsibility | Branch |
| --- | --- | --- | --- |
| 01 | Kodikara | Visitor and customer, auth, profiles, briefs and media | `feature-visitor` |
| 02 | Pabara | Artists, portfolios, gigs, packages and availability | `feature-artist` |
| 03 | Disanayaka | Renter equipment, inventory and listing management | `feature-renter` |
| 04 | Hesitha | Booking, quotations, chat, payments and settlements | `feature-booking` |
| 05 | Hettiarachchi | Administration, support, analytics and AI | `feature-admin` |

## How to contribute

**Required integration order: Base > Member 1 > Member 2 > Member 3 > Member 4 > Member 5.**
Each member branch starts from the latest integrated `main`, not directly from the initial
scaffold. Each stage has its own `apply_member.py`; it updates local project files only.
Run its `--check` command before `--apply`. Review changes in VS Code Source Control,
then commit/push/merge only when your team explicitly decides to do so.

See [CONTRIBUTING.md](CONTRIBUTING.md), [MEMBER_SCOPE.md](MEMBER_SCOPE.md),
[the Sinhala integration guide](docs/team/GIT_WORKFLOW_SINHALA.md) and
[shared integration rules](docs/team/SHARED_FILES.md).

## After all five feature branches are integrated

Requirements: Node.js `>=24.22.1 <25`, Python 3.12 for local AI development,
Docker Compose for backing services.

```bash
cd backend
npm ci
npm run db:generate
npm run typecheck
npm test
```

For a fully integrated backend, see [the setup documentation](docs/backend/README.md).
Do not commit `.env` files or actual provider credentials.

## Source integrity

The original uploaded backend contains **407 files**. The complete member packages
reconstruct these paths in order; source bytes are preserved except for this intentional
GitHub-ready README replacement. The upstream README is preserved at
`docs/reference/README_FROM_UPLOADED_SOURCE.md`.

---

StageLink Backend | Team Fusion-5 | Academic project
