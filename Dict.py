person={
    "name":"manu",
    "age":23,
    "grade":"A"
}
# print(person)

# print(person["age"])
# person["city"]="calicut"
# print(person)
# person["age"]=21
# print(person)

# print(person.get("grade"))
# print(person.get("phone" ,"Not available"))
# print(person.keys())
# print(person.values())
# print(person.items())
# print(len(person))
# remove=person.popitem()
# print(person)
# print(person.copy())


del person["grade"]
print(person)
