def user_choice(choices):
    user = input("Enter rock, paper or scissors: ").lower()

    if user not in choices:
        print("Invalid choice")
        return None

    return user
