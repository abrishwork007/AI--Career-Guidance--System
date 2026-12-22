class SkillAssessment:
    def __init__(self, skills, interests):
        self.skills = skills
        self.interests = interests

    def to_text(self):
        return " ".join(self.skills + self.interests)

    def skill_count(self):
        return len(self.skills)
