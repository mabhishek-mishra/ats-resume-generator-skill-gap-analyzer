import os
import re
import zipfile
import shutil

project_dir = "ats-resume-generator"
if os.path.exists(project_dir):
    shutil.rmtree(project_dir)
os.makedirs(project_dir, exist_ok=True)

index_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Free, client-side ATS-Friendly Dynamic Resume Generator with a Dual-Mode Job and Internship Skill-Gap Analyzer built using pure HTML5, CSS3, and Vanilla JavaScript.">
  <title>ATS-Friendly Dynamic Resume Generator &amp; Skill-Gap Analyzer</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <!-- TOP NAVIGATION BAR (Hidden during Print / PDF Export) -->
  <header class="top-navbar">
    <div class="nav-brand">
      <h1>ATS Resume Generator &amp; Skill-Gap Analyzer</h1>
      <p>100% Client-Side &bull; Role-Neutral ATS PDF &bull; Jobs, Internships &amp; Custom JD</p>
    </div>
    <div class="nav-actions">
      <button type="button" id="sample-intern-btn" class="btn-nav">Fresher / Intern Sample</button>
      <button type="button" id="sample-job-btn" class="btn-nav">Full-Time Job Sample</button>
      <button type="button" id="clear-optional-btn" class="btn-nav">Clear Optional</button>
      <button type="button" id="theme-toggle-btn" class="btn-theme">Dark Mode: OFF</button>
    </div>
  </header>

  <!-- MAIN TWO-COLUMN WORKSPACE -->
  <main class="workspace">

    <!-- LEFT COLUMN: 4-STEP NUMBERED INPUT FORM (Hidden on Print) -->
    <section class="form-panel" aria-label="Resume Input Form">
      <form id="resume-form">

        <!-- STEP 1: PERSONAL & CONTACT DETAILS -->
        <div class="step-card">
          <div class="step-header">
            <span class="step-badge">1</span>
            <h2>Personal &amp; Contact Details</h2>
          </div>
          <p class="step-hint">Prints cleanly at the top of your resume. Target job or internship labels are never added here.</p>

          <label for="input-name">Full Name</label>
          <input type="text" id="input-name" placeholder="e.g., Aarav Sharma" required>

          <div class="two-col-inputs">
            <div>
              <label for="input-email">Email Address</label>
              <input type="email" id="input-email" placeholder="e.g., aarav@email.com" required>
            </div>
            <div>
              <label for="input-phone">Phone Number</label>
              <input type="text" id="input-phone" placeholder="e.g., +91 98765 43210" required>
            </div>
          </div>

          <div class="two-col-inputs">
            <div>
              <label for="input-links">GitHub / LinkedIn (Optional)</label>
              <input type="text" id="input-links" placeholder="e.g., github.com/aarav | linkedin.com/in/aarav">
            </div>
            <div>
              <label for="input-location">City, State (Optional)</label>
              <input type="text" id="input-location" placeholder="e.g., Greater Noida, UP">
            </div>
          </div>
        </div>

        <!-- STEP 2: DYNAMIC EDUCATION & MULTI-COLUMN TECHNICAL SKILLS -->
        <div class="step-card">
          <div class="step-header">
            <span class="step-badge">2</span>
            <h2>Education &amp; Technical Skills</h2>
          </div>

          <div class="sub-bar">
            <span class="sub-label">Education Entries</span>
            <button type="button" id="add-edu-btn" class="btn-small">+ Add Another Education</button>
          </div>
          <div id="education-cards-container">
            <!-- Dynamic Education cards are injected here by script.js -->
          </div>

          <label for="input-skills">Technical Skills (separate with commas)</label>
          <input type="text" id="input-skills" placeholder="e.g., HTML, CSS, JavaScript, SQL, Git" required>

          <label for="input-skills-cols">Resume Skills Layout (ATS-Safe CSS Grid)</label>
          <select id="input-skills-cols">
            <option value="3" selected>3 Columns (Compact — Best for 6–12 Skills)</option>
            <option value="2">2 Columns (Balanced)</option>
            <option value="1">1 Column (Classic Vertical List)</option>
          </select>
        </div>

        <!-- STEP 3: OPTIONAL SECTIONS (AUTO-HIDE IF LEFT BLANK) -->
        <div class="step-card">
          <div class="step-header">
            <span class="step-badge">3</span>
            <h2>Optional Sections (Auto-Hide if Blank)</h2>
          </div>
          <p class="step-hint">Leave any field empty and its heading automatically disappears from the resume.</p>

          <label for="input-summary">Professional Summary (Optional)</label>
          <textarea id="input-summary" rows="2" placeholder="2 concise lines summarizing your technical strengths and goals."></textarea>

          <label for="input-experience">Work Experience / Internships (One bullet per line — Leave blank for Freshers)</label>
          <textarea id="input-experience" rows="3" placeholder="e.g., Web Development Intern, ABC Tech (May–Jul 2026): Built responsive dashboards using HTML, CSS, and JavaScript."></textarea>

          <label for="input-projects">Academic Projects (One bullet per line)</label>
          <textarea id="input-projects" rows="3" placeholder="e.g., ATS Resume Generator &amp; Skill-Gap Analyzer: Built a zero-dependency web app in Vanilla JS with dynamic DOM cards and @media print PDF export."></textarea>

          <label for="input-certifications">Certifications &amp; Achievements (One bullet per line)</label>
          <textarea id="input-certifications" rows="2" placeholder="e.g., Harvard CS50P — Introduction to Programming with Python (2026)"></textarea>
        </div>

        <!-- STEP 4: JOB & INTERNSHIP SKILL-GAP CHECKER -->
        <div class="step-card step-card-accent">
          <div class="step-header">
            <span class="step-badge badge-gold">4</span>
            <h2>Job &amp; Internship Skill-Gap Checker</h2>
          </div>
          <p class="step-hint">Used strictly to calculate your skill gap — never printed onto your resume.</p>

          <label for="input-role">Select Target Job Role, Internship, or Custom JD</label>
          <select id="input-role">
            <optgroup label="Full-Time Job Roles (8 Core Competencies)">
              <option value="job_fullstack">Job: Full-Stack Software Engineer</option>
              <option value="job_sde">Job: Software Development Engineer (SDE-1)</option>
              <option value="job_data">Job: Data Analyst / BI Engineer</option>
              <option value="job_frontend">Job: Frontend Web Engineer</option>
              <option value="job_python">Job: Python Backend Engineer</option>
              <option value="job_cloud">Job: Cloud &amp; DevOps Engineer</option>
            </optgroup>
            <optgroup label="Student Internship Tracks (7 Core Competencies)">
              <option value="intern_frontend" selected>Intern: Frontend Web Developer Intern</option>
              <option value="intern_data">Intern: Data Analyst Intern</option>
              <option value="intern_sde">Intern: Software Developer Intern</option>
              <option value="intern_python">Intern: Python Developer Intern</option>
              <option value="intern_cloud">Intern: Cloud &amp; DevOps Intern</option>
            </optgroup>
            <optgroup label="Custom Company Job Description">
              <option value="custom_jd">Custom Job Description (Paste Required Skills)</option>
            </optgroup>
          </select>

          <div id="custom-jd-box" class="custom-jd-box hidden">
            <label for="input-custom-jd">Paste Required Skills from Job Description (comma-separated)</label>
            <input type="text" id="input-custom-jd" placeholder="e.g., Python, SQL, Git, FastAPI, Redis">
          </div>
        </div>

        <!-- ACTION BUTTONS -->
        <div class="form-actions">
          <button type="submit" id="generate-btn" class="btn-primary">Update Resume &amp; Check Skills</button>
          <button type="button" id="print-btn" class="btn-secondary">Print / Save ATS PDF</button>
        </div>

      </form>
    </section>

    <!-- RIGHT COLUMN: SKILL-GAP DASHBOARD + WHITE A4 ATS RESUME SHEET -->
    <section class="output-panel" aria-label="Skill-Gap Analysis and Resume Preview">

      <!-- ROLE SKILL-GAP DASHBOARD (Hidden on Print) -->
      <div id="skill-gap-panel" class="gap-dashboard">
        <div class="gap-top-row">
          <div>
            <span class="gap-eyebrow">Job &amp; Internship Skill-Gap Dashboard (Hidden on PDF)</span>
            <h2 id="gap-role-title">Target Role: Frontend Web Developer Intern</h2>
          </div>
          <div class="gap-score-pill" id="gap-score-pill">0% Match</div>
        </div>

        <div class="progress-track">
          <div id="gap-progress-bar" class="progress-fill"></div>
        </div>
        <p id="gap-score-text" class="gap-summary-line">0 of 7 core skills matched.</p>

        <div class="gap-lists">
          <div class="gap-group">
            <span class="gap-label matched-label">Skills You Have:</span>
            <div id="gap-matched-list" class="chip-container"></div>
          </div>
          <div class="gap-group">
            <span class="gap-label missing-label">Recommended Skills to Learn (Click +Tag to add live):</span>
            <div id="gap-missing-list" class="chip-container"></div>
          </div>
        </div>
      </div>

      <!-- PURE WHITE A4 ATS-SAFE RESUME SHEET (Always White in Dark Mode & Print) -->
      <article id="resume-paper" class="resume-paper" aria-label="ATS Resume Preview">

        <header class="resume-header">
          <h1 id="display-name">Your Full Name</h1>
          <p id="display-contact">email@example.com | +91 00000 00000</p>
        </header>

        <section id="section-summary" class="resume-block">
          <h3>Professional Summary</h3>
          <p id="display-summary"></p>
        </section>

        <section id="section-education" class="resume-block">
          <h3>Education</h3>
          <div id="display-education-list"></div>
        </section>

        <section id="section-skills" class="resume-block">
          <h3>Technical Skills</h3>
          <ul id="display-skills" class="skills-grid cols-3"></ul>
        </section>

        <section id="section-experience" class="resume-block">
          <h3>Work Experience</h3>
          <ul id="display-experience" class="bullet-list"></ul>
        </section>

        <section id="section-projects" class="resume-block">
          <h3>Academic Projects</h3>
          <ul id="display-projects" class="bullet-list"></ul>
        </section>

        <section id="section-certifications" class="resume-block">
          <h3>Certifications &amp; Achievements</h3>
          <ul id="display-certifications" class="bullet-list"></ul>
        </section>

      </article>

    </section>

  </main>

  <script src="script.js"></script>
