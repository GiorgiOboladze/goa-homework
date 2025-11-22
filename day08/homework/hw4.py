# ვინახავთ სწორ პაროლს
real_password = 'Nino1234!'

# მაქსიმალური მცდელობები
attempts = 3

# უკვე გაკეთებული მცდელობები
user_attempts = 0

# while იმუშავებს სანამ მომხმარებელს დარჩენილი მცდელობები აქვს
while user_attempts < attempts:
    remaining = attempts - user_attempts  # რამდენი მცდელობა დარჩა

    # ვითხოვთ პაროლს მომხმარებლისგან
    user_input = input(f'Enter password ({remaining} attempts left): ')

    user_attempts += 1  # ვზრდით მცდელობების რაოდენობას

    # ვამოწმებთ თუ სწორია პაროლი
    if user_input == real_password:
        print('Correct! You guessed the password!')
        break  # ვწყვეტთ ციკლს
    else:
        print('Wrong password!')

# ეს else შესრულდება თუ მცდელობები ამოიწურა და პაროლი ვერ გამოიცნო
else:
    print('You used all attempts!')