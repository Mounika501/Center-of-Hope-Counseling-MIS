import bcrypt
from db import execute

h = bcrypt.hashpw(b"Password123!", bcrypt.gensalt()).decode()
execute("UPDATE User SET PasswordHash = %s", (h,))
print("All passwords are now: Password123!")