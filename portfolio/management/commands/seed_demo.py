"""
Populate the database with portfolio content.

Usage:
    python manage.py seed_demo

Safe to re-run: clears existing collection rows first.
"""

from django.core.management.base import BaseCommand

from portfolio.models import (
    SiteSetting, SEO, Profile, HeroKeyword, TypedRole, Statistic, AboutCard,
    SkillCategory, Skill, Experience, ExperienceHighlight, Project,
    ProjectFeature, Achievement, Certification, Education,
)


class Command(BaseCommand):
    help = "Seed portfolio with resume data"

    def handle(self, *args, **opts):

        SiteSetting.load()

        SEO.objects.update_or_create(
            defaults=dict(
                meta_title="Sangeetha Swaminathan — Software Developer",
                meta_description="Frontend Developer specializing in React.js, JavaScript, Tailwind CSS, responsive web applications, REST API integration, and modern UI development.",
                keywords="React.js, Tailwind CSS, JavaScript, React Router, Redux Toolkit, REST API Integration, Responsive Web Design, Vite",
            )
        )

        Profile.objects.update_or_create(
            defaults=dict(
                name="Sangeetha Swaminathan",
                designation="Software Developer",
                tagline="Building responsive, scalable, and user-friendly web applications with React.js and modern frontend technologies.",
                bio="Experienced Frontend Developer skilled in building responsive and user-friendly web applications using React.js, JavaScript, HTML, and Tailwind CSS.",
                bio_secondary="Proficient in developing reusable components, integrating REST APIs, managing application state, and implementing modern UI/UX designs. Passionate about creating seamless user experiences and scalable frontend architectures.",
                location="Velachery, Chennai, India",
                work_status="Open to Work",
                email="sangeethaswaminathan0230@gmail.com",
                phone="+91 90878 90690",
                linkedin_url="#",
                github_url="#",
            )
        )

        # Reset collections
        for M in (
            HeroKeyword,
            TypedRole,
            Statistic,
            AboutCard,
            SkillCategory,
            Experience,
            Project,
            Achievement,
            Certification,
            Education,
        ):
            (
                M.all_objects.all().hard_delete()
                if hasattr(M.all_objects.all(), "hard_delete")
                else M.all_objects.all().delete()
            )

        # Hero Keywords
        kws = [
            ("React.js", "fa-brands fa-react"),
            ("JavaScript", "fa-brands fa-js"),
            ("Tailwind CSS", "fa-solid fa-wind"),
            ("REST API", "fa-solid fa-code"),
            ("Redux Toolkit", "fa-solid fa-layer-group"),
            ("React Router", "fa-solid fa-route"),
            ("Vite", "fa-solid fa-bolt"),
            ("Responsive UI", "fa-solid fa-mobile-screen"),
        ]

        for i, (text, icon) in enumerate(kws):
            HeroKeyword.objects.create(
                text=text,
                icon=icon,
                order=i
            )

        # Typed Roles
        roles = [
            "Frontend Developer",
            "React Developer",
            "UI Developer",
            "Web Application Developer",
            "Software Developer",
        ]

        for i, role in enumerate(roles):
            TypedRole.objects.create(
                text=role,
                order=i
            )

        # Statistics
        stats = [
            ("1+", "", "Years Experience"),
            ("3+", "", "Major Projects"),
            ("10+", "", "Technologies Used"),
        ]

        for i, (value, suffix, label) in enumerate(stats):
            Statistic.objects.create(
                value=value,
                suffix=suffix,
                label=label,
                order=i
            )

        # About Cards
        cards = [
            (
                "React Development",
                "Building scalable and reusable React applications",
                "fa-brands fa-react",
            ),
            (
                "Responsive Design",
                "Creating seamless experiences across desktop and mobile devices",
                "fa-solid fa-mobile-screen",
            ),
            (
                "REST API Integration",
                "Integrating frontend applications with backend services",
                "fa-solid fa-plug",
            ),
            (
                "UI Performance",
                "Optimizing applications for speed, accessibility and usability",
                "fa-solid fa-gauge-high",
            ),
        ]

        for i, (title, description, icon) in enumerate(cards):
            AboutCard.objects.create(
                title=title,
                description=description,
                icon=icon,
                order=i,
            )

        # Skills
        skills = {
            ("Frontend", "fa-brands fa-react"): [
                "React.js",
                "JavaScript (ES6+)",
                "HTML5",
                "CSS3",
                "Tailwind CSS",
            ],

            ("React Ecosystem", "fa-solid fa-layer-group"): [
                "React Router",
                "Redux Toolkit",
                "Axios",
                "Vite",
            ],

            ("Backend Exposure", "fa-solid fa-server"): [
                "Python",
                "Django",
                "REST API Integration",
            ],

            ("Database", "fa-solid fa-database"): [
                "MongoDB",
            ],

            ("Tools", "fa-solid fa-gears"): [
                "Git",
                "GitHub",
                "Postman",
                "VS Code",
            ],

            ("Operating Systems", "fa-solid fa-desktop"): [
                "UNIX/Linux",
                "Windows",
            ],
        }

        for ci, ((name, icon), items) in enumerate(skills.items()):
            category = SkillCategory.objects.create(
                name=name,
                icon=icon,
                order=ci,
            )

            for si, item in enumerate(items):
                Skill.objects.create(
                    category=category,
                    name=item,
                    order=si,
                )

        # Experience
        exp = Experience.objects.create(
            company="Emayam Technologies Pvt Ltd",
            company_initials="ET",
            role="Software Developer",
            duration="April 2025 – Present",
            is_current=True,
            technologies="React.js, JavaScript, Tailwind CSS, REST APIs, Git",
        )

        highlights = [
            "Developed and maintained responsive web applications using React.js and Tailwind CSS",
            "Integrated RESTful APIs with frontend applications",
            "Designed scalable and reusable frontend architectures",
            "Optimized application performance across devices and browsers",
            "Collaborated with backend developers to deliver dynamic user experiences",
        ]

        for i, text in enumerate(highlights):
            ExperienceHighlight.objects.create(
                experience=exp,
                text=text,
                order=i,
            )

        # Project 1 - FOCULT
        focult = Project.objects.create(
            title="FOCULT",
            category_label="Employee Monitoring Platform",
            description="Employee monitoring and workforce management platform that helps organizations track employee activities, manage projects and tasks, monitor productivity, and ensure workplace compliance.",
            technologies="React.js, Tailwind CSS, Django, REST API, Git, Postman",
            github_url="#",
            live_url="#",
            order=0,
        )

        focult_features = [
            "Employee Monitoring Dashboard",
            "Project Tracking",
            "Task Management",
            "Productivity Analysis",
            "Responsive UI Design",
            "REST API Integration",
        ]

        for i, feature in enumerate(focult_features):
            ProjectFeature.objects.create(
                project=focult,
                text=feature,
                order=i,
            )

        # Project 2 - NEXTLIF
        nextlif = Project.objects.create(
            title="NEXTLIF",
            category_label="Real Estate Platform",
            description="Real estate platform that enables users to search, explore, and manage property listings for buying and selling land and properties.",
            technologies="React.js, Tailwind CSS, Django, REST API, Git, Postman",
            github_url="#",
            live_url="#",
            order=1,
        )

        nextlif_features = [
            "Property Search",
            "Advanced Filtering",
            "Property Listings",
            "Role-Based Access",
            "REST API Integration",
        ]

        for i, feature in enumerate(nextlif_features):
            ProjectFeature.objects.create(
                project=nextlif,
                text=feature,
                order=i,
            )

        # Project 3 - FLEXLIV
        flexliv = Project.objects.create(
            title="FLEXLIV",
            category_label="Property & Workspace Rental Platform",
            description="Platform providing co-living, co-working and virtual office space booking solutions.",
            technologies="React.js, Tailwind CSS, Django, REST API, Git, Postman",
            github_url="#",
            live_url="#",
            order=2,
        )

        flexliv_features = [
            "Co-Living Booking",
            "Co-Working Spaces",
            "Virtual Office Management",
            "Availability Tracking",
            "Responsive UI",
            "Reusable Components",
        ]

        for i, feature in enumerate(flexliv_features):
            ProjectFeature.objects.create(
                project=flexliv,
                text=feature,
                order=i,
            )

        # Achievements
        Achievement.objects.create(
            title="Frontend Application Development",
            date_label="2025",
            description="Successfully delivered multiple enterprise web applications using React.js and Tailwind CSS.",
            icon="fa-solid fa-trophy",
            color="#fcd34d",
            order=0,
        )

        # Certifications
        Certification.objects.create(
            title="MERN Stack Developer Intern",
            organization="Besant Technologies, Chennai",
            order=0,
        )

        # Education
        Education.objects.create(
            institution="Indian Institute of Handloom Technology",
            institution_initials="IIHT",
            degree="B.Tech – Handloom and Textile Technology",
            cgpa="8.6",
            year="2020 – 2024",
            order=0,
        )

        Education.objects.create(
            institution="S.E.T. VidhyaDevi Matric Higher Secondary School",
            institution_initials="SET",
            degree="Higher Secondary Certificate (HSC)",
            cgpa="80.6%",
            year="2019 – 2020",
            order=1,
        )

        Education.objects.create(
            institution="Arunodhaya Higher Secondary School",
            institution_initials="AHS",
            degree="Secondary School Leaving Certificate (SSLC)",
            cgpa="92.6%",
            year="2017 – 2018",
            order=2,
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Portfolio content seeded successfully."
            )
        )