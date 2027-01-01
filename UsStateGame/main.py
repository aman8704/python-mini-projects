import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("US State Game")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pd.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_states = []

while len(guessed_states) < 50:
    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/50 States Correct",
        prompt="What's another state name? (Type 'exit' to quit)"
    )

    # Handle cancel
    if answer_state is None:
        break

    answer_state = answer_state.title()

    # EXIT condition
    if answer_state == "Exit":
        break

    if answer_state in all_states and answer_state not in guessed_states:
        guessed_states.append(answer_state)

        t = turtle.Turtle()
        t.hideturtle()
        t.penup()

        state_data = data[data.state == answer_state]
        x = int(state_data.x.iloc[0])
        y = int(state_data.y.iloc[0])

        t.goto(x, y)
        t.write(answer_state)

# -------- AFTER GAME ENDS -------- #

# Find missed states
missed_states = [state for state in all_states if state not in guessed_states]

# Save missed states to CSV
missed_df = pd.DataFrame(missed_states, columns=["State"])
missed_df.to_csv("states_to_learn.csv", index=False)

print("\nGame Over!")
print(f"You missed {len(missed_states)} states:\n")

for state in missed_states:
    print(state)