</body>
</html>
"""

style_css = """/* ==========================================================================
   ATS-Friendly Dynamic Resume Generator & Skill-Gap Analyzer
   Pure CSS3 (CSS Variables, Flexbox, CSS Grid, Dark Mode, @media print)
   ========================================================================== */

:root {
  --bg-page: #f1f5f9;
  --bg-card: #ffffff;
  --bg-subtle: #f8fafc;
  --bg-navbar: #0f172a;
  --text-main: #0f172a;
  --text-muted: #475569;
  --border-color: #cbd5e1;
  --primary: #1d4ed8;
  --primary-hover: #1e40af;
  --gap-bg: #fffbeb;
  --gap-border: #d97706;
  --gap-title: #92400e;
  --chip-match-bg: #dcfce7;
  --chip-match-text: #166534;
  --chip-miss-bg: #fee2e2;
  --chip-miss-text: #991b1b;
  --shadow-sm: 0 2px 6px rgba(15, 23, 42, 0.06);
  --shadow-paper: 0 6px 24px rgba(15, 23, 42, 0.12);
}

/* Dark Mode Palette (Resume Paper intentionally stays pure white #ffffff) */
body.dark-mode {
  --bg-page: #0b1120;
  --bg-card: #1e293b;
  --bg-subtle: #0f172a;
  --bg-navbar: #020617;
  --text-main: #f1f5f9;
  --text-muted: #94a3b8;
  --border-color: #334155;
  --primary: #3b82f6;
  --primary-hover: #2563eb;
  --gap-bg: #272010;
  --gap-border: #b45309;
  --gap-title: #fcd34d;
  --chip-match-bg: #14532d;
  --chip-match-text: #bbf7d0;
  --chip-miss-bg: #7f1d1d;
  --chip-miss-text: #fecaca;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: Arial, Helvetica, sans-serif;
  background-color: var(--bg-page);
  color: var(--text-main);
  line-height: 1.5;
  transition: background-color 0.2s ease, color 0.2s ease;
}

