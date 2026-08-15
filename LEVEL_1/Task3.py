
# Define a function check an email is valid
def is_valid_email(email) :
    
    if "@" not in email :
        return False
    
    # Split email into two parts using '@'
    email_parts = email.split('@')

    if len(email_parts) !=2 :
        return False
    
    # Two parts username & domain
    username, domain = email_parts

    if not username or not domain :
        return False
    
    if "." not in domain :
        return False
    
    if domain.startswith('.') or domain.endswith('.') :
        return False
    # If all check pass, email is valid
    return True

# Ask user to input an email
email = input("Enter your E-Mail: ")
# Call the function
if is_valid_email(email):
    print(f"{email} → ✅ Valid")
else :
     print(f"{email} → ❌ Invalid email (Please check the format)")