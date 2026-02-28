# Create a dictionary named test_settings and add some values to it
test_settings = {
    'theme': 'light',
    'language': 'english',
    'notifications': 'enabled'
}

# Define the add_setting function
def add_setting(settings_dict, setting_tuple):
    # Convert key and value to lowercase
    key = setting_tuple[0].lower()
    value = setting_tuple[1].lower()
    
    # Check if key already exists
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        # Add the key-value pair to the dictionary
        settings_dict[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

# Define the update_setting function
def update_setting(settings_dict, setting_tuple):
    # Convert key and value to lowercase
    key = setting_tuple[0].lower()
    value = setting_tuple[1].lower()
    
    # Check if key exists
    if key in settings_dict:
        # Update the value
        settings_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

# Define the delete_setting function
def delete_setting(settings_dict, key_to_delete):
    # Convert key to lowercase
    key = key_to_delete.lower()
    
    # Check if key exists
    if key in settings_dict:
        # Remove the key-value pair
        del settings_dict[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"

# Define the view_settings function
def view_settings(settings_dict):
    # Check if dictionary is empty
    if not settings_dict:
        return "No settings available."
    
    # Start building the result string
    result = "Current User Settings:\n"
    
    # Add each key-value pair with capitalized key
    for key, value in settings_dict.items():
        capitalized_key = key.capitalize()
        result += f"{capitalized_key}: {value}\n"
    
    return result