.hidden {
  display: none;
}

/* ---------- TOP NAVBAR ---------- */
.top-navbar {
  background-color: var(--bg-navbar);
  color: #ffffff;
  padding: 14px 24px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid #1e293b;
}

.nav-brand h1 {
  font-size: 18px;
  font-weight: 700;
}

.nav-brand p {
  font-size: 12px;
  color: #cbd5e1;
  margin-top: 2px;
}

.nav-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.btn-nav,
.btn-theme {
  padding: 8px 12px;
  font-size: 12.5px;
  font-weight: 600;
  border-radius: 6px;
  cursor: pointer;
  border: 1px solid #475569;
  background-color: #1e293b;
  color: #f8fafc;
}

.btn-nav:hover,
.btn-theme:hover {
  background-color: #334155;
}

.btn-theme {
  background-color: #2563eb;
  border-color: #3b82f6;
}

/* ---------- MAIN WORKSPACE ---------- */
.workspace {
  max-width: 1400px;
  margin: 22px auto;
  padding: 0 20px 40px 20px;
  display: flex;
  align-items: flex-start;
  gap: 24px;
}

.form-panel {
  flex: 1;
  min-width: 340px;
  max-width: 540px;
}

.output-panel {
  flex: 1.3;
  min-width: 360px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

/* ---------- STEP CARDS ---------- */
.step-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  padding: 18px;
  margin-bottom: 16px;
  box-shadow: var(--shadow-sm);
}

.step-card-accent {
  border-color: var(--gap-border);
}

.step-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}

.step-badge {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background-color: var(--primary);
  color: #ffffff;
  font-size: 13px;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.badge-gold {
  background-color: #d97706;
}

.step-header h2 {
  font-size: 15.5px;
  font-weight: 700;
}

.step-hint {
  font-size: 12px;
  color: var(--text-muted);
  margin-bottom: 10px;
}

label {
  display: block;
  font-size: 12.5px;
  font-weight: 700;
  margin-top: 10px;
  margin-bottom: 4px;
}

input[type="text"],
input[type="email"],
textarea,
select {
  width: 100%;
  padding: 9px 10px;
  border: 1px solid var(--border-color);
  border-radius: 6px;
  background-color: var(--bg-subtle);
  color: var(--text-main);
  font-family: inherit;
  font-size: 13px;
}

textarea {
  resize: vertical;
}

.two-col-inputs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

/* ---------- DYNAMIC EDUCATION CARDS ---------- */
.sub-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 6px;
  margin-bottom: 8px;
}

.sub-label {
  font-size: 12.5px;
  font-weight: 700;
}

.btn-small {
  padding: 6px 10px;
  font-size: 12px;
  font-weight: 700;
  border: none;
  border-radius: 5px;
  background-color: var(--primary);
  color: #ffffff;
  cursor: pointer;
}

.btn-small:hover {
  background-color: var(--primary-hover);
}

.edu-card {
  background-color: var(--bg-subtle);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 12px;
  margin-bottom: 10px;
}

.edu-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}

.edu-card-title {
  font-size: 12px;
  font-weight: 700;
  color: var(--primary);
}

.btn-remove {
  padding: 3px 8px;
  font-size: 11.5px;
  font-weight: 600;
  border: 1px solid #dc2626;
  background-color: transparent;
  color: #dc2626;
  border-radius: 4px;
  cursor: pointer;
}

.btn-remove:hover {
  background-color: #dc2626;
  color: #ffffff;
}

.custom-jd-box {
  margin-top: 10px;
}

/* ---------- FORM ACTION BUTTONS ---------- */
.form-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.btn-primary,
.btn-secondary {
  padding: 12px 14px;
  font-size: 14px;
  font-weight: 700;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.btn-primary {
  background-color: var(--primary);
  color: #ffffff;
}

.btn-primary:hover {
  background-color: var(--primary-hover);
}

.btn-secondary {
  background-color: #0f172a;
  color: #ffffff;
}

.btn-secondary:hover {
  background-color: #334155;
}

/* ---------- SKILL-GAP DASHBOARD ---------- */
.gap-dashboard {
  background-color: var(--gap-bg);
  border: 1.5px solid var(--gap-border);
  border-radius: 10px;
  padding: 16px 18px;
  box-shadow: var(--shadow-sm);
}

.gap-top-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 10px;
}

.gap-eyebrow {
  display: block;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.4px;
  color: var(--gap-title);
}

.gap-dashboard h2 {
  font-size: 15.5px;
  margin-top: 2px;
}

.gap-score-pill {
  padding: 6px 12px;
  border-radius: 999px;
  background-color: #15803d;
  color: #ffffff;
  font-size: 13px;
  font-weight: 700;
  white-space: nowrap;
}

.progress-track {
  width: 100%;
  height: 8px;
  background-color: rgba(148, 163, 184, 0.35);
  border-radius: 999px;
  overflow: hidden;
  margin-bottom: 8px;
}

