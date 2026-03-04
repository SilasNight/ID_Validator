import datetime


def validate_id(identification_document: str) -> None:
    """
    Checks the SA ID to check to see if anything about it isn't
    as it should be. This is made to be used in conjunction
    with other sources the customer/user has provided to prove
    validity of the ID.

    :param identification_document: SA ID number
    :return: Provides a summary of the check
    """

    # Dividing the ID into it's usable parts
    date = identification_document[0:6]
    gender = identification_document[6:10]
    citizenship = identification_document[10:11]

    # Dividing the date into it's parts
    year = date[0:2]
    month = date[2:4]
    day = date[4:6]

    # Getting the current date to check
    current_date = datetime.datetime.now()
    current_date = current_date.strftime("%d/%m/%Y")

    # Assuming the birth year of the ID being checked
    temp_date = current_date[8:]
    if int(year) < int(temp_date):
        year = "20" + year
    else:
        year = "19" + year

    # Making sure the year is more or less valid.
    # Note there are gaps in this as it doesn't check for
    # months with days less than 31 days
    date_valid = "Valid"
    if int(year) > int(current_date[6:]):
        date_valid = "Not Valid"
    elif int(month) > 12:
        date_valid = "Not Valid"
    elif int(day) > 31:
        date_valid = "Not Valid"

    # This is a check for the age to make sure the person is allowed
    # to have an ID
    age = int(current_date[6:]) - int(year)
    if age < 17:
        age_verification = "Potentially Invalid"
    else:
        age_verification = "Valid"

    display_date = f"{day}/{month}/{year}"

    # Checking if the individual is male or female
    if int(gender) > 5000:
        gender_display = "Male"
    else:
        gender_display = "Female"

    if citizenship == "0":
        citizenship_display = "SA Citizen"
    else:
        citizenship_display = "Not a SA Citizen"

    # This is checking the checksum for the SA ID
    total = 0
    for i, number in enumerate(identification_document):
        number = int(number)
        if (i + 1) % 2 == 0:
            temp_number = number * 2
            if temp_number > 9:
                temp_number -= 9
            total += temp_number
        else:
            total += number
    if total % 10 == 0:
        id_valid = "Valid"
    else:
        id_valid = "Not Valid"

    # Making a summerized output to display
    message = f"""
Date of birth: {display_date} {date_valid}
Age: {age} {age_verification}
Gender: {gender_display}
Citizenship: {citizenship_display}
ID is {id_valid}
"""
    if "Invalid" in age_verification:
        message += """
Age is a risk. South Africa only accepts applications for
an ID at 16. Though there are talks of having it reduced
to 10 years old. Make sure to check for special 
exception.
"""

    print(message)


def main() -> None:
    """
    This was made to interact with the validate_id() function.
    This is a CLI program.
    """

    # Getting the id that is to be tested.
    id_number = input("What is the id number you want to check?\n")

    # Making sure the id is valid enough to even be tested.
    if id_number.isdigit():
        if len(id_number) == 13:
            validate_id(id_number)
        else:
            print("Error ID number length incorrect")
    else:
        print("Error ID number isn't numbers")

    print("Have a nice day.")


if __name__ == "__main__":
    main()
