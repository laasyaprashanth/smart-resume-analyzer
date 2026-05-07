"""
Skills database organized by domain.
Used for skill extraction and field prediction via keyword matching.
"""

# ---------------- DOMAIN-SPECIFIC SKILLS ----------------

DATA_SCIENCE_SKILLS = [
    'python', 'r', 'sql', 'tensorflow', 'pytorch', 'keras', 'scikit-learn',
    'pandas', 'numpy', 'matplotlib', 'seaborn', 'plotly', 'tableau', 'power bi',
    'machine learning', 'deep learning', 'neural networks', 'nlp',
    'natural language processing', 'computer vision', 'data analysis',
    'data visualization', 'statistics', 'big data', 'hadoop', 'spark',
    'apache spark', 'data mining', 'predictive modeling', 'regression',
    'classification', 'clustering', 'opencv', 'jupyter', 'anaconda',
    'feature engineering', 'time series', 'reinforcement learning',
    'transformers', 'huggingface', 'mlops', 'data wrangling',
]

WEB_DEV_SKILLS = [
    'html', 'css', 'javascript', 'typescript', 'react', 'angular', 'vue',
    'node.js', 'nodejs', 'express', 'django', 'flask', 'fastapi',
    'bootstrap', 'tailwind', 'jquery', 'php', 'laravel', 'ruby on rails',
    'mongodb', 'mysql', 'postgresql', 'redis', 'graphql', 'rest api',
    'webpack', 'sass', 'less', 'next.js', 'nextjs', 'nuxt', 'svelte',
    'web sockets', 'json', 'ajax', 'responsive design', 'spring boot',
    'asp.net', 'jsp', 'servlet', 'wordpress', 'firebase',
]

ANDROID_SKILLS = [
    'android', 'kotlin', 'java', 'android studio', 'xml', 'sqlite',
    'firebase', 'gradle', 'jetpack compose', 'mvvm', 'retrofit',
    'room database', 'play store', 'material design', 'android sdk',
]

IOS_SKILLS = [
    'ios', 'swift', 'objective-c', 'xcode', 'swiftui', 'cocoa',
    'core data', 'app store', 'uikit', 'ios sdk', 'mac os',
]

UI_UX_SKILLS = [
    'ux', 'ui', 'figma', 'adobe xd', 'sketch', 'photoshop', 'illustrator',
    'invision', 'wireframes', 'wireframing', 'prototyping', 'user research',
    'user testing', 'mockups', 'design thinking', 'user experience',
    'user interface', 'usability', 'interaction design', 'visual design',
    'after effects', 'premiere pro', 'storyboard',
]

DEVOPS_SKILLS = [
    'docker', 'kubernetes', 'jenkins', 'aws', 'azure', 'gcp',
    'google cloud', 'ci/cd', 'terraform', 'ansible', 'chef', 'puppet',
    'linux', 'bash', 'shell scripting', 'git', 'github', 'gitlab',
    'devops', 'cloudformation', 'prometheus', 'grafana', 'nagios',
    'elk stack', 'cloud computing', 'serverless', 'lambda',
]

CYBERSECURITY_SKILLS = [
    'cybersecurity', 'cyber security', 'penetration testing', 'ethical hacking',
    'cryptography', 'network security', 'information security', 'kali linux',
    'metasploit', 'wireshark', 'nmap', 'burp suite', 'owasp', 'vulnerability assessment',
    'soc', 'siem', 'firewall', 'ids', 'ips', 'malware analysis',
]

# Soft skills + general
SOFT_SKILLS = [
    'leadership', 'communication', 'teamwork', 'problem-solving',
    'problem solving', 'critical thinking', 'time management',
    'project management', 'analytical', 'collaboration', 'adaptability',
    'creativity', 'public speaking', 'mentoring',
]


SKILLS_DB = {
    'Data Science': DATA_SCIENCE_SKILLS,
    'Web Development': WEB_DEV_SKILLS,
    'Android Development': ANDROID_SKILLS,
    'iOS Development': IOS_SKILLS,
    'UI/UX Design': UI_UX_SKILLS,
    'DevOps / Cloud': DEVOPS_SKILLS,
    'Cybersecurity': CYBERSECURITY_SKILLS,
}