.progress-fill {
  height: 100%;
  width: 0%;
  background-color: #16a34a;
  transition: width 0.25s ease;
}

.gap-summary-line {
  font-size: 12.5px;
  font-weight: 600;
  margin-bottom: 10px;
}

.gap-lists {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.gap-label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  margin-bottom: 5px;
}

.matched-label {
  color: var(--chip-match-text);
}

.missing-label {
  color: var(--chip-miss-text);
}

.chip-container {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.chip-matched,
.chip-missing {
  font-size: 12px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 999px;
}

.chip-matched {
  background-color: var(--chip-match-bg);
  color: var(--chip-match-text);
}

.chip-missing {
  border: 1px solid var(--chip-miss-text);
  background-color: var(--chip-miss-bg);
  color: var(--chip-miss-text);
  cursor: pointer;
}

.chip-missing:hover {
  opacity: 0.85;
}

/* ---------- PURE WHITE A4 ATS-SAFE RESUME SHEET ---------- */
.resume-paper {
  background-color: #ffffff;
  color: #000000;
  border: 1px solid #cbd5e1;
  box-shadow: var(--shadow-paper);
  padding: 36px 42px;
  min-height: 820px;
}

.resume-header {
  text-align: center;
  padding-bottom: 10px;
  border-bottom: 2px solid #0f172a;
  margin-bottom: 16px;
}

.resume-header h1 {
  font-size: 24px;
  font-weight: 700;
  letter-spacing: 0.4px;
  color: #000000;
  margin-bottom: 4px;
}

.resume-header p {
  font-size: 12.5px;
  color: #1f2937;
}

.resume-block {
  margin-bottom: 15px;
}

.resume-block h3 {
  font-size: 13px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  color: #0f172a;
  border-bottom: 1px solid #94a3b8;
  padding-bottom: 3px;
  margin-bottom: 8px;
}

.resume-block p {
  font-size: 12.5px;
  line-height: 1.5;
  color: #111827;
}

/* Dynamic Executive Education Rows */
.edu-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  margin-bottom: 8px;
}

.edu-left {
  flex: 1;
}

.edu-degree {
  font-size: 13px;
  font-weight: 700;
  color: #000000;
}

.edu-inst {
  font-size: 12.5px;
  color: #1f2937;
}

.edu-right {
  text-align: right;
  white-space: nowrap;
}

.edu-year {
  font-size: 12.5px;
  font-weight: 700;
  color: #000000;
}

.edu-score {
  font-size: 12px;
  color: #1f2937;
}

/* Multi-Column ATS-Safe Technical Skills Grid (Single <ul><li> list) */
.skills-grid {
  list-style-type: disc;
  padding-left: 18px;
  display: grid;
  column-gap: 20px;
  row-gap: 4px;
  font-size: 12.5px;
  color: #111827;
}

.skills-grid.cols-3 {
  grid-template-columns: repeat(3, 1fr);
}

.skills-grid.cols-2 {
  grid-template-columns: repeat(2, 1fr);
}

.skills-grid.cols-1 {
  grid-template-columns: 1fr;
}

/* Standard Bullet Lists for Experience, Projects, Certifications */
.bullet-list {
  list-style-type: disc;
  padding-left: 18px;
  font-size: 12.5px;
  line-height: 1.5;
  color: #111827;
}

.bullet-list li {
  margin-bottom: 4px;
}

/* ---------- RESPONSIVE LAYOUT ---------- */
@media (max-width: 960px) {
  .workspace {
    flex-direction: column;
  }

  .form-panel,
  .output-panel {
    max-width: 100%;
    width: 100%;
  }

  .resume-paper {
    padding: 24px;
  }
}

/* ---------- PRINT / SAVE AS PDF RULES ---------- */
@media print {
  @page {
    size: A4 portrait;
    margin: 12mm;
  }

  body,
  body.dark-mode {
    background-color: #ffffff !important;
    color: #000000 !important;
  }

  .top-navbar,
  .form-panel,
  .gap-dashboard {
    display: none !important;
  }

  .workspace {
    display: block;
    margin: 0;
    padding: 0;
    max-width: 100%;
  }

  .output-panel {
    display: block;
    width: 100%;
  }

  .resume-paper {
    border: none;
    box-shadow: none;
    padding: 0;
    min-height: auto;
    width: 100%;
  }
}
"""

script_js = """/* ==========================================================================
   ATS-Friendly Dynamic Resume Generator & Skill-Gap Analyzer
   Pure Vanilla JavaScript (Beginner-Friendly DOM Manipulation, Zero Frameworks)
   ========================================================================== */

// 1. Role Competency Matrix: 6 Full-Time Job Roles (8 skills) + 5 Internships (7 skills)
const roleDatabase = {
  job_fullstack: {
    label: "Job: Full-Stack Software Engineer",
    skills: ["HTML", "CSS", "JavaScript", "React", "Node.js", "SQL", "Git", "REST APIs"]
  },
  job_sde: {
    label: "Job: Software Development Engineer (SDE-1)",
    skills: ["C++", "Java/Python", "Data Structures", "Algorithms", "OOPs", "SQL", "Git", "System Design"]
  },
  job_data: {
    label: "Job: Data Analyst / BI Engineer",
    skills: ["Python", "SQL", "Excel", "Power BI", "Pandas", "Statistics", "Data Visualization", "ETL"]
  },
  job_frontend: {
    label: "Job: Frontend Web Engineer",
    skills: ["HTML", "CSS", "JavaScript", "TypeScript", "React", "Responsive Design", "Git", "Web Performance"]
  },
  job_python: {
    label: "Job: Python Backend Engineer",
    skills: ["Python", "SQL", "FastAPI/Flask", "Django", "REST APIs", "Docker", "Git", "Unit Testing"]
  },
  job_cloud: {
    label: "Job: Cloud & DevOps Engineer",
    skills: ["Linux", "Git", "Docker", "Kubernetes", "AWS", "CI/CD", "Python/Bash", "Networking"]
  },
  intern_frontend: {
    label: "Intern: Frontend Web Developer Intern",
    skills: ["HTML", "CSS", "JavaScript", "Responsive Design", "Git", "REST APIs", "React"]
  },
  intern_data: {
    label: "Intern: Data Analyst Intern",
    skills: ["Python", "SQL", "Excel", "Power BI", "Statistics", "Data Visualization", "Pandas"]
  },
  intern_sde: {
    label: "Intern: Software Developer Intern",
    skills: ["C++/Java", "Data Structures", "Algorithms", "SQL", "Git", "OOPs", "Problem Solving"]
  },
  intern_python: {
    label: "Intern: Python Developer Intern",
    skills: ["Python", "OOPs", "SQL", "Git", "Flask/FastAPI", "Data Structures", "REST APIs"]
  },
  intern_cloud: {
    label: "Intern: Cloud & DevOps Intern",
    skills: ["Linux", "Git", "Networking Basics", "Docker", "SQL", "Python/Bash", "AWS Basics"]
  }
};

