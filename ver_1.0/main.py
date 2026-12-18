from Character import Character
from Enemy import Enemy

Hero_1=Character("The_Chosen_One")
Hero_1.test_get_all_Status

Hero_1.level_up(20)
Hero_1.test_get_all_Status

Hero_1.point_allocate(10, 20, 10, 50)
Hero_1.test_get_all_Status

Hero_1.level_reset
Hero_1.test_get_all_Status

