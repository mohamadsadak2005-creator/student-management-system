# Changelog

All notable changes of the Student Management System are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/) and
[Semantic Versioning](https://semver.org/).

## [1.0.0] — 2026-12-04

### Added
- Instant search dropdown with grouped student/course results and full keyboard navigation.
- Command palette (`Ctrl`/`Cmd` + `K`) with quick actions and live student/course lookup.
- Sortable and paginated student and grade tables with accessible pagination controls.
- Quick-grade modal on the student file, redirecting back to the student after saving.
- Toast notifications, page-transition progress bar, skip link and illustrated empty states.
- Dashboard pass-rate gauge, average per programme and recent grade activity feed.
- Dashboard charts for the pass rate per course and the average mark per assessment type.
- Professional SVG logo (mortarboard, open book and tassel) in the sidebar, footer, transcript
  and favicon, with hover shine and entrance animation.
- Keyboard shortcuts panel (`?`) and an installable PWA shell (manifest, app icons, service worker,
  branded offline fallback).
- Toast notifications with category glyphs and a countdown bar.
- Sprint status card in the sidebar: final increment, delivered story points and progress.
- Light and dark colour schemes, persisted in `localStorage` and applied before the first paint.
- Motion design: staggered entrances, animated KPI counters, animated distribution bars,
  hover elevation and `prefers-reduced-motion` support.
- Keyboard shortcut `/` to focus the global search, `Esc` to clear it.
- Print-friendly A4 academic transcript (`/students/<id>/print`).
- CSV exports for students, courses and grades with UTF-8 BOM and formula-injection protection.
- GitHub Actions CI workflow, Pull Request and user-story issue templates.
- Complete documentation set: sprint report, Git workflow, tool integration, testing strategy,
  ClickUp setup guide and import file.

### Changed
- Design system rewritten (tokens, accents, typography, focus states).
- Warm "brick and ember" palette (brick, terracotta, espresso, amber, olive) for both themes,
  including the logo, favicon, app icons and social card.
- Larger, more comfortable type scale across the whole interface (readability pass on all pages).
- Test suite expanded to 71 automated tests (search API, pagination, sorting, redirect safety).

## [0.2.0] — Sprint 2 — 2026-11-27

### Added
- Academic transcript with weighted average, credits earned and jury decision (US04).
- Edition of a student record with email uniqueness (US02).
- Global search across students and courses (US06).
- Dashboard with KPI cards, distribution, ranking and programme split (US07).
- Read-only JSON API and `/health` endpoint (US08).
- 24 additional automated tests.

### Fixed
- Rounding of the weighted average to two decimals.
- Decimal comma accepted when entering a mark.

## [0.1.0] — Sprint 1 — 2026-11-06

### Added
- Flask application factory, configuration profiles and SQLite schema.
- Student registration with automatic academic number and validation (US01).
- Grade capture with 40/20/40 weighting and duplicate control (US03).
- Course catalogue with CRUD and cascade deletion (US05).
- Deterministic seed data (`flask seed`).
- 17 automated tests and the first CI job.

## [0.0.1] — 2026-11-02

### Added
- Project bootstrap: repository, `.gitignore`, requirements, base layout and Agile artefacts.
