contacts = {
    'number': 4,
    'students':
        [
            {'name':'Sarah Holderness','email':'sarah@example.com'},
            {'name':'Harry Potter','email':'harry@example.com'},
            {'name':'Hermione Granger','email':'hermione@exmaple.com'},
            {'name':'Ron Weasley','email':'ron@example.com'}
        ]
}

print("students emails")
for student in contacts['students']:
    print(student['email'])