// 2. Common Student Abbreviations / Aliases for Accurate Skill Matching
const skillAliases = {
  "html5": "html",
  "css3": "css",
  "js": "javascript",
  "ts": "typescript",
  "reactjs": "react",
  "react.js": "react",
  "node": "node.js",
  "nodejs": "node.js",
  "py": "python",
  "cpp": "c++",
  "dsa": "data structures",
  "oop": "oops",
  "object oriented programming": "oops",
  "github": "git",
  "git/github": "git",
  "rest": "rest apis",
  "rest api": "rest apis",
  "mysql": "sql",
  "postgresql": "sql",
  "ms excel": "excel",
  "data viz": "data visualization",
  "powerbi": "power bi",
  "k8s": "kubernetes",
  "cicd": "ci/cd",
  "networking": "networking basics"
};

// 3. Grab Core DOM References
const resumeForm = document.getElementById("resume-form");
const eduContainer = document.getElementById("education-cards-container");
const addEduBtn = document.getElementById("add-edu-btn");
const roleSelect = document.getElementById("input-role");
const customJdBox = document.getElementById("custom-jd-box");
const customJdInput = document.getElementById("input-custom-jd");
const skillsColsSelect = document.getElementById("input-skills-cols");
const printBtn = document.getElementById("print-btn");
const themeToggleBtn = document.getElementById("theme-toggle-btn");
const sampleInternBtn = document.getElementById("sample-intern-btn");
const sampleJobBtn = document.getElementById("sample-job-btn");
const clearOptionalBtn = document.getElementById("clear-optional-btn");

/* --------------------------------------------------------------------------
   DYNAMIC EDUCATION CARD BUILDER (+ Add Another Education)
   -------------------------------------------------------------------------- */
function addEducationCard(degree, institution, year, score) {
  const card = document.createElement("div");
  card.className = "edu-card";

  const topBar = document.createElement("div");
  topBar.className = "edu-card-top";

  const cardTitle = document.createElement("span");
  cardTitle.className = "edu-card-title";
  cardTitle.textContent = "Education Entry";

  const removeBtn = document.createElement("button");
  removeBtn.type = "button";
  removeBtn.className = "btn-remove";
  removeBtn.textContent = "Remove";
  removeBtn.addEventListener("click", function () {
    eduContainer.removeChild(card);
    reindexEducationCards();
    updateAll();
  });

  topBar.appendChild(cardTitle);
  topBar.appendChild(removeBtn);
  card.appendChild(topBar);

  const degLabel = document.createElement("label");
  degLabel.textContent = "Degree / Course";
  const degInput = document.createElement("input");
  degInput.type = "text";
  degInput.className = "edu-degree-input";
  degInput.placeholder = "e.g., B.Tech in Information Technology";
  degInput.value = degree || "";
  degInput.addEventListener("input", updateAll);

  const instLabel = document.createElement("label");
  instLabel.textContent = "College / School / Board";
  const instInput = document.createElement("input");
  instInput.type = "text";
  instInput.className = "edu-inst-input";
  instInput.placeholder = "e.g., Galgotias College of Engineering and Technology";
  instInput.value = institution || "";
  instInput.addEventListener("input", updateAll);

  const rowGrid = document.createElement("div");
  rowGrid.className = "two-col-inputs";

  const yearWrap = document.createElement("div");
  const yearLabel = document.createElement("label");
  yearLabel.textContent = "Year / Session";
  const yearInput = document.createElement("input");
  yearInput.type = "text";
  yearInput.className = "edu-year-input";
  yearInput.placeholder = "e.g., 2026–2030";
  yearInput.value = year || "";
  yearInput.addEventListener("input", updateAll);
  yearWrap.appendChild(yearLabel);
  yearWrap.appendChild(yearInput);

  const scoreWrap = document.createElement("div");
  const scoreLabel = document.createElement("label");
  scoreLabel.textContent = "CGPA / Percentage";
  const scoreInput = document.createElement("input");
  scoreInput.type = "text";
  scoreInput.className = "edu-score-input";
  scoreInput.placeholder = "e.g., CGPA: 8.6 / 10";
  scoreInput.value = score || "";
  scoreInput.addEventListener("input", updateAll);
  scoreWrap.appendChild(scoreLabel);
  scoreWrap.appendChild(scoreInput);

  rowGrid.appendChild(yearWrap);
  rowGrid.appendChild(scoreWrap);

  card.appendChild(degLabel);
  card.appendChild(degInput);
  card.appendChild(instLabel);
  card.appendChild(instInput);
  card.appendChild(rowGrid);

  eduContainer.appendChild(card);
  reindexEducationCards();
}

