════════════════════════════════════
L U M I N A G A L L E R Y
════════════════════════════════════

A clean, lightweight image gallery built with Flask and SQLite
Designed for real-world usage, not demo screenshots.

────────────────────────────────────

OVERVIEW

Lumina Gallery is a web-based image gallery that allows users to upload, organize, and explore images using meaningful metadata such as location, date, and tags.

The project focuses on strong backend fundamentals, relational database design, and practical features like bulk uploads, rather than unnecessary UI complexity or fake AI claims.

This makes it ideal for hackathons, internships, and technical interviews.

────────────────────────────────────

KEY FEATURES

• Single and bulk image uploads
• Assign a common location for bulk uploads
• Store image metadata:
– Title
– Description
– Location
– Upload date
• Tag-based image organization using a many-to-many database relationship
• Filter images by:
– Tag
– Location
– Date
• Individual image detail pages
• Clean, responsive gallery grid layout
• Simple, explainable architecture

────────────────────────────────────

TECH STACK

Backend
• Python
• Flask

Database
• SQLite

Frontend
• HTML
• CSS (no frameworks, no distractions)

Storage
• Local filesystem (static/uploads)

────────────────────────────────────

PROJECT STRUCTURE

lumina-gallery
│
├── app.py
├── database.db
├── init_db.py
├── templates
│ ├── index.html
│ ├── upload.html
│ └── image.html
├── static
│ ├── style.css
│ └── uploads
└── README

────────────────────────────────────

DATABASE DESIGN

Images Table
Stores core image metadata including filename, title, description, location, and upload timestamp.

Tags Table
Stores unique tags to prevent duplication and maintain consistency.

Image_Tags Table
Implements a many-to-many relationship between images and tags, enabling flexible filtering and clean data normalization.

This schema is designed to scale logically without overcomplication.

────────────────────────────────────

HOW TO RUN LOCALLY

Clone the repository
git clone https://github.com/yourusername/lumina-gallery.git

cd lumina-gallery

Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

Install dependencies
pip install flask

Initialize the database
python3 init_db.py

Run the application
python3 app.py

Open in browser
http://127.0.0.1:5000/

────────────────────────────────────

USAGE

• Upload single or multiple images from the Upload page
• For bulk uploads, provide one common location
• Add optional comma-separated tags
Example: nature, sunset, travel
• Click on any image to view detailed information
• Filter images using URL routes:
/tag/<tag>
/location/<location>
/date/YYYY-MM-DD

────────────────────────────────────

DESIGN PHILOSOPHY

• Prioritize clarity over cleverness
• Use relational databases properly
• Avoid black-box AI features that cannot be explained
• Build features that real users would actually need
• Keep the codebase readable and defensible

────────────────────────────────────

FUTURE ENHANCEMENTS

• UI-based filters (dropdowns instead of URL routes)
• Edit and delete image functionality
• User authentication and access control
• Optional face detection for grouping images (experimental, non-core)

────────────────────────────────────

AUTHOR

Aryaman
Engineering Student

Built as a practical demonstration of backend development, database design, and system thinking for hackathons and internships.

════════════════════════════════════

This version looks serious, polished, and intentional.
If a judge or recruiter reads this, they immediately know you understand what you’re doing.