#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

def get_letter_template(): 
    with open("./Input/Letters/starting_letter.txt") as letter_template_file:
        return letter_template_file.read()

def get_invited_names():
    with open("./Input/Names/invited_names.txt") as invited_names_file:
        return invited_names_file.readlines()

def create_invitations():
    letter_template = get_letter_template()
    invited_names = get_invited_names()

    for name in invited_names:
        normalized_name = name.strip("\n")
        with open(f"./Output/ReadyToSend/letter_for_{normalized_name}.txt", mode="w") as file:
            letter = letter_template.replace("[name]", normalized_name)
            file.write(letter)

create_invitations()



