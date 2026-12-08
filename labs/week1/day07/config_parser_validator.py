
#4. Returns (config_dict, errors_list)

def validation_rules(type, value):
    if type == "learning_rate":
        return isinstance(value, (int,float)) and 0 <= value <= 1
    elif type == "epochs":
        return isinstance(value, int) and value > 0
    elif type == "batch_size":
        return isinstance(value, int) and value > 0 and (value & (value - 1)) == 0
    elif type == "model_name":
        return isinstance(value, str) and value
    else:
        return True
    
def validation_error_message(type, value):
    if type == "learning_rate":
        return f"learning_rate must be between 0 and 1 got {value}"
    elif type == "epochs":
        return f"epochs must be positive integer got {value}"
    elif type == "batch_size":
        return f"batch size must be power of 2 got {value}"
    elif type == "model_name":
        return f"model name should be valid string got {value}"
        
def parse_and_validate(config_text):
    config_dict = {}
    errors_list = []
    for line in config_text.splitlines():
        if not line or line.startswith("#") or "=" not in line:
            continue
        else:
            key,value = line.split("=")
            key = key.strip()
            value = value.strip()
            if validation_rules(key, value):
                config_dict[key] = value
            else:
                errors_list.append(validation_error_message(key, value))
    return config_dict,errors_list        

print(parse_and_validate("""
# Training config
model_name = transformer-v2
learning_rate = 1.5
epochs = -10
batch_size = 48
dropout = 0.3
"""))        


