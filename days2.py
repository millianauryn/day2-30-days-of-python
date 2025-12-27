first_name = 'maxi'
last_name = 'winoto'
full_name = 'maxi winoto'
country = 'indonesia'
city = 'banjarmasin'
age = 11
year = 2025
is_married = False
is_true = True
is_light_on = True
skills = ['html', 'css', 'js', 'python']

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(skills))

print(len(first_name))
print(len(last_name))

num_one = 5
num_two = 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_one % num_two
exp = num_one ** num_two
floor_division = num_one // num_two


radius = 30
area_of_circle = 3.14 * radius**2
circum_of_circle = 2 * 3.14 * radius

print('for radius 30m')
print('area of circle:', area_of_circle)
print('circumference of circle:', circum_of_circle)

user_radius = float(input('enter radius: '))
user_area_of_circle = 3.14 * user_radius**2
print("area of the circle:", user_area_of_circle)

user_first_name = first_name
user_last_name = last_name
user_country = country
user_age = age
print(input('first name: '))
print(input('last name: '))
print(input('country: '))
print(input('age: '))