function reindexEducationCards() {
  const cards = eduContainer.querySelectorAll(".edu-card");
  for (let i = 0; i < cards.length; i = i + 1) {
    const titleEl = cards[i].querySelector(".edu-card-title");
    if (titleEl) {
      titleEl.textContent = "Education #" + (i + 1);
    }
  }
}

/* --------------------------------------------------------------------------
   SAFE DOM RENDERING HELPERS (.textContent prevents XSS Injection)
   -------------------------------------------------------------------------- */
function renderEducationSection() {
  const section = document.getElementById("section-education");
  const listContainer = document.getElementById("display-education-list");
  listContainer.innerHTML = "";

  const cards = eduContainer.querySelectorAll(".edu-card");
  let validCount = 0;

  for (let i = 0; i < cards.length; i = i + 1) {
    const degree = cards[i].querySelector(".edu-degree-input").value.trim();
    const inst = cards[i].querySelector(".edu-inst-input").value.trim();
    const year = cards[i].querySelector(".edu-year-input").value.trim();
    const score = cards[i].querySelector(".edu-score-input").value.trim();

    if (degree !== "" || inst !== "") {
      validCount = validCount + 1;

      const row = document.createElement("div");
      row.className = "edu-row";

      const left = document.createElement("div");
      left.className = "edu-left";

      const degEl = document.createElement("div");
      degEl.className = "edu-degree";
      degEl.textContent = degree;

      const instEl = document.createElement("div");
      instEl.className = "edu-inst";
      instEl.textContent = inst;

      left.appendChild(degEl);
      left.appendChild(instEl);

      const right = document.createElement("div");
      right.className = "edu-right";

      const yearEl = document.createElement("div");
      yearEl.className = "edu-year";
      yearEl.textContent = year;

      const scoreEl = document.createElement("div");
      scoreEl.className = "edu-score";
      scoreEl.textContent = score;

      right.appendChild(yearEl);
      right.appendChild(scoreEl);

      row.appendChild(left);
      row.appendChild(right);
      listContainer.appendChild(row);
    }
  }

  section.style.display = validCount > 0 ? "block" : "none";
}

function renderSkillsSection(rawSkillsString) {
  const section = document.getElementById("section-skills");
  const skillsUl = document.getElementById("display-skills");
  skillsUl.innerHTML = "";

  // Apply chosen column count (3, 2, or 1)
  const cols = skillsColsSelect.value;
  skillsUl.className = "skills-grid cols-" + cols;

  const rawArray = rawSkillsString.split(",");
  const cleanedSkills = [];

  for (let i = 0; i < rawArray.length; i = i + 1) {
    const item = rawArray[i].trim();
    if (item !== "") {
      cleanedSkills.push(item);
      const li = document.createElement("li");
      li.textContent = item;
      skillsUl.appendChild(li);
    }
  }

  section.style.display = cleanedSkills.length > 0 ? "block" : "none";
  return cleanedSkills;
}

function renderBulletSection(textareaId, sectionId, listId) {
  const rawText = document.getElementById(textareaId).value;
  const section = document.getElementById(sectionId);
  const ul = document.getElementById(listId);
  ul.innerHTML = "";

  const lines = rawText.split("\\n");
  let count = 0;

  for (let i = 0; i < lines.length; i = i + 1) {
    const line = lines[i].trim();
    if (line !== "") {
      count = count + 1;
      const li = document.createElement("li");
      li.textContent = line;
      ul.appendChild(li);
    }
  }

  // Auto-hide entire heading & section if empty
  section.style.display = count > 0 ? "block" : "none";
}

/* --------------------------------------------------------------------------
   SKILL-GAP NORMALIZATION & MATCHING ENGINE (JOBS + INTERNSHIPS + CUSTOM JD)
   -------------------------------------------------------------------------- */
function normalizeToken(skillText) {
  const lower = skillText.trim().toLowerCase();
  if (skillAliases[lower]) {
    return skillAliases[lower];
  }
  return lower;
}

function isSkillMatched(requiredSkill, normalizedUserList) {
  // Handle compound required skills such as "Java/Python" or "FastAPI/Flask"
  const options = requiredSkill.split("/");
  for (let i = 0; i < options.length; i = i + 1) {
    const reqNorm = normalizeToken(options[i]);
    if (normalizedUserList.indexOf(reqNorm) !== -1) {
      return true;
    }
  }
  // Also check full string match
  const fullNorm = normalizeToken(requiredSkill);
  return normalizedUserList.indexOf(fullNorm) !== -1;
}

