# Samae AI — Design (2026-12-19)

## Intent

Demo OpenMAIC v1.7.0 at Samae School Group (Bouskoura) on 2026-12-19 at 10:00 (30-minute slot) as **Samae AI**, branded with the school's identity, driven by one Google Gemini API key, with Moroccan-context content and six ready courses covering the end of semester 1 of the Moroccan program.

## Goals

- Public Railway deployment `Samae AI` backed by Railway PostgreSQL and GitHub `mohamedhousniphd/samae-ai`.
- Brand: mySAMAE logo + `AI` lockup, palette `#00529C` / `#D5ECF5` / white, title and metadata `Samae AI`.
- UI default French (`fr-FR`), English and Arabic available in the language switcher.
- Generation always uses Moroccan context: Moroccan first names, places, MAD, Moroccan curriculum/exam style — in French, Arabic and English courses.
- Google key powers chat/course generation with **Gemini 4 Hydrogen** (fast Gemini 4 tier), fallback **Gemini 4 Neon** / **Gemini 3.8 Flash**; images via Nano Banana; audio via Gemini 3.8 Flash-Lite TTS.
- Access: single shared library, access code, provider settings locked server-side.
- Six fast-format demo courses (8–12 slides, narration, generated images, quiz) and a live audience-request flow.

## Non-goals

- Multi-tenant accounts for attendees.
- Video export / render service.
- Upstream feature rewrites; keep patches small and rebase-friendly.

## Constraints

- MIT license and upstream attribution kept.
- API key only as Railway secret; never committed or exposed to the browser.
- Demo-ready by 09:30 Morocco time; courses by 09:25.

## Approaches

- **A (chosen): fresh fork of upstream v1.7.0 + minimal config/prompt patches + Docker on Railway + managed Postgres.** Keeps new features, clean history, fast rollback.
- B: update old `~/ostadai` fork (v1.3, OstadAI branding). Faster to find but misses v1.7.0 workbench/PBL and old Railway deploy failed. Rejected.
- C: deploy upstream unmodified and brand via env only. No Moroccan names, no French default, no logo. Rejected.

## Design

### Brand + locale
- `app/layout.tsx` metadata/title/description/icons; `public/samae/` logo assets derived from the school's `mySAMAE` logo and favicon.
- Global CSS variables and landing/workbench accents switched to Samae blue/light blue.
- `lib/i18n/types.ts` default `fr-FR`; `supportedLocales` order FR, AR, EN first; French becomes fallback.

### Moroccan context
- New `lib/server/generation/moroccan-context.ts` exporting `SAMAE_MOROCCAN_CONTEXT`, appended to:
  - outline prompt (all modes via `buildOutlinePrompt` / local outline wrappers),
  - scene generation prompts,
  - agent-profile generation prompt.
- Directive: use Moroccan first/last names (not French), Moroccan cities/places/currency/examples, refer to the Moroccan official curriculum and exam conventions; language directive still controls the output language.

### Models
- Extend Google chat catalog and metadata with `gemini-4-hydrogen` (thinking levels, 1M context) and `gemini-4-neon`; keep existing models.
- Extend Nano Banana catalog with `gemini-nano-banana-3` and `gemini-3.1-flash-image`.
- `openmaic.yml`:
  - provider `google` (presset google, `${GOOGLE_API_KEY}`, models incl. `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-3.8-flash`) for chat.
  - provider `nano-banana` (preset nano-banana, same key) for images.
  - provider `google-tts` (preset google-tts, same key) for TTS.
  - slots: `llm: google:gemini-4-hydrogen` (thinking low, fallback `google:gemini-4-neon`), `image: nano-banana:gemini-3.1-flash-image`, `tts: google-tts:gemini-3.8-flash-lite-tts`; `video: null`; `allowUserKeys: false`; `lock: all` not used because image/tts need resolution — lock explicit slots `[llm, agent, image, tts, video]` as supported.
- Env: `GOOGLE_API_KEY`, `OPENMAIC_CONFIG=openmaic.yml` (or repo-root file), `OWNER_SINGLE_USER=true`, `ACCESS_CODE`, `DATABASE_URL` from Railway Postgres.

### Courses (fast format)
| Niveau | Matière | Sujet fin S1 | Langue |
|---|---|---|---|
| Maternelle GS | Éveil maths | Nombres 1–10 et formes géométriques | FR |
| Primaire 6e AEP | Maths | Nombres décimaux : opérations et problèmes | FR |
| Collège 3AC | Maths | Théorème de Pythagore | FR |
| Lycée 2e Bac PC | Maths | Limites et continuité | FR |
| Primaire 6e AEP | Arabe | الجملة الفعلية: الفعل والفاعل والمفعول به | AR |
| Primaire 6e AEP | Anglais | My daily routine & telling the time | EN |

Each prompt requests: 8–10 slides, 1 quiz, narration audio, 2–3 generated images only where useful, Moroccan names/examples, end-of-semester-1 revision angle.

### Demo runbook
- French `DEMO_SAMAE_AI.md`: 30-minute sequence, links, live audience prompt list, fallback ZIPs, troubleshooting.

## What is left to the builder (calls made)

- Railway workspace: `cefisgroupe's Projects` (same workspace as existing projects), new project `Samae AI`.
- Domain: Railway-generated HTTPS domain; no custom domain.
- Access code generated and shared with the presenter only.
- Use native execution (single session), no subagents, given the <2h deadline.
