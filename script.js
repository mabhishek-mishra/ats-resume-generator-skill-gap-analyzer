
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

  const lines = rawText.split("\n");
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
    "ATS-Friendly Dynamic Resume Generator: Built a zero-dependency client-side resume builder with dynamic Education cards, 3-column skills grid, and @media print PDF export.\n" +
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
    "Software Engineering Intern, NexaTech Solutions (Jun–Aug 2026): Developed modular UI components and reduced form validation bugs by 35%.\n" +
    "Web Team Lead, College Coding Society (2025–2026): Maintained event registration pages serving 600+ students.";
  document.getElementById("input-projects").value =
    "ATS Resume Generator & Job Skill-Gap Analyzer: Designed a role-neutral A4 PDF generator and custom job description matcher in Vanilla JavaScript.\n" +
    "Student Course & Attendance Portal: Created normalized SQL schemas and responsive frontend dashboards.";
  document.getElementById("input-certifications").value =
    "SQL & Relational Databases — HackerRank Gold Badge\n" +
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
