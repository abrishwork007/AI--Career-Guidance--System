class CourseRecommender:
    COURSE_MAP = {
        "Data Scientist": [
            "Python for Data Science",
            "Statistics and Data Analysis",
            "Machine Learning Fundamentals"
        ],
        "AI Engineer": [
            "Python Programming",
            "Machine Learning",
            "Deep Learning Fundamentals"
        ],
        "Software Developer": [
            "Object-Oriented Programming",
            "Data Structures and Algorithms",
            "Web Development Fundamentals"
        ],
        "Cybersecurity Analyst": [
            "Computer Networks",
            "Linux Fundamentals",
            "Introduction to Cybersecurity"
        ],
        "UI/UX Designer": [
            "Design Principles",
            "Figma for Beginners",
            "User Research Fundamentals"
        ],
        "Business Analyst": [
            "Excel for Data Analysis",
            "Business Communication",
            "SQL Fundamentals"
        ]
    }

    def get_courses(self, career):
        return self.COURSE_MAP.get(career, [
            "Communication Skills",
            "Problem Solving",
            "Professional Development"
        ])
