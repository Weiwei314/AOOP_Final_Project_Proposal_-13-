import operator
from Character_library import character_library
from Passive_skill_library import passive_skill_library

class Character():
    operator_set={
            "==":operator.eq,
            "!=":operator.ne,
            "<=":operator.le,
            ">=":operator.ge,
            ">":operator.gt,
            "<":operator.lt
        }    
    
    def __init__(self, character_ID):
        self.data=character_library[character_ID]
        self.ID=character_ID
        self.level=1
            #point_per_level=10
        self.free_points=0
        self.basic_status={"max_HP":200,
                    "ATK":10,
                    "DEF":10,
                    "SPD":10,
                    "M_SPD":10,
                    "max_HP_%":100,
                    "ATK_%":100,
                    "DEF_%":100,
                    "SPD_%":100,
                    "self_recovery":0,
                    "EVA":0.00,
                    "ACC":0.00,}

        self.final_status={"max_HP":(self.basic_status["max_HP"]*self.basic_status["max_HP_%"]//100),
                    "ATK":(self.basic_status["ATK"]*self.basic_status["ATK_%"]//100),
                    "DEF":(self.basic_status["DEF"]*self.basic_status["DEF_%"]//100),
                    "SPD":(self.basic_status["SPD"]*self.basic_status["SPD_%"]//100),
                    "M_SPD":(self.basic_status["M_SPD"]),
                    "EVA":(self.basic_status["EVA"]),
                    "ACC":(self.basic_status["ACC"]),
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
        
        self.basic_status["max_HP"]+=max_HP*10
        self.basic_status["ATK"]+=ATK
        self.basic_status["DEF"]+=DEF
        self.basic_status["SPD"]+=SPD

    @property
    def level_reset(self):
        self.level=1
        self.free_points=0
        self.basic_status={"max_HP":200,
                    "ATK":10,
                    "DEF":10,
                    "SPD":10,
                    "M_SPD":10}

    def passive_skill_equip(self, skill_ID):
            if skill_ID not in passive_skill_library:
                raise ValueError("技能不存在")
            if skill_ID in self.P_skills:
                raise ValueError("技能已裝備")

            self.P_skills.append(skill_ID)
            P_S_data=passive_skill_library[skill_ID]
            P_S_name=P_S_data["name"]
            P_S_condition=P_S_data["condition"]
            P_S_effect=P_S_data["effect"]


            
    
#" = ", str(), '/n'
    @property   
    def test_get_all_Status(self):
        print("self.ID = ", str(self.ID), '/n'
              "self.level = ", str(self.level), '/n'
              "self.free_points = ", str(self.free_points), '/n'
              "max_HP = ", str(self.basic_status["max_HP"]), '/n'
              "ATK = ", str(self.basic_status["ATK"]), '/n'
              "DEF = ", str(self.basic_status["DEF"]), '/n'
              "SPD = ", str(self.basic_status["SPD"]), '/n'
              )