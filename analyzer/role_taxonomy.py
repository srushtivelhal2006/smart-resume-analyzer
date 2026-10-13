"""
Role Taxonomy and Industry Benchmark Keywords for Smart Resume Analyzer.
Covers core skills, tools, frameworks, certifications, and expected competencies.
"""

ROLE_TAXONOMY = {
    "data_analyst": {
        "title": "Data Analyst",
        "description": "Analyzes complex datasets to identify trends, create visualizations, and drive business decisions.",
        "core_skills": [
            "sql", "python", "r", "statistics", "data analysis", "data visualization",
            "business intelligence", "etl", "data cleaning", "exploratory data analysis",
            "a/b testing", "predictive modeling", "data warehousing", "metrics reporting"
        ],
        "tools_frameworks": [
            "tableau", "power bi", "excel", "pandas", "numpy", "matplotlib", "seaborn",
            "postgresql", "mysql", "snowflake", "bigquery", "google sheets", "dbt", "jupyter"
        ],
        "soft_skills": [
            "critical thinking", "problem solving", "stakeholder communication",
            "data storytelling", "business acumen", "attention to detail", "collaboration"
        ],
        "recommended_certifications": [
            "Google Data Analytics Professional Certificate",
            "Microsoft Certified: Power BI Data Analyst Associate (PL-300)",
            "Tableau Desktop Specialist",
            "AWS Certified Data Analytics - Specialty"
        ],
        "domain_action_verbs": [
            "analyzed", "extracted", "visualized", "synthesized", "modeled",
            "forecasted", "queried", "automated", "transformed", "evaluated"
        ]
    },
    "web_developer": {
        "title": "Web / Full Stack Developer",
        "description": "Designs, develops, tests, and maintains responsive front-end and back-end web applications.",
        "core_skills": [
            "javascript", "typescript", "html5", "css3", "react", "node.js",
            "rest api", "backend development", "frontend development", "responsive design",
            "state management", "database design", "api integration", "web security"
        ],
        "tools_frameworks": [
            "react.js", "next.js", "vue.js", "angular", "express.js", "flask", "django",
            "mongodb", "postgresql", "mysql", "tailwind css", "bootstrap", "git", "github",
            "docker", "postman", "webpack", "vite", "redis"
        ],
        "soft_skills": [
            "agile methodology", "cross-functional collaboration", "code review",
            "debugging", "system troubleshooting", "technical documentation"
        ],
        "recommended_certifications": [
            "Meta Front-End / Back-End Developer Professional Certificate",
            "AWS Certified Developer - Associate",
            "freeCodeCamp Full Stack Certification"
        ],
        "domain_action_verbs": [
            "architected", "developed", "engineered", "built", "implemented",
            "refactored", "integrated", "optimized", "deployed", "scaled"
        ]
    },
    "ai_engineer": {
        "title": "AI / Machine Learning Engineer",
        "description": "Designs, trains, deploys, and monitors machine learning models and intelligent data systems.",
        "core_skills": [
            "python", "machine learning", "deep learning", "natural language processing",
            "nlp", "computer vision", "feature engineering", "model evaluation",
            "data preprocessing", "supervised learning", "unsupervised learning",
            "neural networks", "mlops", "hyperparameter tuning", "reinforcement learning"
        ],
        "tools_frameworks": [
            "pytorch", "tensorflow", "keras", "scikit-learn", "huggingface", "transformers",
            "opencv", "spacy", "nltk", "pandas", "numpy", "mlflow", "wandb", "docker",
            "fastapi", "flask", "cuda", "onnx", "langchain"
        ],
        "soft_skills": [
            "research capability", "algorithm design", "mathematical reasoning",
            "peer review", "innovation", "problem decomposition"
        ],
        "recommended_certifications": [
            "DeepLearning.AI Machine Learning Specialization",
            "TensorFlow Developer Certificate",
            "AWS Certified Machine Learning - Specialty",
            "Google Professional Machine Learning Engineer"
        ],
        "domain_action_verbs": [
            "trained", "fine-tuned", "evaluated", "deployed", "engineered",
            "optimized", "benchmarked", "experimented", "validated", "formulated"
        ]
    },
    "cloud_engineer": {
        "title": "Cloud / DevOps Engineer",
        "description": "Builds and manages scalable cloud infrastructure, CI/CD pipelines, and automated cloud deployments.",
        "core_skills": [
            "cloud computing", "infrastructure as code", "ci/cd", "containerization",
            "orchestration", "networking", "cloud security", "monitoring & logging",
            "microservices", "automation", "disaster recovery", "linux administration"
        ],
        "tools_frameworks": [
            "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ansible",
            "jenkins", "github actions", "gitlab ci", "linux", "bash", "python",
            "prometheus", "grafana", "helm", "nginx", "cloudformation"
        ],
        "soft_skills": [
            "incident response", "reliability engineering", "scalability planning",
            "cross-team communication", "continuous improvement"
        ],
        "recommended_certifications": [
            "AWS Certified Solutions Architect - Associate",
            "Certified Kubernetes Administrator (CKA)",
            "Microsoft Certified: Azure Administrator Associate (AZ-104)",
            "Google Associate Cloud Engineer"
        ],
        "domain_action_verbs": [
            "provisioned", "orchestrated", "automated", "containerized", "migrated",
            "monitored", "hardened", "configured", "streamlined", "scaled"
        ]
    },
    "software_engineer": {
        "title": "Software Engineer",
        "description": "Applies software engineering principles to build robust, scalable, and maintainable software systems.",
        "core_skills": [
            "data structures", "algorithms", "object-oriented programming", "system design",
            "software testing", "debugging", "version control", "database management",
            "api design", "design patterns", "concurrency", "code optimization"
        ],
        "tools_frameworks": [
            "python", "java", "c++", "c#", "go", "sql", "git", "github", "docker",
            "junit", "pytest", "jira", "linux", "postgresql", "redis", "ci/cd"
        ],
        "soft_skills": [
            "teamwork", "agile / scrum", "problem solving", "code quality",
            "mentorship", "adaptability", "clear communication"
        ],
        "recommended_certifications": [
            "Oracle Certified Professional: Java SE Developer",
            "AWS Certified Developer - Associate",
            "Professional Scrum Developer (PSD)"
        ],
        "domain_action_verbs": [
            "engineered", "architected", "developed", "spearheaded", "refactored",
            "optimized", "implemented", "resolved", "maintained", "designed"
        ]
    },
    "cybersecurity": {
        "title": "Cybersecurity Analyst",
        "description": "Protects networks, computer systems, and digital assets from security breaches, malware, and attacks.",
        "core_skills": [
            "network security", "vulnerability assessment", "penetration testing",
            "incident response", "threat intelligence", "risk management", "siem",
            "cryptography", "firewalls", "identity & access management", "compliance"
        ],
        "tools_frameworks": [
            "wireshark", "nmap", "metasploit", "splunk", "burp suite", "linux",
            "python", "bash", "nessus", "snort", "kali linux", "powershell"
        ],
        "soft_skills": [
            "analytical mindset", "calm under pressure", "ethical conduct",
            "forensic curiosity", "detailed reporting"
        ],
        "recommended_certifications": [
            "CompTIA Security+",
            "Certified Ethical Hacker (CEH)",
            "CompTIA CySA+",
            "CISSP (Certified Information Systems Security Professional)"
        ],
        "domain_action_verbs": [
            "secured", "mitigated", "audited", "detected", "investigated",
            "remediated", "hardened", "monitored", "prevented", "analyzed"
        ]
    }
}

