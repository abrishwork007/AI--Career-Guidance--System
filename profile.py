class UserProfile:
    def __init__(self, name, education, field):
        self._name = name
        self._education = education
        self._field = field

    @property
    def name(self):
        return self._name

    def to_dict(self):
        return {
            "Name": self._name,
            "Education": self._education,
            "Field": self._field
        }


class StudentProfile(UserProfile):
    def __init__(self, name, education, field, experience, skills, interests):
        super().__init__(name, education, field)
        self.experience = experience
        self.skills = skills
        self.interests = interests

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "Experience": self.experience,
            "Skills": ", ".join(self.skills),
            "Interests": ", ".join(self.interests)
        })
        return data

    def to_text(self):
        return " ".join([
            self._education, self._field, self.experience,
            " ".join(self.skills), " ".join(self.interests)
        ])