function analyzeSkillGap(userSkillsArray) {
  const selectedKey = roleSelect.value;
  let targetLabel = "";
  let requiredSkills = [];

  if (selectedKey === "custom_jd") {
    customJdBox.classList.remove("hidden");
    targetLabel = "Custom Job Description";
    const rawJd = customJdInput.value.split(",");
    for (let i = 0; i < rawJd.length; i = i + 1) {
      const cleaned = rawJd[i].trim();
      if (cleaned !== "") {
        requiredSkills.push(cleaned);
      }
    }
  } else {
    customJdBox.classList.add("hidden");
    targetLabel = roleDatabase[selectedKey].label;
    requiredSkills = roleDatabase[selectedKey].skills;
  }

  document.getElementById("gap-role-title").textContent = "Target: " + targetLabel;

  // Normalize all skills entered by the user
  const normalizedUser = [];
  for (let i = 0; i < userSkillsArray.length; i = i + 1) {
    normalizedUser.push(normalizeToken(userSkillsArray[i]));
  }

  const matched = [];
  const missing = [];

  for (let i = 0; i < requiredSkills.length; i = i + 1) {
    const req = requiredSkills[i];
    if (isSkillMatched(req, normalizedUser)) {
      matched.push(req);
    } else {
      missing.push(req);
    }
  }

  // Calculate Match Percentage: (Matched / Total Required) * 100
  let percent = 0;
  if (requiredSkills.length > 0) {
    percent = (matched.length / requiredSkills.length) * 100;
  }
  const percentText = percent.toFixed(1);

  document.getElementById("gap-score-pill").textContent = percentText + "% Match";
  document.getElementById("gap-progress-bar").style.width = percentText + "%";

  if (requiredSkills.length === 0) {
    document.getElementById("gap-score-text").textContent =
      "Paste comma-separated skills from a company job post above to calculate your match.";
  } else {
    document.getElementById("gap-score-text").textContent =
      matched.length + " of " + requiredSkills.length + " core competencies matched (" + percentText + "%).";
  }

  // Render Matched Chips
  const matchedContainer = document.getElementById("gap-matched-list");
  matchedContainer.innerHTML = "";
  if (matched.length === 0) {
    const emptyMsg = document.createElement("span");
    emptyMsg.className = "step-hint";
    emptyMsg.textContent = "No matching core skills yet.";
    matchedContainer.appendChild(emptyMsg);
  } else {
    for (let i = 0; i < matched.length; i = i + 1) {
      const chip = document.createElement("span");
      chip.className = "chip-matched";
      chip.textContent = matched[i];
      matchedContainer.appendChild(chip);
    }
  }

  // Render Clickable Missing Skill Chips (+ Skill)
  const missingContainer = document.getElementById("gap-missing-list");
  missingContainer.innerHTML = "";
  if (requiredSkills.length > 0 && missing.length === 0) {
    const doneMsg = document.createElement("span");
    doneMsg.className = "chip-matched";
    doneMsg.textContent = "All core skills covered for this role!";
    missingContainer.appendChild(doneMsg);
  } else {
    for (let i = 0; i < missing.length; i = i + 1) {
      const skillToAdd = missing[i];
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chip-missing";
      btn.textContent = "+ " + skillToAdd;

      btn.addEventListener("click", function () {
        const skillsInput = document.getElementById("input-skills");
        const currentText = skillsInput.value.trim();
        // If compound skill like "Java/Python", add the first clean option
        const cleanAdd = skillToAdd.indexOf("/") !== -1 ? skillToAdd.split("/")[0] : skillToAdd;
        if (currentText === "") {
          skillsInput.value = cleanAdd;
        } else {
          skillsInput.value = currentText + ", " + cleanAdd;
        }
        updateAll();
      });

      missingContainer.appendChild(btn);
    }
  }
}

/* --------------------------------------------------------------------------
   MASTER UPDATE FUNCTION (Updates Resume Sheet + Skill-Gap Dashboard)
   -------------------------------------------------------------------------- */
function updateAll() {
  // 1. Personal & Contact Header (Strictly Role-Neutral)
  const nameVal = document.getElementById("input-name").value.trim();
  const emailVal = document.getElementById("input-email").value.trim();
  const phoneVal = document.getElementById("input-phone").value.trim();
  const linksVal = document.getElementById("input-links").value.trim();
  const locationVal = document.getElementById("input-location").value.trim();

  document.getElementById("display-name").textContent = nameVal !== "" ? nameVal : "Your Full Name";

  const contactParts = [];
  if (emailVal !== "") contactParts.push(emailVal);
  if (phoneVal !== "") contactParts.push(phoneVal);
  if (linksVal !== "") contactParts.push(linksVal);
  if (locationVal !== "") contactParts.push(locationVal);
  document.getElementById("display-contact").textContent = contactParts.join("  |  ");

  // 2. Professional Summary (Auto-Hide if Blank)
  const summaryVal = document.getElementById("input-summary").value.trim();
  const summarySection = document.getElementById("section-summary");
  if (summaryVal === "") {
    summarySection.style.display = "none";
  } else {
    summarySection.style.display = "block";
    document.getElementById("display-summary").textContent = summaryVal;
  }

  // 3. Dynamic Education Rows
  renderEducationSection();

  // 4. Multi-Column Technical Skills Grid
  const skillsRaw = document.getElementById("input-skills").value;
  const cleanedSkills = renderSkillsSection(skillsRaw);

  // 5. Optional Bullet Sections (Auto-Hide if Blank)
  renderBulletSection("input-experience", "section-experience", "display-experience");
  renderBulletSection("input-projects", "section-projects", "display-projects");
  renderBulletSection("input-certifications", "section-certifications", "display-certifications");

  // 6. Job & Internship Skill-Gap Analysis
  analyzeSkillGap(cleanedSkills);
}

/* --------------------------------------------------------------------------
   SAMPLE PRESETS (FRESHER / INTERN vs. FULL-TIME JOB APPLICANT)
   -------------------------------------------------------------------------- */
function loadFresherSample() {
  document.getElementById("input-name").value = "Aarav Sharma";
  document.getElementById("input-email").value = "aarav.sharma@email.com";
  document.getElementById("input-phone").value = "+91 98765 43210";
  document.getElementById("input-links").value = "github.com/aarav-dev | linkedin.com/in/aarav";
  document.getElementById("input-location").value = "Greater Noida, UP";

  eduContainer.innerHTML = "";
  addEducationCard("B.Tech in Information Technology", "Galgotias College of Engineering and Technology", "2026–2030", "CGPA: 8.6 / 10");
  addEducationCard("Class XII (CBSE — PCM)", "Senior Secondary Public School", "2025", "88.4%");

  document.getElementById("input-skills").value = "HTML, CSS, JavaScript, C";
  skillsColsSelect.value = "3";

  document.getElementById("input-summary").value =
    "First-year B.Tech IT student building clean, responsive web applications with semantic HTML5, CSS3, and Vanilla JavaScript.";
  document.getElementById("input-experience").value = "";
  document.getElementById("input-projects").value =
    "ATS-Friendly Dynamic Resume Generator: Built a zero-dependency client-side resume builder with dynamic Education cards, 3-column skills grid, and @media print PDF export.\\n" +
    "Role-Based Skill-Gap Checker: Engineered a normalized keyword matcher comparing student skills against 11 job and internship benchmarks.";
  document.getElementById("input-certifications").value =
    "Introduction to Web Development — MDN & Self-Guided Lab (2026)";

  roleSelect.value = "intern_frontend";
  updateAll();
}

