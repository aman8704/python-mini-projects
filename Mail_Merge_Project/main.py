# Udemy day-24 , Lec-187
#TODO: Create a letter using starting_letter.txt
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
#Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
#Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp


PLACEHOLDER = "[name]"

# Read names
with open("./Input/Names/invited_names.txt") as name_file:
    names = name_file.readlines()

# Read letter template as STRING
with open("./Input/Letters/starting_letter.txt") as letter_file:
    letter_content = letter_file.read()

    # Create personalized letters
    for name in names:
        clean_name = name.strip()
        new_letter = letter_content.replace(PLACEHOLDER, clean_name)
        # print(new_letter)

        # all letters files are created in ReadyToSend with different names
        with open(f"./Output/ReadyToSend/letter_for_{clean_name}.docx", mode="w") as completed_letter:
            completed_letter.write(new_letter)

