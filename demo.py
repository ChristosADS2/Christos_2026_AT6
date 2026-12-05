from InputValidator import UserInputValidator

valid1 = UserInputValidator()
valid2 = UserInputValidator()

resultA = valid1.validate_positive_integers(["-1", "0", "6", "13"])
resultB = valid2.validate_positive_integers(["-5", "2", "16", "1,5"])

valid1.display_result(resultA)
valid2.display_result(resultB)