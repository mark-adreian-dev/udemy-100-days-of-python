print(r"""
  _______          ______      __           __      __            
 /_  __(_)___     / ____/___ _/ /______  __/ /___ _/ /_____  _____
  / / / / __ \   / /   / __ `/ / ___/ / / / / __ `/ __/ __ \/ ___/
 / / / / /_/ /  / /___/ /_/ / / /__/ /_/ / / /_/ / /_/ /_/ / /    
/_/ /_/ .___/   \____/\__,_/_/\___/\__,_/_/\__,_/\__/\____/_/     
     /_/                                                          
""")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
balance = (bill / people) * ((tip + 100) / 100)
print(f"Each person should pay: ${balance}")

