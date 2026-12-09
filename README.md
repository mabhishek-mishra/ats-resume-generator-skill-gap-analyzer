# ATS-Friendly Dynamic Resume Generator & Skill-Gap Analyzer

A free, 100% client-side web application built for the students seeking for internship or jobs and facing problem for making ats friendly resume.

## Problem Solved
Students and fresh graduates struggle with MS Word formatting breaks, paywalled online resume builders, decorative templates that fail company Applicant Tracking Systems (ATS), and unclear skill expectations for technical roles. This tool generates a clean, ATS-safe A4 PDF resume while benchmarking skills against real job and internship tracks—with zero server cost or login.

## Key Features
- *Dynamic Education Builder:* Click *+ Add Another Education** to add or remove degrees (B.Tech, Class XII, Class X) with right-aligned dates and CGPA/percentages.
- *Multi-Column ATS-Safe Skills Grid:* Toggle between 3, 2, or 1 columns using CSS Grid on a single semantic `<ul><li>` list so ATS text parsers read cleanly from top to bottom.
- *Auto-Hiding Optional Sections:* Leaving Professional Summary, Work Experience, Academic Projects, or Certifications blank automatically hides the entire section (`display: none`) so no empty headings appear.
- *Dual-Mode Job & Internship Skill-Gap Analyzer:* Compares normalized skills (including shortcuts like `js` → `JavaScript` and `dsa` → `Data Structures`) against **6 Full-Time Job Role*, *5 Student Internship Tracks*, or any pasted *Custom Job Description (JD)*, displaying a live Match % and clickable `+ Skill` tags.
- *Dark Mode + Free Browser PDF Export:* Dark workspace for comfortable editing while keeping the A4 resume sheet pure white (`#ffffff`), exported cleanly via `window.print()` and CSS `@media print`.
