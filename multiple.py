class Father:
    def skills_father(self):
        print("Father's skills: driving")

class Mother:
    def skills_mother(self):
        print("Mother's skills: cooking")

class child(Father, Mother):
    def skills_child(self):
        print("child's skills: coding")

c = child()
c.skills_father()
c.skills_mother()
c.skills_child()