from pyscript import display, document


def account_register(e):
    document.getElementById('result').innerHTML = " "
    username = document.getElementById('input1').value
    password = document.getElementById('input2').value
   
    if len(username) < 7:
        display(f'Username must be 7 characters long', target="result")
    elif len (password) < 10:
        display(f'Password must be 10 characters long', target="result")
    elif password.isdigit():
        display(f'Password must have 1 letter', target="result")
    elif password.isalpha():
        display(f'Password must have 1 number', target="result")
    else:
        display(f'Account created, you may now log in using your credentials', target="result")
