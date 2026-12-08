from db import query

rows = query("SELECT UserID, FirstName, LastName, AccountStatus FROM User LIMIT 5")
for r in rows:
    print(r)
print("Connection works." if rows else "Connected, but no rows. Run the SQL script first.")