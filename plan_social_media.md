# Implementation Plan: Social Media Management (`my-portofolio`)

## Goal
Add full Social Media link management (CRUD, active toggle, display ordering, and platform icon selection) to `/admin` CMS, and dynamically render active social links in `contactSection` and `footer` across both local and production (Netlify + Supabase) without requiring manual database migrations.

## Architecture & Data Contract
- **Storage**: Persist `social_links` as a JSON array in the existing `settings` table (`key = "social_links"` via `getSetting` / `updateSetting` in `src/lib/db.js`) so production Supabase works immediately with zero manual SQL DDL.
- **Record Schema**:
  ```json
  {
    "id": "string",
    "platform": "github | linkedin | whatsapp | x | medium | instagram | youtube | tiktok | website",
    "label": "GitHub",
    "url": "https://github.com/rfahur11",
    "order": 1,
    "isActive": true
  }
  ```
- **API Endpoints** (`export const dynamic = "force-dynamic"`):
  - `GET /api/social-links`: Returns sorted social links (seeds default 5 links if `social_links` setting is not yet present).
  - `POST /api/social-links`: Validates `platform`, `label`, `url` (must be `http://`, `https://`, or `mailto:`) and appends a new social link.
  - `PUT /api/social-links/[id]`: Updates `platform`, `label`, `url`, `order`, or `isActive` (`const { id } = await params;` per Next.js 16).
  - `DELETE /api/social-links/[id]`: Removes a social link by `id` (`await params`).

## Checklist (Atomic Sub-Steps)
- [x] **Step 1 — Platform Icons & Social Data Helper (`src/app/components/icons.js`, `src/lib/socialLinks.js`)**: Add missing platform SVG/Lucide icon mappings (`InstagramIcon`, `YoutubeIcon`, `TiktokIcon`, `Globe`) and create `src/lib/socialLinks.js` with default seed links, URL validation, and `getSocialLinks` / `saveSocialLinks` helpers using `getSetting`/`updateSetting`.
- [x] **Step 2 — API Routes (`src/app/api/social-links/route.js`, `src/app/api/social-links/[id]/route.js`)**: Implement `GET`, `POST`, `PUT`, `DELETE` handlers with `force-dynamic`, Next.js 16 `await params`, and strict input validation (fail-closed 400 on invalid URL/payload).
- [x] **Step 3 — Admin CMS Tab (`src/app/admin/page.js`)**: Add `"Social Media"` tab in `/admin` with create/edit form, platform selector, URL input, active/inactive toggle, up/down reorder buttons, and delete action (`{ cache: "no-store" }`).
- [x] **Step 4 — Public Frontend Integration (`src/app/components/contactSection/page.js`, `src/app/components/footer/page.js`)**: Replace hardcoded `socialLinks` arrays with dynamic fetch from `/api/social-links` (filtering `isActive === true`, sorted by `order`), with loading/error handling.
- [x] **Step 5 — Build Verification & State Sync (`SYSTEM_STATE.md`)**: Run `npm run build` to verify zero compile/Next.js 16 errors, test API routes locally, and update `SYSTEM_STATE.md`.
