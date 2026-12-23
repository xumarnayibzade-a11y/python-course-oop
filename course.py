class Student:
    # Telebenin melumatlari
    def __init__(self, id, ad):
        self.id = id
        self.ad = ad


class Course:
    # Kurs ve telebe siyahisi
    def __init__(self, kod, ad, maksimum_yer):
        self.kod = kod
        self.ad = ad
        self.maksimum_yer = maksimum_yer
        self.telebeler = []

    # Bos yer varmi?
    def yer_var(self):
        return len(self.telebeler) < self.maksimum_yer

    # Telebe artiq qeydiyyatdadir?
    def telebe_var(self, telebe):
        return telebe in self.telebeler

    # Qeydiyyat metodu
    def telebe_elave_et(self, telebe):
        if self.telebe_var(telebe):
            print(f"Tekrar qeydiyyat: {telebe.ad}")
            return False
        if not self.yer_var():
            print(f"Kurs doludur: {self.ad}")
            return False
        self.telebeler.append(telebe)
        print(f"{telebe.ad} {self.ad} kursuna qeydiyyatdan kecdi")
        return True


# Esas proqram
telebe_a = Student(1, "Eli")
telebe_b = Student(2, "Leyla")
telebe_c = Student(3, "Murad")

python_kursu = Course("PY101", "Python proqramlasdirma", 2)

print(python_kursu.telebe_elave_et(telebe_a))
print(python_kursu.telebe_elave_et(telebe_a))
print(python_kursu.telebe_elave_et(telebe_b))
print(python_kursu.telebe_elave_et(telebe_c))
