# Django Authentication
- Django ko built- in authentication use garxam that handles:
✔ User registration
✔ Login
✔ Logout
✔ Password hashed garera store garxa
✔ Sessions
✔ Permissions and groups

# Authentication and authorization
- Authentication: verifying credentials (username, password) of a user. tyo user tyo system ma belong garxa ki nai herni.
- Authorization: It checks the user's permission after authentication.
Examples of Authorization:

1) Admin can delete users

2) Normal user cannot access admin page

3) Student cannot access teacher dashboard

1) User Registration 
✔ What happens during registration?

- User fills a form

- Django validates data

- Django saves a new user in the database

- Password is hashed (not stored in plain text)

2) User login
✔ What happens during login?

- User enters username + password

- Django authenticates the user using authenticate()

- If valid → Django creates a session

- User is considered "logged in"

3) User Logout
✔ What happens during logout?

- Django clears the user session

- User is no longer authenticated

- Redirects to login or homepage

