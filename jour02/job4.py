class Student:
    def __init__(self, nom, prenom, numero):
        self.__nom = nom
        self.__prenom = prenom
        self.__numero = numero
        self.__credits = 0
        self.__level = self.__studentEval()

    def add_credits(self, credits):
        if credits > 0:
            self.__credits += credits
            self.__level = self.__studentEval()
        else:
            print("Erreur : crédits invalides")

    def __studentEval(self):
        if self.__credits >= 90:
            return "Excellent"
        elif self.__credits >= 80:
            return "Très bien"
        elif self.__credits >= 70:
            return "Bien"
        elif self.__credits >= 60:
            return "Passable"
        else:
            return "Insuffisant"

    def studentInfo(self):
        print(
            f"Nom : {self.__nom}\n"
            f"Prénom : {self.__prenom}\n"
            f"ID : {self.__numero}\n"
            f"Niveau : {self.__level}"
        )

student = Student("Doe", "John", 145)
student.add_credits(30)
student.add_credits(25)
student.add_credits(40)
print("le nombre de credit de John Doe est",student._Student__credits)
student.studentInfo()
