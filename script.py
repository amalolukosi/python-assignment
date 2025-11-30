import json
with open ('practice.json', 'r') as file:
    python_dict = json.load(file)
    print (python_dict)

    owner= python_dict['meta']['owner']
    owner_name = owner['name']
    owner_email = owner['contacts']['email']
    owner_phones = owner['contacts']['phones']

    print("Owner's Name:" , owner_name)
    print("Owner's Email:" , owner_email)
    print("Owner's Phone Numbers" ,",".join(owner_phones))