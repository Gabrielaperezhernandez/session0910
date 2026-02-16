# def <name of the function>(parameter(s)): #the s in parameter(s) refers to it being able to a parameter or many parameters
#    BODY of the function

def greeting():
    """
    Prints greeting in multiple languages
    :return: None
    """
    print("Hello")
    print("Hola")
    print("Bonjour")
    print("Salem")
    print("Bom dia")

for _ in range(3):
    greeting()

def enhanced_greeting(name):
    """
    Prints greeting in multiple languages towards another person
    :param name: the name of the person to greet
    :return: None
    """
    print("Hello", name)
    print("Hola", name)
    print("Bonjour", name)
    print("Salem", name)
    print("Bom dia", name)

enhanced_greeting("Valeria")
enhanced_greeting("Maria")

print(help(enhanced_greeting))


def enhanced_greeting2(name):
    """
    Returns greeting in multiple languages towards another person
    :param name: the name of the person to greet
    :return: str
    """
    message = ""
    message += f"Hello {name}\n"
    message += f"Hola {name}\n"
    message += f"Bonjour {name}\n"
    message += f"Salem {name}\n"
    message += f"Bom dia {name}\n"
    return message

enhanced_greeting("Valeria")
enhanced_greeting("Maria")

print(help(enhanced_greeting))

result = enhanced_greeting2("Maria")
result = result.replace("Maria", "Jose Maria")
print(f"The greetings are: {result}")