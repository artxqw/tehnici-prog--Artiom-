import hashlib
from arsenal.unelte.baza import Unealta
class Amprenta(Unealta):
    nume = "amprenta"
    def ruleaza(self):
        # TODO: sha256 al self.tinta.encode(), hexdigest, primele 12 caractere
        return hashlib.sha256(self.tinta.encode()).hexdigest()[:12]

if __name__ == "__main__":
    print(Amprenta("example.com").ruleaza())
    print(Amprenta("example.com")) # __str__ mostenit