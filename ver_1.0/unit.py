class Unit:
    def __init__(self, name, element, HP, ATK, DEF, SPD):
        self.name=name
        self.element = element
        self.HP = HP
        self.ATK = ATK
        self.DEF = DEF
        self.SPD = SPD

    @property
    def is_alive(self):
        return self.HP>0

    def HP_change(self, amount):
        self.HP += amount
    