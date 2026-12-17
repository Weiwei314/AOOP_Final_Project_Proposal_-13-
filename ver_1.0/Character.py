import Character_data

class Character():
    
    def __init__(self, character_ID):
        self.data=character_data[character_ID]
        self.ID=character_ID
        self.level=1
            #point_per_level=10
        self.free_points=0
        self.basic_status={"max_HP":200,
                    "ATK":10,
                    "DEF":10,
                    "SPD":10,
                    "M_SPD":10}

        self.ADV_status={"self_recovery":0,
                    "EVA":0.00,
                    "ACC":0.00,
                    }

        self.P_skills=[]
        self.job="Nope"


    def level_up(self, levels):
        if levels<1:
            raise ValueError("升級 is 升級")

        self.level+=levels
        self.free_points+=levels*10

    def point_allocate(self, max_HP=0, ATK=0, DEF=0, SPD=0):
        values=(max_HP, ATK, DEF, SPD)
        if any(not isinstance(v, int) or v<0 for v in values):
            raise ValueError("請加點非負整數")
        if sum(values)>self.free_points:
            raise ValueError("能力點不足")
        
        self.basic_status["max_HP"]+=max_HP
        self.basic_status["ATK"]+=ATK
        self.basic_status["DEF"]+=DEF
        self.basic_status["SPD"]+=SPD


    def level_reset(self):
        self.level=1
        self.free_points=0
        self.basic_status={"max_HP":200,
                    "ATK":10,
                    "DEF":10,
                    "SPD":10,
                    "M_SPD":10}

    def 