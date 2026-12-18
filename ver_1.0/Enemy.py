from Enemy_data import enemy_data

class Enemy():
    def __init__(self, enemy_ID):
        self.data=enemy_data[enemy_ID]
        self.ID=enemy_ID

