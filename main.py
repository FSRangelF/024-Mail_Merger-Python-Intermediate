PLACEHOLDER = "[name]"

with open("./Input/Names/invited_names.txt") as invitation_list:
   names = invitation_list.readlines() 

with open("./Input/Letters/starting_letter.txt") as modelo:
    content = modelo.read()

for name in names:
    corrected_name = name.strip()
    letter_text =  content.replace(f"{PLACEHOLDER}", f"{corrected_name}")
    with open(f"./Output/ReadyToSend/letter_to_{corrected_name}.docx", mode='w') as letter:
        letter.write(letter_text)