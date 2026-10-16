import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, PageBreak, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
import pypdf

def build_pdf(lang='en', output_path='cv.pdf'):
    # Standard 42pt margins (528pt printable width)
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=42,
        rightMargin=42,
        topMargin=34,
        bottomMargin=34
    )

    # Executive Palette (High Contrast & Clean Slate Accents)
    COLOR_PRIMARY = colors.HexColor('#0f172a')     # Slate 900 (Headings)
    COLOR_NAME = colors.HexColor('#1e293b')        # Slate 800 (Name)
    COLOR_SUBTITLE = colors.HexColor('#334155')    # Slate 700 (Clean Charcoal Subtitle)
    COLOR_INDIGO = colors.HexColor('#4f46e5')      # Indigo 600
    COLOR_LINK = colors.HexColor('#0284c7')        # Azure Blue (Clickable hyperlinks)
    COLOR_BODY = colors.HexColor('#334155')        # Slate 700 (Body text, crisp & legible)
    COLOR_MUTED = colors.HexColor('#64748b')       # Slate 500 (Subtitles, Tech stack)
    COLOR_LINE = colors.HexColor('#cbd5e1')        # Slate 300 (Subtle dividers)

    name_style = ParagraphStyle(
        'CV_Name',
        fontName='Helvetica-Bold',
        fontSize=19,
        leading=23,
        alignment=TA_CENTER,
        textColor=COLOR_NAME
    )

    title_style = ParagraphStyle(
        'CV_Title',
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        alignment=TA_CENTER,
        textColor=COLOR_SUBTITLE
    )

    contact_style = ParagraphStyle(
        'CV_Contact',
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        alignment=TA_CENTER,
        textColor=COLOR_MUTED
    )

    section_heading_style = ParagraphStyle(
        'CV_SectionHeading',
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=COLOR_PRIMARY,
        spaceBefore=6,
        spaceAfter=2
    )

    body_style = ParagraphStyle(
        'CV_Body',
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=COLOR_BODY,
        alignment=TA_JUSTIFY
    )

    job_title_style = ParagraphStyle(
        'CV_JobTitle',
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=COLOR_NAME
    )

    job_sub_style = ParagraphStyle(
        'CV_JobSub',
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=11.5,
        textColor=COLOR_MUTED
    )

    bullet_style = ParagraphStyle(
        'CV_Bullet',
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.8,
        textColor=COLOR_BODY,
        leftIndent=12,
        firstLineIndent=-12,
        spaceAfter=1.5,
        alignment=TA_LEFT
    )

    proj_title_left = ParagraphStyle(
        'ProjTitleLeft',
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12.5,
        textColor=COLOR_NAME
    )

    proj_links_right = ParagraphStyle(
        'ProjLinksRight',
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        alignment=TA_RIGHT,
        textColor=COLOR_LINK
    )

    proj_tech_style = ParagraphStyle(
        'ProjTech',
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=10.5,
        textColor=COLOR_MUTED,
        spaceAfter=2
    )

    story = []

    def section_header(title):
        p = Paragraph(f'<b>{title.upper()}</b>', section_heading_style)
        hr = HRFlowable(width="100%", thickness=0.8, color=COLOR_LINE, spaceBefore=1, spaceAfter=3)
        return [p, hr]

    def project_header_row(title_html, links_html):
        t_data = [[
            Paragraph(title_html, proj_title_left),
            Paragraph(links_html, proj_links_right)
        ]]
        t = Table(t_data, colWidths=[388, 140])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ]))
        return t

    if lang == 'en':
        # Header Block
        story.append(Paragraph('FAHRUR ROZI K', name_style))
        story.append(Spacer(1, 2))
        story.append(Paragraph('Fullstack & Applied AI Engineer', title_style))
        story.append(Spacer(1, 3))
        story.append(Paragraph(
            'Central Java, Indonesia (GMT+7) &nbsp;|&nbsp; +62 895-3801-46029 &nbsp;|&nbsp; '
            '<font color="#0284c7"><a href="mailto:rfahrur6045@gmail.com"><u>rfahrur6045@gmail.com</u></a></font>',
            contact_style
        ))
        story.append(Paragraph(
            '<font color="#0284c7">'
            '<a href="https://www.linkedin.com/in/fahrur-rozi-k-336b04164"><u>LinkedIn</u></a> &nbsp;|&nbsp; '
            '<a href="https://github.com/rfahur11"><u>GitHub</u></a> &nbsp;|&nbsp; '
            '<a href="https://fr-portofolio.netlify.app/"><u>Portfolio</u></a>'
            '</font> &nbsp;|&nbsp; Open to Remote / Relocation',
            contact_style
        ))
        story.append(Spacer(1, 3))

        # Bottom Profile Divider Line (Clean Charcoal / Black)
        story.append(HRFlowable(width="100%", thickness=1.0, color=COLOR_NAME, spaceBefore=2, spaceAfter=6))

        # Professional Summary
        story.extend(section_header('Professional Summary'))
        story.append(Paragraph(
            'Fullstack & Applied AI Engineer with 2.5+ years of production experience building high-throughput services (Go/Fiber, Next.js) '
            'and deployed ML systems (Hybrid RAG, Computer Vision/YOLO, MLOps). Strong background in analytical database querying (DuckDB, PostgreSQL), '
            'asynchronous event-driven pipelines, and resolving real-world API rate limits and multi-channel data synchronization challenges.',
            body_style
        ))
        story.append(Spacer(1, 3))

        # Work Experience
        story.extend(section_header('Work Experience'))

        story.append(Paragraph('<b>Fullstack Developer</b> — PT Bharata International Pharmaceutical', job_title_style))
        story.append(Paragraph('Jan 2024 – Present &nbsp;|&nbsp; Central Java, Indonesia', job_sub_style))
        story.append(Spacer(1, 1))
        story.append(Paragraph('&bull; <b>API Rate-Limit Optimization:</b> Resolved critical third-party marketplace API rate-limiting by refactoring synchronous polling into an asynchronous worker queue, restoring 100% order synchronization uptime under active vendor code freezes.', bullet_style))
        story.append(Paragraph('&bull; <b>Idempotent Ingestion Pipeline:</b> Designed an asynchronous multi-channel ingestion pipeline with exponential retry backoff and dead-letter queues, processing marketplace orders reliably without duplicate ledger entries.', bullet_style))
        story.append(Paragraph('&bull; <b>API Governance & Contract Standards:</b> Standardized internal API specifications, OpenAPI documentation, and automated regression test gates adopted across external vendor integrations.', bullet_style))
        story.append(Paragraph('&bull; <b>Financial & ERP Systems:</b> Developed enterprise financial modules in Java and React, automating daily cash flow reconciliation and multi-warehouse inventory tracking.', bullet_style))
        story.append(Paragraph('&bull; <b>Applied ML Deployment:</b> Implemented and deployed a Computer Vision inference service for automated quality inspection and skin analysis in R&D workflows.', bullet_style))
        story.append(Spacer(1, 3))

        story.append(Paragraph('<b>IT Systems Specialist</b> — Bantarsari Public Health Center', job_title_style))
        story.append(Paragraph('Jul 2022 – Oct 2022 &nbsp;|&nbsp; Central Java, Indonesia', job_sub_style))
        story.append(Spacer(1, 1))
        story.append(Paragraph('&bull; <b>Workflow Automation:</b> Developed an automated patient data and reporting tool using Excel VBA, cutting daily administrative processing time by 30%.', bullet_style))
        story.append(Paragraph('&bull; <b>Public Portal Modernization:</b> Modernized the community healthcare information portal, improving accessibility for 5,000+ local residents.', bullet_style))
        story.append(Spacer(1, 3))

        # Featured Projects (Page 1 Flagships)
        story.extend(section_header('Featured Projects'))

        # Project 1: Marketplace Intelligence System
        p1_title = '<b>Marketplace Intelligence System</b> — <font color="#64748b"><i>Hybrid RAG & Analytics (2026)</i></font>'
        p1_links = '<font color="#0284c7"><a href="https://huggingface.co/spaces/rfahrur6045/rag-marketplace-intelligence"><u>Live Demo</u></a> &nbsp;|&nbsp; <a href="https://github.com/rfahur11/rag-marketplace"><u>GitHub</u></a></font>'
        story.append(project_header_row(p1_title, p1_links))
        story.append(Paragraph('<b>Stack:</b> Python, DuckDB, ChromaDB, Gradio 6.x, Google Gemini API, Pytest, Docker', proj_tech_style))
        story.append(Paragraph('&bull; Designed a dual-path RAG architecture that eliminates LLM numerical hallucinations by routing quantitative business queries to DuckDB OLAP SQL and qualitative queries to ChromaDB vector search.', bullet_style))
        story.append(Paragraph('&bull; Built an autonomous self-correction loop for text-to-SQL generation with a semantic metric layer and automated query validation.', bullet_style))
        story.append(Paragraph('&bull; Evaluated against deterministic multi-channel e-commerce sales benchmarks with 100% test pass rate; deployed live on Hugging Face Spaces.', bullet_style))
        story.append(Spacer(1, 4))

        # Project 2: VisionOps Guard
        p2_title = '<b>VisionOps Guard</b> — <font color="#64748b"><i>Industrial Safety & CVOps Platform (2026)</i></font>'
        p2_links = '<font color="#0284c7"><a href="https://rfahrur6045-mlops-final-copy.hf.space"><u>Live Demo</u></a> &nbsp;|&nbsp; <a href="https://github.com/rfahur11/visionops-guard"><u>GitHub</u></a></font>'
        story.append(project_header_row(p2_title, p2_links))
        story.append(Paragraph('<b>Stack:</b> Python, Ultralytics YOLO26, ONNX Runtime FP16, FastAPI, Streamlit, MLflow, Prometheus, Grafana, Docker, DVC', proj_tech_style))
        story.append(Paragraph('&bull; Developed an end-to-end industrial PPE safety monitoring system detecting protective equipment (hardhats, vests, gloves) with sub-15ms inference latency.', bullet_style))
        story.append(Paragraph('&bull; Quantized YOLO26 to ONNX FP16, reducing model size to 4.96 MB for lightweight CPU and containerized edge execution.', bullet_style))
        story.append(Paragraph('&bull; Deployed a 5-container observability stack with Prometheus, Grafana, and MLflow for live latency monitoring, data drift tracking, and model lineage.', bullet_style))

        # Clean Page Break -> Page 2 (Continuing Projects seamlessly)
        story.append(PageBreak())
        story.append(Spacer(1, 2))

        # Project 3: LarisAI & Weboz Ecosystem
        p3_title = '<b>LarisAI & Weboz Ecosystem</b> — <font color="#64748b"><i>Smart POS & Commercial Studio (2026)</i></font>'
        p3_links = '<font color="#0284c7"><a href="https://weboz.my.id/larisai"><u>Showcase</u></a> &nbsp;|&nbsp; <a href="https://weboz.my.id"><u>Weboz</u></a> &nbsp;|&nbsp; <a href="https://github.com/rfahur11/weboz"><u>GitHub</u></a></font>'
        story.append(project_header_row(p3_title, p3_links))
        story.append(Paragraph('<b>Stack:</b> Electron, Next.js 16 (App Router), React, TypeScript, Go (Fiber), Python, SQLite, PostgreSQL, n8n, Docker', proj_tech_style))
        story.append(Paragraph('&bull; Built a cross-platform Smart POS application (Web & Electron) for retail cashiers featuring offline-first SQLite resilience and local data sync.', bullet_style))
        story.append(Paragraph('&bull; Integrated predictive AI/ML inventory restocking models to forecast reorder thresholds and prevent stockouts.', bullet_style))
        story.append(Paragraph('&bull; Connected with Weboz commercial web studio, orchestrating n8n automated workflows, Puppeteer lead scraping, and real-time Telegram bot alerts.', bullet_style))
        story.append(Spacer(1, 4))

        # Project 4: Enterprise ERP
        p4_title = '<b>Enterprise ERP & Data Integration</b> — <font color="#64748b"><i>Financial & Multi-Marketplace Gateway (2024–2026)</i></font>'
        p4_links = '<font color="#0284c7"><a href="https://github.com/rfahur11"><u>GitHub Profile</u></a></font>'
        story.append(project_header_row(p4_title, p4_links))
        story.append(Paragraph('<b>Stack:</b> Go (Fiber), Next.js, React, Java, MongoDB, PostgreSQL, Webhooks, REST API', proj_tech_style))
        story.append(Paragraph('&bull; Engineered high-throughput webhook ingestion gateways handling concurrent marketplace order events with deduplication and transactional integrity.', bullet_style))
        story.append(Paragraph('&bull; Developed multi-currency ledger and inventory synchronization services linking warehouse databases with central marketplace channels.', bullet_style))
        story.append(Spacer(1, 6))

        # Education & Credentials
        story.extend(section_header('Education & Credentials'))
        story.append(Paragraph('&bull; <b>Universitas Pendidikan Indonesia (UPI)</b> — B.Ed. in Educational Systems & Information Technology (2020 – 2024 | GPA: 3.58 / 4.00)', bullet_style))
        story.append(Paragraph('&bull; <b>Bangkit Academy (Google, Tokopedia, GoTo, Traveloka)</b> — Machine Learning Graduate (MSIB Kemendikbud 2024 | Final Score: 85/100)', bullet_style))
        story.append(Paragraph('&bull; <b>Binar Academy & Dicoding Academy</b> — Fullstack Web Development & MLOps Graduate (Kampus Merdeka Batch 4 2023 | Score: 87/100 - Top Graduate)', bullet_style))
        story.append(Spacer(1, 6))

        # Technical Skills & Certifications
        story.extend(section_header('Technical Skills & Certifications'))
        story.append(Paragraph('&bull; <b>Languages:</b> Go (Golang), TypeScript, JavaScript, Python, Java, SQL, HTML/CSS', bullet_style))
        story.append(Paragraph('&bull; <b>Frameworks & Runtimes:</b> Next.js, React, Go Fiber, Electron, FastAPI, Gradio 6.x, Node.js, Express, Docker, REST APIs, Webhooks', bullet_style))
        story.append(Paragraph('&bull; <b>Databases & AI/ML:</b> DuckDB, PostgreSQL, MySQL, MongoDB, SQLite, ChromaDB, Hybrid RAG, Text-to-SQL, YOLO26, ONNX Runtime FP16, Computer Vision, MLOps, MLflow, Prometheus, Grafana, DVC', bullet_style))
        story.append(Paragraph('&bull; <b>Certifications:</b> Dev Certified for Machine Learning with TensorFlow (DCML) | MikroTik MTCNA | Google IT Automation with Python | PTESOL Certified', bullet_style))

    else:
        # INDONESIAN VERSION
        # Header Block
        story.append(Paragraph('FAHRUR ROZI K', name_style))
        story.append(Spacer(1, 2))
        story.append(Paragraph('Fullstack & Applied AI Engineer', title_style))
        story.append(Spacer(1, 3))
        story.append(Paragraph(
            'Jawa Tengah, Indonesia (GMT+7) &nbsp;|&nbsp; +62 895-3801-46029 &nbsp;|&nbsp; '
            '<font color="#0284c7"><a href="mailto:rfahrur6045@gmail.com"><u>rfahrur6045@gmail.com</u></a></font>',
            contact_style
        ))
        story.append(Paragraph(
            '<font color="#0284c7">'
            '<a href="https://www.linkedin.com/in/fahrur-rozi-k-336b04164"><u>LinkedIn</u></a> &nbsp;|&nbsp; '
            '<a href="https://github.com/rfahur11"><u>GitHub</u></a> &nbsp;|&nbsp; '
            '<a href="https://fr-portofolio.netlify.app/"><u>Portofolio</u></a>'
            '</font> &nbsp;|&nbsp; Terbuka untuk Remote / Relokasi',
            contact_style
        ))
        story.append(Spacer(1, 3))

        # Bottom Profile Divider Line (Clean Charcoal / Black)
        story.append(HRFlowable(width="100%", thickness=1.0, color=COLOR_NAME, spaceBefore=2, spaceAfter=6))

        # Ringkasan Profesional
        story.extend(section_header('Ringkasan Profesional'))
        story.append(Paragraph(
            'Fullstack & Applied AI Engineer dengan pengalaman produksi lebih dari 2.5 tahun dalam membangun backend berkinerja tinggi (Go/Fiber, Next.js) '
            'serta solusi applied AI (Hybrid RAG, Computer Vision/YOLO, MLOps). Berpengalaman kuat dalam query database analitik (DuckDB, PostgreSQL), '
            'pipeline event-driven asinkronus, serta pemecahan masalah rate-limiting API dan sinkronisasi data multi-channel e-commerce.',
            body_style
        ))
        story.append(Spacer(1, 3))

        # Pengalaman Kerja
        story.extend(section_header('Pengalaman Kerja'))

        story.append(Paragraph('<b>Fullstack Developer</b> — PT Bharata International Pharmaceutical', job_title_style))
        story.append(Paragraph('Jan 2024 – Sekarang &nbsp;|&nbsp; Jawa Tengah, Indonesia', job_sub_style))
        story.append(Spacer(1, 1))
        story.append(Paragraph('&bull; <b>Optimasi Rate-Limit API:</b> Menyelesaikan kegagalan kritis rate-limiting pada third-party marketplace API melalui refactor polling sinkronus menjadi asynchronous worker queue, memulihkan stabilitas sinkronisasi order 100% saat vendor code freeze.', bullet_style))
        story.append(Paragraph('&bull; <b>Pipeline Ingestion Idempotent:</b> Merancang pipeline order-ingestion asinkronus multi-channel dengan mekanisme exponential backoff dan dead-letter queue, memproses order marketplace tanpa risiko duplikasi pencatatan.', bullet_style))
        story.append(Paragraph('&bull; <b>Tata Kelola & Standar API:</b> Menetapkan standar spesifikasi API internal, dokumentasi OpenAPI, dan automated regression test gate yang diadopsi lintas integrasi tim vendor eksternal.', bullet_style))
        story.append(Paragraph('&bull; <b>Sistem Finansial & ERP:</b> Mengembangkan modul finansial enterprise menggunakan Java dan React, mengotomatisasi rekonsiliasi arus kas harian dan pelacakan stok multi-gudang.', bullet_style))
        story.append(Paragraph('&bull; <b>Deployment Applied ML:</b> Menerapkan dan mendeploy layanan inferensi Computer Vision untuk inspeksi kualitas otomatis dan analisis kulit pada alur kerja R&D.', bullet_style))
        story.append(Spacer(1, 3))

        story.append(Paragraph('<b>IT Systems Specialist</b> — Puskesmas Bantarsari', job_title_style))
        story.append(Paragraph('Jul 2022 – Okt 2022 &nbsp;|&nbsp; Jawa Tengah, Indonesia', job_sub_style))
        story.append(Spacer(1, 1))
        story.append(Paragraph('&bull; <b>Otomasi Alur Kerja:</b> Mengembangkan sistem pelaporan dan data pasien terotomatisasi menggunakan Excel VBA, memangkas waktu pemrosesan administrasi harian sebesar 30%.', bullet_style))
        story.append(Paragraph('&bull; <b>Modernisasi Portal Publik:</b> Memodernisasi portal informasi layanan kesehatan masyarakat, meningkatkan aksesibilitas bagi lebih dari 5.000 warga setempat.', bullet_style))
        story.append(Spacer(1, 3))

        # Proyek Unggulan (Page 1 Flagships)
        story.extend(section_header('Proyek Unggulan'))

        # Project 1: Marketplace Intelligence System
        p1_title_id = '<b>Marketplace Intelligence System</b> — <font color="#64748b"><i>Hybrid RAG & Analytics (2026)</i></font>'
        p1_links_id = '<font color="#0284c7"><a href="https://huggingface.co/spaces/rfahrur6045/rag-marketplace-intelligence"><u>Live Demo</u></a> &nbsp;|&nbsp; <a href="https://github.com/rfahur11/rag-marketplace"><u>GitHub</u></a></font>'
        story.append(project_header_row(p1_title_id, p1_links_id))
        story.append(Paragraph('<b>Stack:</b> Python, DuckDB, ChromaDB, Gradio 6.x, Google Gemini API, Pytest, Docker', proj_tech_style))
        story.append(Paragraph('&bull; Merancang arsitektur dual-path RAG yang mengeliminasi halusinasi numerik LLM dengan mengarahkan query bisnis kuantitatif ke DuckDB OLAP SQL dan query kualitatif ke vector search ChromaDB.', bullet_style))
        story.append(Paragraph('&bull; Mengembangkan autonomous self-correction loop untuk text-to-SQL dengan semantic metric layer dan validasi query otomatis.', bullet_style))
        story.append(Paragraph('&bull; Diuji menggunakan benchmark penjualan e-commerce multi-channel deterministik dengan kelulusan test suite 100%; aktif di Hugging Face Spaces.', bullet_style))
        story.append(Spacer(1, 4))

        # Project 2: VisionOps Guard
        p2_title_id = '<b>VisionOps Guard</b> — <font color="#64748b"><i>Industrial Safety & CVOps Platform (2026)</i></font>'
        p2_links_id = '<font color="#0284c7"><a href="https://rfahrur6045-mlops-final-copy.hf.space"><u>Live Demo</u></a> &nbsp;|&nbsp; <a href="https://github.com/rfahur11/visionops-guard"><u>GitHub</u></a></font>'
        story.append(project_header_row(p2_title_id, p2_links_id))
        story.append(Paragraph('<b>Stack:</b> Python, Ultralytics YOLO26, ONNX Runtime FP16, FastAPI, Streamlit, MLflow, Prometheus, Grafana, Docker, DVC', proj_tech_style))
        story.append(Paragraph('&bull; Mengembangkan sistem pemantauan keselamatan kerja (APD/K3) industri yang mendeteksi helm, rompi, dan sarung tangan dengan latensi inferensi sub-15ms.', bullet_style))
        story.append(Paragraph('&bull; Menguantisasi model YOLO26 ke format ONNX FP16, memperkecil ukuran model menjadi 4.96 MB untuk eksekusi CPU dan kontainer edge berdaya rendah.', bullet_style))
        story.append(Paragraph('&bull; Menerapkan stack observability 5 kontainer dengan Prometheus, Grafana, dan MLflow untuk pemantauan latensi real-time, data drift, dan pelacakan lineage model.', bullet_style))

        # Clean Page Break -> Page 2 (Continuing Projects seamlessly)
        story.append(PageBreak())
        story.append(Spacer(1, 2))

        # Project 3: LarisAI & Weboz Ecosystem
        p3_title_id = '<b>LarisAI & Weboz Ecosystem</b> — <font color="#64748b"><i>Smart POS & Studio Komersial (2026)</i></font>'
        p3_links_id = '<font color="#0284c7"><a href="https://weboz.my.id/larisai"><u>Showcase</u></a> &nbsp;|&nbsp; <a href="https://weboz.my.id"><u>Weboz</u></a> &nbsp;|&nbsp; <a href="https://github.com/rfahur11/weboz"><u>GitHub</u></a></font>'
        story.append(project_header_row(p3_title_id, p3_links_id))
        story.append(Paragraph('<b>Stack:</b> Electron, Next.js 16 (App Router), React, TypeScript, Go (Fiber), Python, SQLite, PostgreSQL, n8n, Docker', proj_tech_style))
        story.append(Paragraph('&bull; Membangun aplikasi Smart POS cross-platform (Web & Electron) untuk kasir ritel dengan resiliensi offline-first SQLite dan sinkronisasi data lokal.', bullet_style))
        story.append(Paragraph('&bull; Mengintegrasikan model prediktif AI/ML untuk memproyeksikan batas restock barang dan mencegah kehabisan stok inventaris.', bullet_style))
        story.append(Paragraph('&bull; Terhubung dengan studio web Weboz, mengorkestrasikan alur kerja otomatis n8n, scraping prospek Puppeteer, serta notifikasi prospek bot Telegram real-time.', bullet_style))
        story.append(Spacer(1, 4))

        # Project 4: Enterprise ERP
        p4_title_id = '<b>Enterprise ERP & Integrasi Data</b> — <font color="#64748b"><i>Gateway Finansial & Multi-Marketplace (2024–2026)</i></font>'
        p4_links_id = '<font color="#0284c7"><a href="https://github.com/rfahur11"><u>Profil GitHub</u></a></font>'
        story.append(project_header_row(p4_title_id, p4_links_id))
        story.append(Paragraph('<b>Stack:</b> Go (Fiber), Next.js, React, Java, MongoDB, PostgreSQL, Webhooks, REST API', proj_tech_style))
        story.append(Paragraph('&bull; Membangun gateway penerima webhook berkinerja tinggi yang menangani event pesanan marketplace konkuren dengan deduplikasi dan integritas transaksi.', bullet_style))
        story.append(Paragraph('&bull; Mengembangkan layanan pembukuan multi-mata uang dan sinkronisasi inventaris yang menghubungkan database gudang dengan channel marketplace pusat.', bullet_style))
        story.append(Spacer(1, 6))

        # Pendidikan & Kredensial
        story.extend(section_header('Pendidikan & Kredensial'))
        story.append(Paragraph('&bull; <b>Universitas Pendidikan Indonesia (UPI)</b> — S.Pd. Sistem & Teknologi Informasi (2020 – 2024 | IPK: 3.58 / 4.00)', bullet_style))
        story.append(Paragraph('&bull; <b>Bangkit Academy (Google, Tokopedia, GoTo, Traveloka)</b> — Lulusan Machine Learning (MSIB Kemendikbud 2024 | Nilai Akhir: 85/100)', bullet_style))
        story.append(Paragraph('&bull; <b>Binar Academy & Dicoding Academy</b> — Lulusan Fullstack Web Development & MLOps (Kampus Merdeka Batch 4 2023 | Nilai: 87/100 - Top Graduate)', bullet_style))
        story.append(Spacer(1, 6))

        # Keahlian Teknis & Sertifikasi
        story.extend(section_header('Keahlian Teknis & Sertifikasi'))
        story.append(Paragraph('&bull; <b>Bahasa Pemrograman:</b> Go (Golang), TypeScript, JavaScript, Python, Java, SQL, HTML/CSS', bullet_style))
        story.append(Paragraph('&bull; <b>Framework & Runtimes:</b> Next.js, React, Go Fiber, Electron, FastAPI, Gradio 6.x, Node.js, Express, Docker, REST APIs, Webhooks', bullet_style))
        story.append(Paragraph('&bull; <b>Database & AI/ML:</b> DuckDB, PostgreSQL, MySQL, MongoDB, SQLite, ChromaDB, Hybrid RAG, Text-to-SQL, YOLO26, ONNX Runtime FP16, Computer Vision, MLOps, MLflow, Prometheus, Grafana, DVC', bullet_style))
        story.append(Paragraph('&bull; <b>Sertifikasi:</b> Dev Certified for Machine Learning with TensorFlow (DCML) | MikroTik MTCNA | Google IT Automation with Python | PTESOL Certified', bullet_style))

    doc.build(story)
    r = pypdf.PdfReader(output_path)
    print(f"Built {output_path} -> {len(r.pages)} pages")
    return len(r.pages)

if __name__ == '__main__':
    en_p = build_pdf('en', 'public/cv-en.pdf')
    id_p = build_pdf('id', 'public/cv-id.pdf')
    print(f"Result: EN = {en_p} pages, ID = {id_p} pages.")
