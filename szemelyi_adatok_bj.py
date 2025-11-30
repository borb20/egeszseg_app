class BjEgeszsegProfil:
    def __init__(self, suly, magassag, kor, neme):
        self.suly = suly
        self.magassag = magassag
        self.kor = kor
        self.neme = neme

def bj_forma_ertek(profil, bmi, bmr, idealis_testsuly):
    return (
        "Adatok:\n"
        f" - Súly: {profil.suly} kg\n"
        f" - Magasság: {profil.magassag} cm\n"
        f" - Életkor: {profil.kor}\n"
        f" - Nem: {profil.neme}\n\n"
        "Eredmények:\n"
        f" - BMI: {bmi}\n"
        f" - BMR: {bmr} kcal/nap\n"
        f" - Idealis testsuly: {idealis_testsuly:.1f} kg\n"
    )