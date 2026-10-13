# Demo Video Recording Script (3-5 Minutes)
## Smart Resume Analyzer with AI-Based Feedback

**Platform:** SkillOrbit AI Capstone Project  
**Target Duration:** 3 to 5 minutes  
**Recommended Recording Tool:** OBS Studio, Loom, or Windows Game Bar (Win + G)  

---

### Pre-Recording Setup Checklist
1. Open terminal in project root and run `python app.py`.
2. Open browser at `http://127.0.0.1:5000`.
3. Have `sample_resumes/` folder open in file explorer:
   - `John_Doe_Data_Analyst.pdf`
   - `Junior_Developer_Needs_Improvement.pdf`
4. Set browser zoom to 100% or 110% for crisp display.

---

### Step-by-Step Recording Walkthrough

#### Segment 1: Introduction & Project Overview (0:00 - 0:45)
- **Visual:** Browser showing the Home page (`http://127.0.0.1:5000`).
- **Spoken Script:**
  > "Hello everyone! Welcome to the demonstration of my Artificial Intelligence Capstone Project for SkillOrbit: the **Smart Resume Analyzer with AI-Based Feedback**."
  > 
  > "In today's recruitment market, resumes undergo automated screening by Applicant Tracking Systems before reaching human recruiters. The goal of this project is to create an intelligent, transparent web application that parses resumes in PDF or Word format, scores them out of 100, matches keywords against industry roles, and delivers actionable, prioritized feedback."

#### Segment 2: Home Page & Ingestion Module (0:45 - 1:30)
- **Visual:** Scroll slightly through the home page. Point out the drag-and-drop zone and the role dropdown.
- **Spoken Script:**
  > "As you can see on the landing page, our interface is modern, clean, and intuitive. Users can select from industry roles like Data Analyst, Web Developer, AI Engineer, Cloud Engineer, or Software Engineer. We also built an optional feature allowing users to paste a custom Job Description for custom TF-IDF similarity matching."
  > 
  > "Let's test our application with a sample resume: `John_Doe_Data_Analyst.pdf` targeting the **Data Analyst** role."
- **Action:** Drag and drop `sample_resumes/John_Doe_Data_Analyst.pdf` into the dropzone. Click **'Analyze Resume Now'**.

#### Segment 3: Analysis Dashboard Walkthrough (1:30 - 3:00)
- **Visual:** The dashboard loads instantly.
- **Spoken Script:**
  > "Here is our comprehensive Analysis Dashboard—Module 5 of the project.
  > 
  > At the very top, our system has extracted the candidate's name, email, phone number, and document metrics without any manual input.
  > 
  > Looking at the key metrics cards:
  > - **Overall Resume Score:** John scored **92/100 (Grade: A+)**, placing him in the ATS Ready tier.
  > - **ATS Compatibility:** He achieved an **88.4% match** against the Data Analyst industry taxonomy.
  > - **Document Analytics:** 418 words, 11 bullet points, and 5 quantifiable metrics detected.
  > 
  > Below, we have an interactive **Competency Radar Chart** powered by Chart.js. It visually plots the candidate's scores across Structure, Contact, Impact, Technical Skills, and Formatting against an ideal industry benchmark.
  > 
  > Next is our **ATS Keyword Gap Analysis**. Here, green badges show matched skills like SQL, Python, Tableau, and ETL, while red badges highlight missing keywords that the candidate could consider adding.
  > 
  > And most importantly, Module 4: **Smart AI Feedback**. Our rule-based AI organizes recommendations into High, Medium, and Low priorities with concrete action items."

#### Segment 4: Report Export & History Features (3:00 - 4:00)
- **Visual:** Click **'View / Print Report'** button.
- **Spoken Script:**
  > "When a student or career counselor wants a shareable record, they can click 'View / Print Report'. This generates a formal evaluation report formatted specifically for printing or saving directly to PDF with one click."
- **Action:** Click 'Evaluation History' in the navbar to show the SQLite history table.
  > "All past evaluations are automatically saved to our SQLite database. Users can search and review previous submissions anytime."

#### Segment 5: Testing a Developing Resume & Edge Case (4:00 - 4:45)
- **Action:** Click 'New Analysis' and upload `sample_resumes/Junior_Developer_Needs_Improvement.pdf`.
- **Spoken Script:**
  > "To demonstrate the robustness of our feedback logic, let's upload an entry-level resume needing improvement. 
  > 
  > Notice how the system immediately flags:
  > - Low score of 42/100 (Grade C)
  > - High Priority alert for missing phone number
  > - Alert for zero quantifiable metrics
  > - Clear guidance on using Google's XYZ formula to improve impact."

#### Segment 6: Conclusion (4:45 - 5:00)
- **Spoken Script:**
  > "This project demonstrates practical AI implementation, natural language processing, responsive web design, and end-to-end software engineering. All code, documentation, PPT presentation, and report files are ready for SkillOrbit submission. Thank you!"
