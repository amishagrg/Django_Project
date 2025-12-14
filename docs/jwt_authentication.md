1) JWT (JSON Web Token) authentication
- JWT Authentication in Django is a token-based authentication method used to securely verify users without using sessions.

# What is JWT?
- JWT (JSON Web Token) is a string token that proves the user is logged in.
- It looks like this:
```python
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```
## This token is given to the user after login, and the user must send it in every request to prove their identity.

# How JWT Authentication Works?
