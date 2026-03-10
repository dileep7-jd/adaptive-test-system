from algorithm import update_ability

ability = 0.5
difficulty = 0.4
correct = True

new_ability = update_ability(ability, difficulty, correct)

print("New Ability Score:", new_ability)