class Unealta:
    nume = "unealta"
    def __init__(self, tinta):
        self.tinta = tinta
    def ruleaza(self):
        # TODO: ridica NotImplementedError cu mesajul
        # "fiecare unealta isi scrie ruleaza()"
        raise NotImplementedError("fiecare unealta isi scrie ruleaza()")

    def __str__(self):
        return f"<{self.nume} pe {self.tinta}>"