# Universal Action Verbs for Resume Scoring
POWER_ACTION_VERBS = {
    "achieved", "acquired", "administered", "advised", "analyzed", "architected",
    "authored", "automated", "benchmarked", "budgeted", "built", "centralized",
    "championed", "collaborated", "compiled", "composed", "conducted", "configured",
    "consolidated", "constructed", "coordinated", "created", "decreased", "delivered",
    "deployed", "designed", "developed", "devised", "directed", "documented",
    "engineered", "enhanced", "established", "evaluated", "executed", "expanded",
    "expedited", "fabricated", "facilitated", "forecasted", "formulated", "founded",
    "generated", "governed", "guided", "halted", "headed", "identified", "implemented",
    "improved", "increased", "initiated", "innovated", "inspected", "installed",
    "instituted", "integrated", "introduced", "invented", "investigated", "launched",
    "led", "leveraged", "managed", "maximized", "mentored", "migrated", "minimized",
    "modeled", "modernized", "monitored", "negotiated", "operated", "optimized",
    "orchestrated", "organized", "overhauled", "oversaw", "pioneered", "planned",
    "predicted", "prevented", "produced", "programmed", "promoted", "proposed",
    "published", "re-engineered", "reconciled", "recruited", "redesigned", "reduced",
    "refactored", "refined", "remodeled", "reorganized", "repaired", "replaced",
    "researched", "resolved", "restructured", "revamped", "reviewed", "revitalized",
    "saved", "scaled", "scheduled", "screened", "secured", "selected", "shaped",
    "simplified", "solved", "spearheaded", "standardized", "streamlined", "strengthened",
    "structured", "succeeded", "supervised", "synthesized", "systematized", "tested",
    "tracked", "trained", "transformed", "transitioned", "translated", "troubleshot",
    "unified", "upgraded", "utilized", "validated", "visualized", "won"
}

# Common Resume Section Headers
STANDARD_SECTIONS = {
    "contact": ["contact", "contact information", "personal details", "reach me at"],
    "summary": ["summary", "professional summary", "profile", "objective", "about me", "career objective"],
    "experience": ["experience", "work experience", "professional experience", "employment history", "work history", "internship", "internships"],
    "education": ["education", "academic background", "academic qualifications", "academics", "educational details"],
    "skills": ["skills", "technical skills", "core competencies", "key skills", "technologies", "proficiencies", "areas of expertise"],
    "projects": ["projects", "personal projects", "academic projects", "key projects", "notable projects", "technical projects"],
    "certifications": ["certifications", "certificates", "licenses", "credentials", "courses", "achievements", "awards", "honors"]
}
