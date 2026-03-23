test_settings = {
    "a" : "b"
}

def add_setting(dicti, tupl):
    a, b = tupl
    a, b = a.lower(), b.lower()
    if a in dicti:
        return f"Setting '{a}' already exists! Cannot add a new setting with this name."
    else :
        dicti[a] = b
        return f"Setting '{a}' added with value '{b}' successfully!"

def update_setting(dicti, tupl):
    a, b = tupl
    a, b = a.lower(), b.lower()
    if a in dicti:
        dicti[a] = b
        return f"Setting '{a}' updated to '{b}' successfully!"
    else :
        return f"Setting '{a}' does not exist! Cannot update a non-existing setting."

def delete_setting(dicti, a):
    a = a.lower()
    if a in dicti:
        dicti.pop(a)
        return f"Setting '{a}' deleted successfully!"
    else :
        return "Setting not found!"
    
def view_settings(dicti):
    if not bool(dicti):
        return "No settings available."
    else :
        s = "Current User Settings:\n"
        for key in dicti:
            value = dicti[key]
            s += f"{key.title()}: {value}\n"
        return s
    
print(view_settings(test_settings))