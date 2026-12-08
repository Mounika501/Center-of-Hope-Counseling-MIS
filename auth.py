import bcrypt

from db import query, transaction

ROLE_FLAGS = {
    "Client": "IsClient",
    "Therapist": "IsTherapist",
    "Intake Staff": "IsIntakeStaff",
    "Referral Coordinator": "IsReferralCoordinator",
    "Administrator": "IsAdministrator",
}


def hash_password(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def login(email, password):
    """Returns (user, error). user is {"id", "name", "roles"} when the login works."""
    rows = query("SELECT * FROM User WHERE Email = %s", (email.strip().lower(),))
    if not rows:
        return None, "Invalid email or password."
    user = rows[0]
    try:
        matches = bcrypt.checkpw(password.encode("utf-8"), user["PasswordHash"].encode("utf-8"))
    except ValueError:
        matches = False
    if not matches:
        return None, "Invalid email or password."
    if user["AccountStatus"] != "Active":
        return None, "This account is not active. Please contact an administrator."
    roles = [role for role, flag in ROLE_FLAGS.items() if user[flag]]
    if not roles:
        return None, "No role is assigned to this account."
    return {"id": user["UserID"], "name": f'{user["FirstName"]} {user["LastName"]}', "roles": roles}, None


def register_client(c):
    """Create a User row and a Client row together. c comes from validators.validate_client_signup."""
    with transaction() as cur:
        cur.execute("SELECT UserID FROM User WHERE Email = %s", (c["email"],))
        if cur.fetchone():
            return None, "An account with this email already exists. Please log in instead."
        cur.execute(
            "INSERT INTO User (FirstName, LastName, Email, PasswordHash, AccountStatus, IsClient) "
            "VALUES (%s, %s, %s, %s, 'Active', 1)",
            (c["first"], c["last"], c["email"], hash_password(c["password"])),
        )
        user_id = cur.lastrowid
        cur.execute(
            "INSERT INTO Client (ClientID, DateOfBirth, Gender, Street, City, State, ZipCode, "
            "Country, CountryCode, PhoneNumber, PreferredContactMethod) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
            (user_id, c["dob"], c["gender"], c["street"], c["city"], c["state"], c["zip"],
             c["country"], c["country_code"], c["phone"], c["contact"]),
        )
    return {"id": user_id, "name": f'{c["first"]} {c["last"]}', "roles": ["Client"]}, None