# 🧭 System State & Living Context (Fahrur Rozi Portfolio)

> **Terakhir Diperbarui**: 2026-09-24 08:42 WIB  
> **Status Build**: ✅ Passing (Next.js 16.3.2 Turbopack, React 19)  
> **Live Production**: [https://fr-portofolio.netlify.app/](https://fr-portofolio.netlify.app/)  
> **Repository**: [rfahur11/my-portofolio](https://github.com/rfahur11/my-portofolio) (branch `main`)  
> **Target Deployment**: Netlify / Vercel Serverless  

---

## 1. 🏗️ Ringkasan Arsitektur & Tech Stack

- **Framework & Runtime**: Next.js 16.3.2 (App Router, Turbopack), React 19.2.8, Node.js 20.
- **Database & Storage**:
  - **Primary**: Supabase PostgreSQL (AWS `ap-southeast-1` pooler port 6543, SSL mode require).
  - **Local/Fallback**: `src/lib/mockDb.json`.
  - **Client**: `@supabase/supabase-js` v2.112.3 & `@supabase/ssr` v0.12.4.
- **Design System & Styling**:
  - Tailwind CSS v3.4 (Custom color palettes, glassmorphic card system).
  - Framer Motion v13.1 (Smooth page transitions, scroll animations, interactive cards).
  - Lucide React Icons v1.33 & Custom SVG icons (`XIcon`, `MediumIcon`, `WhatsappIcon`).
  - Next Themes v0.4 (Dark / Light mode switcher terintegrasi).
  - Dynamic Typing Animation (`react-type-animation` v3.2).
- **Deployment Platform**: Netlify (Automated CI/CD deployment pada push ke branch `main`).

---

## 2. 🗄️ Database & Schema Snapshot (Supabase PostgreSQL)

### Tabel PostgreSQL Supabase:
1. **`projects`**:
   - Skema: `id` (Serial PK), `title` (text), `description` (text, EN), `description_id` (text, ID), `imageUrl` (text), `link` (text), `techStack` (text[]), `category` (text).
   - *Total Proyek*: 11 record aktif (termasuk *LarisAI*, *Enterprise ERP*, *Task Management*, *Caraka ML*, *FlyTicket*, *E-Commerce Analytics*, *Stock Management*, *WebOz Website UMKM*, *WebOz CRM & Lead Automation*, *VisionOps Guard*, dan *Marketplace Intelligence System (Hybrid RAG)*).
2. **`experiences`**:
   - Skema: `id` (PK), `title`, `organization`, `location`, `icon`, `period`, `description`, `highlights` (text[]).
   - *Total Riwayat*: 5 record aktif (PT Bharata, Bangkit Academy, SMK N 2 Purwakarta, Binar Academy, Puskesmas Bantarsari).
3. **`skills`**:
   - Skema: `id` (PK), `name` (text), `level` (int), `category` (text: Frontend / Backend / Machine Learning / Tools).
   - *Keahlian Terbaru*: `n8n (Workflow Automation)` (88%) dan `Puppeteer (Web Automation)` (82%) pada kategori *Tools & Design*.
4. **`contacts`**:
   - Skema: `id` (PK), `name`, `email`, `subject`, `message`, `read` (boolean), `createdAt` (timestamp).
5. **`settings`**:
   - Skema: `id` (PK), `key` (text, unique), `value` (text).
   - *Active Keys*: `avatarUrl`, `social_links` (JSON array konfigurasi sosial media).

---

## 3. 🌐 API Endpoints & Routes Matrix

Seluruh GET handler menggunakan deklarasi `export const dynamic = "force-dynamic";` untuk mencegah stale caching.

| Method | Route | Fungsi & Keterangan | Dynamic Status | Next.js 16 Async Params |
| :--- | :--- | :--- | :--- | :--- |
| `GET/POST` | `/api/projects` | Mengambil & menambah project | `force-dynamic` | N/A |
| `GET/PUT/DEL` | `/api/projects/[id]` | Detail, update, & hapus project | `force-dynamic` | `await params` ✅ |
| `GET/POST` | `/api/experiences` | Mengambil & menambah experience | `force-dynamic` | N/A |
| `GET/PUT/DEL` | `/api/experiences/[id]` | Detail, update, & hapus experience | `force-dynamic` | `await params` ✅ |
| `GET/POST` | `/api/skills` | Mengambil & menambah skill | `force-dynamic` | N/A |
| `GET/PUT/DEL` | `/api/skills/[id]` | Detail, update, & hapus skill | `force-dynamic` | `await params` ✅ |
| `GET/POST` | `/api/contact` | Mengambil pesan admin & submit formulir | `force-dynamic` | N/A |
| `GET/PUT/DEL` | `/api/contact/[id]` | Mark as read (`read: true`) & hapus pesan | `force-dynamic` | `await params` ✅ |
| `GET/POST` | `/api/settings` | Mengambil & mengupdate setting (avatarUrl, dll.) | `force-dynamic` | N/A |
| `GET/POST/PUT` | `/api/social-links` | Mengambil, menambah, & reorder link sosial media | `force-dynamic` | N/A |
| `PUT/DEL` | `/api/social-links/[id]` | Update, toggle aktif, & hapus link sosial media | `force-dynamic` | `await params` ✅ |
| `POST` | `/api/upload` | Upload & kompresi gambar (Sharp, max 1MB) | `force-dynamic` | N/A |
| `POST` | `/api/auth/login` | Login admin session cookie (`rfahrur6045@gmail.com`) | `force-dynamic` | N/A |
| `GET` | `/api/auth/status` | Verifikasi status login admin | `force-dynamic` | N/A |
| `POST` | `/api/auth/logout` | Menghapus token session admin | `force-dynamic` | N/A |

---

## 4. ✅ Fitur & Perbaikan yang Sudah Selesai (Completed)

- [x] **Bilingual Experience Section Consistency**:
  - Melengkapi translasi bahasa Indonesia (`title_id`, `description_id`, `highlights_id`) untuk seluruh 5 riwayat pekerjaan di Supabase database dan local `mockDb.json`.
  - Memperbaiki data `description_id` PT Bharata yang sebelumnya terisi typo huruf `"s"`.
  - Menambahkan translasi periode adaptif (`formatPeriod`: "Present" -> "Sekarang", "Oct" -> "Okt", dll.).
  - Memasang `fallbackTranslations` dictionary dan helper `getExperienceField` pada `ExperienceSection` untuk mencegah teks bahasa Inggris dan Indonesia bercampur saat bahasa Indonesia aktif.
- [x] **Showcase Proyek VisionOps Guard & Marketplace Intelligence (Hybrid RAG)**:
  - Integrasi 2 proyek unggulan AI/ML ke database Supabase production (ID 10 & 11) dan local fallback `mockDb.json`.
  - Preview image beresolusi tinggi `/visionops-preview.png` & `/rag-marketplace-preview.png` di folder `public/`.
  - Penambahan filter kategori `AI/ML` pada UI Carousel proyek (`src/app/components/carousel/page.js`).
- [x] **Pembersihan CMS Admin**: Menghapus mock tab *Automation & Cron* dan endpoint `/api/automation/*` demi menjaga bounded context portofolio yang bersih dan memperbaiki bug runtime `autoRes` (Failed to load CMS data).
- [x] **Hero Section Dynamic SSR**: `src/app/page.js` mengambil `avatarUrl` di sisi server untuk menghindari delay / flickering gambar default.
- [x] **Dukungan Bilingual (EN / ID)**: Language Context global (`LanguageContext.js`) mendukung translasi instan di Hero, About, Projects, Experience, Footer, dan tombol Download CV (`cv-en.pdf` & `cv-id.pdf`).
- [x] **Kontak & Media Sosial Lengkap**: Integrasi link resmi GitHub, LinkedIn (`/in/fahrur-rozi-k-336b04164/`), WhatsApp (`0895380146029`), X (`@FahrurR41870299`), dan Medium (`@rfahrur6045`).
- [x] **Branding & Monogram Icon**: Favicon logo FR kustom beresolusi tinggi menggantikan logo default Vercel.
- [x] **Upload & Image Compression**: Kompresi otomatis berbasis Sharp untuk form avatar, project, dan experience.
- [x] **Admin CMS Real-time Message Counter**: Anti-caching `{ cache: "no-store" }` dan perbaikan route ID string/UUID di `src/lib/db.js` sehingga counter pesan unread berkurang otomatis saat pesan dibuka.
- [x] **Proyek WebOz & CRM Automation**:
  - WebOz Landing Page (`/weboz-preview.png`).
  - n8n CRM & Lead Automation (`/n8n-crm-preview.png` dan `/crm-architecture.png`).
- [x] **Highlight n8n & Puppeteer**:
  - Terdaftar di Skills section (Tools & Design).
  - Ditambahkan ke TypeAnimation di Hero Section ("Workflow Automation (n8n)").
  - Disebutkan dalam deskripsi About Me.
- [x] **Hero Section Mobile Responsiveness & Profile Photo UI/UX Polish**:
  - **Fluid Avatar Sizing**: Skala avatar responsif bertahap (`w-40 h-40` <380px, `min-[380px]:w-48`, `sm:w-60`, `md:w-72`, `lg:w-80`) mencegah avatar mendominasi layar kecil secara berlebih.
  - **Focal Point Cropping**: Menambahkan `object-[center_20%]` sehingga wajah terpusat dengan proporsi headroom alami (mencegah dahi/rambut terpotong di tepi atas lingkaran).
  - **Safe Floating Badges**: Penyesuaian koordinat (-top-1.5, -bottom-1.5) dengan backdrop-blur, live pulsing dot pada badge "Open to Work", dan skala tipografi adaptif.
  - **Rhythm & Vertical Space Optimization**: Mengurangi padding vertikal berlebih pada mobile (`pt-20 pb-12`, container `gap-8 pt-2 pb-6`) sehingga judul, bio, dan tombol CTA terlihat proporsional di atas layar lipat (above the fold).
  - **GPU Accelerated Glow Aura**: Penambahan `will-change-transform` pada animated gradient ring untuk performa 60-120fps di perangkat mobile.
- [x] **Manajemen Sosial Media (CMS & Public Dynamic)**:
  - Tab **Social Media** di `/admin` (`src/app/admin/page.js`) dengan CRUD lengkap, pilihan 9 platform (`github`, `linkedin`, `whatsapp`, `x`, `medium`, `instagram`, `youtube`, `tiktok`, `website`), toggle visibilitas (`isActive`), dan tombol reorder atas/bawah.
  - Endpoint `/api/social-links` dan `/api/social-links/[id]` (`force-dynamic` + `await params`) tersimpan di `settings` (`key = "social_links"`) sehingga langsung kompatibel dengan Supabase production tanpa migrasi SQL tambahan.
  - `ContactSection` dan `Footer` mengambil data sosial media aktif secara dinamis dari `/api/social-links`.
- [x] **Programmatic ATS-Optimized Bilingual CV Engine**: Pipeline pembuatan CV dwibahasa (EN/ID) otomatis berbasis Python ReportLab + PyPDF dengan paginasi tepat 2 halaman, palet warna Slate Executive, semantic anchor hyperlinks, serta eliminasi duplikasi header section pada Halaman 2.

---

## 5. ⚙️ Environment Variables (`.env.local`)

```env
# Supabase Configuration
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-supabase-anon-key
```

*(Template tersedia di `.env.local.example`)*

---

## 6. ⚠️ Technical Gotchas & Critical Rules (Wajib Dibaca Agent)

1. **Next.js 16 Promise Params**: Objek `params` pada dynamic route handler bersifat async. Selalu panggil `const { id } = await params;` sebelum mengakses properti.
2. **PostgreSQL Auto-Increment Sequence**: Setelah operasi seeding manual atau custom import, sinkronkan sequence ID tabel dengan query:
   ```sql
   SELECT setval(pg_get_serial_sequence('projects', 'id'), coalesce(max(id), 0) + 1, false) FROM projects;
   ```
3. **Database TLS Bypass di Node.js Lokal (Windows)**:
   Gunakan `$env:NODE_TLS_REJECT_UNAUTHORIZED=0;` sebelum menjalankan script Node.js lokal yang terhubung ke Supabase pooler.
4. **Anti-Caching pada API Next.js**:
   Selalu tambahkan `export const dynamic = "force-dynamic";` di seluruh handler route API dan sertakan `{ cache: "no-store" }` pada fetch client-side admin.

---

## 7. 📄 Executive CV & ATS Resume Pipeline

- **Universal Skill**: `executive-cv-builder` (`~/.gemini/config/skills/executive-cv-builder/SKILL.md`)
- **Generator Script**: [`scripts/build_cv.py`](file:///d:/porto/my-portofolio/scripts/build_cv.py)
- **Source Texts**:
  - English: [`cv_text.txt`](file:///d:/porto/my-portofolio/cv_text.txt)
  - Indonesian: [`cv_text_id.txt`](file:///d:/porto/my-portofolio/cv_text_id.txt)
- **Output Targets**:
  - English: [`public/cv-en.pdf`](file:///d:/porto/my-portofolio/public/cv-en.pdf)
  - Indonesian: [`public/cv-id.pdf`](file:///d:/porto/my-portofolio/public/cv-id.pdf)
- **Page Budget**: Strictly 2 pages per language (Letter size: 612x792 pt, margins 42pt left/right, 34pt top/bottom)
- **Primary Tech Stack**: Python 3.11+, ReportLab 5.0.1, PyPDF 6.19.0
- **Runbook**:
  ```bash
  # Compile both EN & ID PDFs and verify 2-page constraint
  python scripts/build_cv.py
  ```
