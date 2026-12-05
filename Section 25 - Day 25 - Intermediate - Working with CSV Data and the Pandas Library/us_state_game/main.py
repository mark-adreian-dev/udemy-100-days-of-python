import pandas
from turtle import Screen, Turtle
from state_marker import StateMarker

state_input = Turtle()
screen = Screen()
screen.setup(width=725, height=491)
screen.bgpic("./blank_states_img.gif")

states_data = pandas.read_csv("./50_states.csv")
state_names = states_data["state"].to_list()

is_guessing = True

marker = StateMarker()
guessed_state = 0
def ask_for_input():
    global guessed_state

    guess = screen.textinput(
        title="Guess a State",
        prompt=f"Answered: {guessed_state}/{len(state_names)}"
    )

    if guess is None:
        return None
    
    state = states_data[states_data.state == guess].values.tolist()
    if guessed_state == len(state_names):
        return None
    elif len(state) > 0:
        state_data = state[0]
        marker.mark_state(state_name=state_data[0], x=state_data[1], y=state_data[2])
        guessed_state += 1
        ask_for_input()
    else:
        ask_for_input()

    

    

def us_state_game():
    global normalized_states_list, is_guessing
  

    while is_guessing:
        input = ask_for_input()
        if input == None:
            is_guessing = False

    
us_state_game()
screen.exitonclick()