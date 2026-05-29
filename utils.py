# This function generally validates inputting allowed data with settable negative answer.

def validate_allowed_data(appeal_text, allowed_data, negative_answer):
    while negative_answer:
        inputted_data = input(appeal_text)
        if inputted_data in allowed_data:
            return inputted_data
        else:
            print(negative_answer)