function loadFullTimeJobSample() {
  document.getElementById("input-name").value = "Priya Verma";
  document.getElementById("input-email").value = "priya.verma@email.com";
  document.getElementById("input-phone").value = "+91 98111 22334";
  document.getElementById("input-links").value = "github.com/priya-verma | linkedin.com/in/priyaverma";
  document.getElementById("input-location").value = "Noida, UP";

  eduContainer.innerHTML = "";
  addEducationCard("B.Tech in Computer Science & Engineering", "Galgotias College of Engineering and Technology", "2023–2027", "CGPA: 8.9 / 10");
  addEducationCard("Class XII (CBSE)", "Delhi Public School", "2023", "92.0%");

  document.getElementById("input-skills").value = "HTML, CSS, JS, SQL, Git";
  skillsColsSelect.value = "3";

  document.getElementById("input-summary").value =
    "Final-year engineering graduate experienced in building responsive frontends, writing optimized SQL queries, and collaborating with Git version control.";
  document.getElementById("input-experience").value =
    "Software Engineering Intern, NexaTech Solutions (Jun–Aug 2026): Developed modular UI components and reduced form validation bugs by 35%.\\n" +
    "Web Team Lead, College Coding Society (2025–2026): Maintained event registration pages serving 600+ students.";
  document.getElementById("input-projects").value =
    "ATS Resume Generator & Job Skill-Gap Analyzer: Designed a role-neutral A4 PDF generator and custom job description matcher in Vanilla JavaScript.\\n" +
    "Student Course & Attendance Portal: Created normalized SQL schemas and responsive frontend dashboards.";
  document.getElementById("input-certifications").value =
    "SQL & Relational Databases — HackerRank Gold Badge\\n" +
    "Git & GitHub Version Control Workshop (2026)";

  roleSelect.value = "job_fullstack";
  updateAll();
}

/* --------------------------------------------------------------------------
   EVENT LISTENERS & INITIALIZATION
   -------------------------------------------------------------------------- */
resumeForm.addEventListener("submit", function (event) {
  // Prevent default browser page reload
  event.preventDefault();
  updateAll();
});

// Live updates as the user types or changes dropdowns
resumeForm.addEventListener("input", updateAll);
roleSelect.addEventListener("change", updateAll);
skillsColsSelect.addEventListener("change", updateAll);

addEduBtn.addEventListener("click", function () {
  addEducationCard("", "", "", "");
  updateAll();
});

printBtn.addEventListener("click", function () {
  updateAll();
  window.print();
});

themeToggleBtn.addEventListener("click", function () {
  const isDark = document.body.classList.toggle("dark-mode");
  themeToggleBtn.textContent = isDark ? "Dark Mode: ON" : "Dark Mode: OFF";
});

sampleInternBtn.addEventListener("click", loadFresherSample);
sampleJobBtn.addEventListener("click", loadFullTimeJobSample);

clearOptionalBtn.addEventListener("click", function () {
  document.getElementById("input-summary").value = "";
  document.getElementById("input-experience").value = "";
  document.getElementById("input-projects").value = "";
  document.getElementById("input-certifications").value = "";
  updateAll();
});

// Load default fresher/intern sample on page start
loadFresherSample();
"""

readme_md = """# ATS-Friendly Dynamic Resume Generator & Job/Internship Skill-Gap Analyzer

A zero-dependency, 100% client-side web application built with pure **HTML5**, **CSS3**, and **Vanilla JavaScript** for generating clean, ATS-parseable A4 PDF resumes while benchmarking your technical skills against **6 Full-Time Job Roles**, **5 Student Internship Tracks**, or any **Custom Job Description (JD)**.

## Features
- **Role-Neutral ATS Resume Header:** Never prints internal target-role labels onto your exported resume.
- **Dynamic Multi-Entry Education Builder:** Click **+ Add Another Education** to add or remove degrees (B.Tech, Class XII, Class X) with right-aligned dates and CGPA/percentages.
- **Multi-Column ATS-Safe Technical Skills Grid:** Switch between 3, 2, or 1 columns using CSS Grid on a single semantic `<ul><li>` list so ATS text parsers read cleanly from top to bottom.
- **Auto-Hiding Optional Sections:** Blank optional sections (`Professional Summary`, `Work Experience`, `Academic Projects`, `Certifications`) automatically hide (`display: none`) so no empty headings appear.
- **Dual-Mode Job & Internship Skill-Gap Analyzer:** Compares normalized user skills (including common abbreviations like `js` -> `JavaScript` and `dsa` -> `Data Structures`) against 11 preset roles or pasted company JD skills, displaying a live Match % and clickable `+ Skill` tags.
- **Dark Mode Workspace + White A4 Sheet:** Toggles dark UI theme while keeping the A4 resume paper pure white (`#ffffff`) for accurate print preview.
- **Zero-Library PDF Export:** Uses native `window.print()` with CSS `@media print` to hide the navbar, form, and skill-gap dashboard so only the clean A4 resume prints.

## Project Structure
```text
ats-resume-generator/
├── index.html       # Semantic HTML5 4-step form, Skill-Gap dashboard & A4 resume template
├── style.css        # Responsive Flexbox/Grid layout, Dark Mode variables & @media print rules
├── script.js        # Pure Vanilla JS DOM manipulation, XSS-safe .textContent & Skill-Gap engine
├── README.md        # Project overview and GitHub Pages deployment guide
└── .gitignore       # Excludes local OS and code editor metadata files