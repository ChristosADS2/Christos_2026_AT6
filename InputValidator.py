class UserInputValidator:
    def validate_positive_integers(self, values):
        result = []
        for v in values:
            if v.isdigit() and int(v) > 0 :
                result.append(int(v))
        return result

    def display_result(self, result):
        print(f"Validation complete. The result: {result}")