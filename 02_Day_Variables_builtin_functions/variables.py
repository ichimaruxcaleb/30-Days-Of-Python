
# Variables in Python

first_name = 'Jin'
last_name = 'Long'
country = 'China'
city = 'Shanghai'
age = 31
is_married = False
skills = ['HTML', 'CSS', 'JavaScript', 'TypeScriptr', 'React', 'Vue', 'Nodejs', 'Python']

example_person_info = {
    'firstname': first_name,
    'lastname': last_name,
    'country': country,
    'city': city,
    age: age,
    '结婚': is_married
}

# Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)

# Declaring multiple variables in one line

first_name, last_name, country, age, is_married = 'Asabeneh', 'Yetayeh', 'Helsink', 250, True

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)
