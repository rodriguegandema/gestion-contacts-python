#Coding: UTF-8

# contacts : add, save, modify and delete your contacts from your CLI

import json
import os


def add_contact(name, number, info):
	return {'name': name, 'number': number, 'info': info}


def contacts():
	
	if os.path.exists('data.json'):
		with open('data.json', 'r') as book:
			contacts = json.load(book)
	else:
		contacts = []
	
	while True:
		
		try:
			user_choice = int(input('\n1. Add a new contact ; 2. View my contacts ; 3. Delete ; 4. Quit\n>>> '))
			
			match user_choice:
				
				case 1:
						
					print('\n-- New contact\n')
						
					name = input('>>> Enter a name: ').strip()
					number = input('>>> Enter a number: ').strip()
					info = input('>>> Add more information here: ').strip()
						
					contacts.append(add_contact(name, number, info))
					
					print('\n### success!')
					
					with open('data.json', 'w') as file:
						json.dump(contacts, file, indent=4)
					
				case 2:
					
					if len(contacts) > 0:
						for index, contact in enumerate(contacts):
							print(f'\n{index} - {contact['name']} : {contact['number']} ({contact['info']})')
					else:
						print('\n-- empty()')
					
				case 3:
					
					while len(contacts) > 0:
						for index, contact in enumerate(contacts):
							print(f'\n{index} - {contact['name']} : {contact['number']}')
						
						delete_contact = input("\nWrite : 'clear' to clean your contacts /or\nEnter the index behind each contact to delete it\n>>> ").strip()
						
						if delete_contact.lower()  == 'clear': 
							contacts.clear()
								
							with open('data.json', 'w') as file:
								json.dump(contacts, file, indent=4)
							break
						
						elif delete_contact.isdigit():
							delete_contact = int(delete_contact)
							try:
								contacts.pop(delete_contact)
								
								with open('data.json', 'w') as file:
									json.dump(contacts, file, indent=4)
								break
								
							except IndexError:
								print('\n-- mistake: your index is not here!')
							
						else:
							print("\n-- incorrect choice! try again...")
								
					else:
						print('\n-- empty()')
				
				case 4:
					print('\n-- See you soon!')
					break
				
				case _: print('\n-- error: choice between 1, 2, 3 and 4\n')
			
		except ValueError:
			print('\n-- error: write a number from 1 to 4!\n')
			
	
if __name__ == '__main__':
	contacts()