# All skills flattened (for general extraction)
ALL_SKILLS = list({s for skills in SKILLS_DB.values() for s in skills} | set(SOFT_SKILLS))


# ---------------- COURSE RECOMMENDATIONS ----------------

COURSES = {
    'Data Science': [
        ('Machine Learning by Andrew Ng (Coursera)', 'https://www.coursera.org/learn/machine-learning'),
        ('Deep Learning Specialization (Coursera)', 'https://www.coursera.org/specializations/deep-learning'),
        ('Python for Data Science (IBM)', 'https://www.coursera.org/learn/python-for-applied-data-science-ai'),
        ('Kaggle Learn', 'https://www.kaggle.com/learn'),
        ('Fast.ai Practical Deep Learning', 'https://course.fast.ai/'),
    ],
    'Web Development': [
        ('The Web Developer Bootcamp (Udemy)', 'https://www.udemy.com/course/the-web-developer-bootcamp/'),
        ('Full Stack Open (Helsinki Univ.)', 'https://fullstackopen.com/en/'),
        ('freeCodeCamp', 'https://www.freecodecamp.org/'),
        ('The Odin Project', 'https://www.theodinproject.com/'),
        ('React Documentation', 'https://react.dev/learn'),
    ],
    'Android Development': [
        ('Android Basics with Compose (Google)', 'https://developer.android.com/courses/android-basics-compose/course'),
        ('Kotlin for Android (Coursera)', 'https://www.coursera.org/learn/kotlin-for-java-developers'),
        ('Android Dev Fundamentals', 'https://developer.android.com/courses'),
    ],
    'iOS Development': [
        ('iOS App Development with Swift (Coursera)', 'https://www.coursera.org/specializations/app-development'),
        ('100 Days of SwiftUI', 'https://www.hackingwithswift.com/100/swiftui'),
        ('Stanford CS193p', 'https://cs193p.sites.stanford.edu/'),
    ],
    'UI/UX Design': [
        ('Google UX Design Certificate (Coursera)', 'https://www.coursera.org/professional-certificates/google-ux-design'),
        ('Interaction Design Foundation', 'https://www.interaction-design.org/courses'),
        ('Figma for Beginners', 'https://www.figma.com/resources/learn-design/'),
    ],
    'DevOps / Cloud': [
        ('AWS Certified Cloud Practitioner', 'https://aws.amazon.com/certification/certified-cloud-practitioner/'),
        ('Docker Mastery (Udemy)', 'https://www.udemy.com/course/docker-mastery/'),
        ('Kubernetes for Beginners', 'https://www.udemy.com/course/learn-kubernetes/'),
    ],
    'Cybersecurity': [
        ('Cybersecurity Specialization (Coursera)', 'https://www.coursera.org/specializations/cyber-security'),
        ('TryHackMe', 'https://tryhackme.com/'),
        ('HackTheBox Academy', 'https://academy.hackthebox.com/'),
    ],
}


# ---------------- RESUME WRITING TIPS (YouTube) ----------------

RESUME_VIDEOS = [
    ('Resume Tips: 3 Steps to a Perfect Resume', 'https://www.youtube.com/watch?v=Tt08KmFfIYQ'),
    ('How to Write a Great Resume (Indeed)', 'https://www.youtube.com/watch?v=y8YH0Qbu5h4'),
    ('Resume Hacks - How to Make a Resume Better', 'https://www.youtube.com/watch?v=u4qe5h-bjUw'),
]

INTERVIEW_VIDEOS = [
    ('Top Interview Tips: Common Questions', 'https://www.youtube.com/watch?v=HG68Ymazo18'),
    ('How to Crack a Coding Interview', 'https://www.youtube.com/watch?v=6ujHZRRDhkM'),
    ('Behavioral Interview Questions', 'https://www.youtube.com/watch?v=PJKYqLP6MRE'),
]
