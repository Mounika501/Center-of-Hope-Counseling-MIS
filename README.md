# Counseling Management Information System
*Based on Center of Hope Counseling, Mount Pleasant, MI*

BIS 698 Information Systems Project · **Group 5**  
Mariia Khomenko · Mounika Chinnam · Durga Bhavani Chinthapalli · Karthik Gopathi · Pavan Kumar Thotakura

A role-based web application for a counseling center, built with **Python (Streamlit)** and **MySQL**. Clients request counseling and manage insurance; intake staff review requests, schedule appointments, verify insurance and track invoices; therapists manage appointments and availability; referral coordinators track outside-provider referrals; administrators manage users, counseling reasons and reports.

## Tech Stack
- **Frontend / app:** Python 3.12, Streamlit
- **Database:** MySQL 8 (schema and sample data in [`sql/schema.sql`](sql/schema.sql))
- **Security:** bcrypt password hashing, role-based portals

## Project Structure
```
counseling_mis/
├── center_of_hope/        # Streamlit app: app.py, login and the five role portals
├── sql/schema.sql         # Tables, constraints and sample data
├── auth.py / db.py        # Login and database helpers
├── config.example.py      # Copy to config.py and add your MySQL details
├── run_app.py             # Launcher used to build an optional Windows .exe
├── reset_passwords.py     # Sets the demo password for all sample accounts
├── requirements.txt
└── docs/images/           # Screenshots used in this README
```

## How to Run

### 1. Download and install (one time)
| What | Where | Notes |
|---|---|---|
| **Python 3.10+** (we used 3.12) | https://www.python.org/downloads/ | On Windows, tick **"Add python.exe to PATH"** during install |
| **MySQL Server 8.0** | https://dev.mysql.com/downloads/installer/ | Remember the **root password** you set during install |
| **MySQL Workbench** | Included in the MySQL installer | Used to run the database script |
| **This project** | Green **Code** button above → **Download ZIP** (or `git clone`) | Unzip it anywhere |

### 2. Create the database
1. Open **MySQL Workbench** and connect to your local MySQL (`localhost`, user `root`).
2. Click the **Create schema** icon (cylinder with +), name it `counseling_mis`, click **Apply**.
3. Double-click `counseling_mis` in the left panel so it is **bold** (selected).
4. **File → Open SQL Script…** → choose `sql/schema.sql` → click the **lightning bolt** to run the whole file.
   This creates all tables and loads the sample data. It can be re-run safely.

### 3. Connect the app to your database
In the project folder, make a copy of **`config.example.py`** and name it **`config.py`**.
Open `config.py` and put in your own MySQL details:
```python
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "your MySQL root password"
DB_NAME = "counseling_mis"
```

### 4. Install the Python packages
Open a terminal **in the project folder** (the one containing `config.py`) and run:

**Windows (PowerShell or Command Prompt)**
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
**Mac / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 5. Set the demo passwords and start the app
```
python reset_passwords.py
streamlit run center_of_hope/app.py
```
The app opens in your browser at **http://localhost:8501**. Keep the terminal open while using it; press **Ctrl + C** to stop.

Next time, you only need to open a terminal in the folder, activate `.venv` (step 4, line 2) and run `streamlit run center_of_hope/app.py`.

### Demo accounts
All sample accounts use the password **`Password123!`** (set by `reset_passwords.py`).

| Role | Email |
|---|---|
| Administrator | alice.morgan@example.com |
| Intake Staff | brian.cole@example.com |
| Referral Coordinator | daniel.reyes@example.com |
| Therapist | samuel.okafor@example.com |
| Client | grace.kim@example.com |

New client accounts can also be created with **Create an Account** on the login page.

### Troubleshooting
| Problem | Fix |
|---|---|
| `python` is not recognized | Reinstall Python with **"Add python.exe to PATH"** ticked, then open a new terminal |
| PowerShell says running scripts is disabled | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again |
| `No module named ...` | Make sure `.venv` is activated, then run `pip install -r requirements.txt` again |
| `Can't connect to MySQL` / access denied | Check MySQL is running and the values in `config.py` match your MySQL login and schema name |
| Login fails | Run `python reset_passwords.py` again (needed after re-running `schema.sql`) |
| Date of birth calendar only shows 20 years | Type the date directly, e.g. `05/14/1998` |

## Contents
- [Login View](#login-view)
- [Client View](#client-view)
- [Therapist View](#therapist-view)
- [Intake Staff View](#intake-staff-view)
- [Referral Coordinator View](#referral-coordinator-view)
- [Administrator View](#administrator-view)

## Login View

The login view is the entry point to the system. Existing users of every
role sign in here; new clients can create their own account. Staff
accounts (therapists, intake staff, referral coordinators and
administrators) are created by the administrator, so the registration
form is offered to clients only.

### Design View

#### Sign In Screen

The user enters their email address and password and selects Log In. The
system looks up the account, checks the password and account status, and
opens the portal that matches the user's role. The Remember me and
Forgot password? options appear as in the design; password reset is not
configured in this prototype. If the email or password is wrong, an
error message is shown. New clients follow the Create an Account link.

![Sign In Screen](docs/images/image1.jpg)

Figure 1: Sign In Screen

#### Create Client Account Screen

New clients register by entering account information (first name, last
name, email, password and confirmation) and personal information (date
of birth, street address, city, state, ZIP code, country, phone number,
gender and preferred contact method). Each field is checked as soon as
the user finishes typing, and fields with errors are outlined in red
with a message underneath. Selecting Create Account & Continue saves the
new account to the MySQL User and Client tables and returns the user to
the sign-in screen with the message “Account created. Please log in.”

![Create Client Account Screen](docs/images/image2.jpg)

Figure 2: Create Client Account Screen

### Field Validation

- **Credentials:** the email and password are checked against the User
  table; an incorrect combination shows an error message, and the user
  stays on the sign-in screen.

- **First Name, Last Name, City:** required and may contain letters only
  (spaces, hyphens and apostrophes are allowed between words).

- **Email:** required, must be in the format name@example.com, and must
  not already belong to another account.

- **Password:** required and at least 8 characters; Confirm Password
  must match it.

- **Phone Number:** required and must contain exactly 10 digits.

- **State / Province and Country:** the state must belong to the
  selected country (a US state for USA, a province or territory for
  Canada).

- **ZIP / Postal Code:** a 5-digit ZIP code for the USA or a code such
  as K1A 0B1 for Canada; if the user types a code from the other
  country, the form tells them to change the country.

- **Required fields:** Date of birth, gender and street address are
  required; missing fields are reported after the user selects Create
  Account & Continue.

### Code

Source code: [`app.py`](center_of_hope/app.py), [`common.py`](center_of_hope/common.py), [`login_page.py`](center_of_hope/login_page.py)

## Client View

The client portal lets clients request counseling and follow everything
related to their care in one place. The menu contains Request
Counseling, My Requests, My Appointments, My Insurances, My Referrals
and My Profile.

### Design View

#### My Requests

Lists every counseling request the client has submitted with its request
number, service type, session format, preferred therapist, submission
date and status. Filter tabs (All, Submitted, In Review, Scheduled,
Closed, Cancelled) narrow the list, View opens a request, and New
Request starts the request form.

![My Requests](docs/images/image3.jpg)

Figure 3: My Requests

#### Request Counseling – Step 1: Counseling Needs

The first of four steps. The client selects one or more reasons for
seeking counseling, chooses a counseling service type (individual,
couples, family or group) and can add further information. Choosing
Other opens a required description box. The progress bar at the top
shows the client's position in the form.

![Request Counseling – Step 1: Counseling Needs](docs/images/image4.jpg)

Figure 4: Request Counseling – Step 1: Counseling Needs

#### Request Counseling – Step 2: Therapist Preferences

The client states a preferred therapist gender and age group (both
optional), a required session format, any other therapist preferences,
and one or more preferred appointment dates and times. Add Another Date
& Time adds more slots.

![Request Counseling – Step 2: Therapist Preferences](docs/images/image5.jpg)

Figure 5: Request Counseling – Step 2: Therapist Preferences

#### Request Counseling – Step 3: Insurance Information

Insurance is optional. A client without insurance leaves all four fields
blank and continues; a client who starts entering insurance must
complete the provider name, plan name and coverage start and end dates.
A note explains that intake staff will verify the insurance and that the
result will appear under My Insurances.

![Request Counseling – Step 3: Insurance Information](docs/images/image6.jpg)

Figure 6: Request Counseling – Step 3: Insurance Information

#### Request Counseling – Step 4: Review & Submit

Shows a summary of everything entered in the previous steps along with
the client's contact information. Each section has an Edit link to
return to that step. Submit Request saves the request with the status
Submitted; the screen reminds the client that submitting does not
confirm an appointment.

![Request Counseling – Step 4: Review &amp; Submit](docs/images/image7.jpg)

Figure 7: Request Counseling – Step 4: Review & Submit

#### My Appointments

Lists the client's appointments with date and time, therapist, session
type, location or meeting link, status and the related invoice amount
and payment status. Filter tabs separate Scheduled, Completed,
Cancelled, No-Show and Rescheduled appointments.

![My Appointments](docs/images/image8.jpg)

Figure 8: My Appointments

#### My Insurances

Shows each insurance plan on file as a card with provider, plan,
coverage amount, coverage dates and eligibility status set by intake
staff. Clients can add a new plan, edit a plan (which sends it back to
Pending for verification) or delete a plan after confirming.

![My Insurances](docs/images/image9.jpg)

Figure 9: My Insurances

#### My Referrals

Lists referrals made for the client to outside providers, with provider
name and location, contact details, referral type, referral date,
follow-up date and status.

![My Referrals](docs/images/image10.jpg)

Figure 10: My Referrals

#### My Profile

Lets the client update their account information (name and email) and
personal information (date of birth, address, phone, gender and
preferred contact method). Save Changes stores the updates; Cancel
discards them.

![My Profile](docs/images/image11.jpg)

Figure 11: My Profile

### Field Validation

- **Reason for Seeking Counseling:** at least one reason must be
  selected.

- **Other Description:** required when Other is selected.

- **Counseling Service Type:** exactly one service type must be
  selected.

- **Preferred Session Format:** required (Online, In-Person or Either).

- **Preferred Appointment Dates & Times:** optional; dates cannot be
  earlier than today.

- **Insurance (request form):** optional, but if any of the four
  insurance fields is filled in, all four are required; each missing
  field is marked with a red message, and the coverage end date must be
  on or after the start date.

- **Navigation:** the client cannot move to the next step until the
  required fields on the current step are complete.

- **Add / Edit Insurance:** provider, plan and both coverage dates are
  required; the end date must be on or after the start date.

- **Delete Insurance:** a plan that is already used on an invoice cannot
  be deleted; the client is asked to contact staff.

- **My Profile:** all fields marked \* are required; the email must be
  valid and not used by another account, the phone must have at least 10
  digits, the state must match the country and the ZIP / postal code
  must match the country's format.

### Code

Source code: [`client_portal.py`](center_of_hope/client_portal.py)

## Therapist View

The therapist portal shows therapists the sessions assigned to them and
lets them publish the times they are available. Therapists do not book
appointments themselves; the intake team schedules sessions using the
availability therapists enter. The menu contains My Appointments, My
Availability and My Profile.

### Design View

#### My Appointments

Lists the therapist's appointments with date and time, client, session
type, location and status. Filter tabs and a search box help find a
specific client or appointment. A note reminds the therapist that
scheduling is done by the intake team.

![My Appointments](docs/images/image12.jpg)

Figure 12: My Appointments

#### Appointment Detail

Opens a single appointment and shows the appointment details (date,
time, type, location, status, who created it and when), the client's
information and contact details, and the related counseling request with
service type, format, reasons and any additional information. Schedule
changes are requested through the intake team.

![Appointment Detail](docs/images/image13.jpg)

Figure 13: Appointment Detail

#### My Availability

Lists the therapist's availability slots for the selected week with Edit
and Remove actions. Edit opens the slot on its own page, and Remove
deletes it. The Add Availability form at the bottom takes a date, a
start time and an end time; Previous and Next move between weeks.

![My Availability](docs/images/image14.jpg)

Figure 14: My Availability

#### My Profile

Lets the therapist update their account and contact information,
professional information (license number and service mode: In-Person,
Online or Both) and professional specializations, which are matched
against the reasons clients select.

![My Profile](docs/images/image15.jpg)

Figure 15: My Profile

### Field Validation

- **Available Date:** required and must be today or a future date.

- **Start Time and End Time:** required; the end time must be after the
  start time.

- **Overlapping slots:** a new or edited slot cannot overlap another
  slot on the same date.

- **My Profile:** first name, last name, date of birth and license
  number are required, and the phone number must have at least 10
  digits. The email is shown read only.

### Code

Source code: [`therapist_portal.py`](center_of_hope/therapist_portal.py)

## Intake Staff View

The intake staff portal is the operational center of the system. Intake
staff turn client requests into scheduled appointments, keep client
records up to date, verify insurance and manage appointment invoices.
The menu contains Request Queue, Clients, Therapists, Appointments,
Insurance Verification, Insurance Records, Invoices and My Profile.

### Design View

#### Request Queue

Lists all incoming counseling requests with request number, client,
service type, format, preferred therapist, submission date and status.
Staff filter by status or search by client or request ID and select View
to work on a request.

![Request Queue](docs/images/image16.jpg)

Figure 16: Request Queue

#### Request Detail

Shows the full request: client information, insurance details and
eligibility, the request details (service type, reasons, session format,
therapist gender and age group) and the client's preferred appointment
slots. From here staff can Decline Request or Schedule Appointment.

![Request Detail](docs/images/image17.jpg)

Figure 17: Request Detail

#### Schedule Appointment

Books an appointment for the selected request. Staff choose the
therapist, date, time, session format and a meeting location or video
link. The client's preferred slots are shown for reference. Saving
creates the appointment and changes the request status to Scheduled in a
single database transaction.

![Schedule Appointment](docs/images/image18.jpg)

Figure 18: Schedule Appointment

#### Therapists

A directory of therapists with gender, status, license number, contact
details, specializations, service mode and upcoming availability.
Filters for specialization, service mode, status, gender and age group
help staff find a match for a request.

![Therapists](docs/images/image19.jpg)

Figure 19: Therapists

#### Appointments

Lists all appointments with date and time, client, therapist, type,
location, status and the staff member who created it. New Appointment
books an appointment directly.

![Appointments](docs/images/image20.jpg)

Figure 20: Appointments

#### Clients

Lists client records with date of birth, phone, preferred contact,
insurance eligibility and number of appointments. Staff can search, view
a record or add a client; a client added by staff receives a temporary
password.

![Clients](docs/images/image21.jpg)

Figure 21: Clients

#### Client Detail

Brings together a client's account and contact details, latest request,
insurance and next appointment on one page, with tabs for the client's
requests, insurance and appointments and links to each related record.

![Client Detail](docs/images/image22.jpg)

Figure 22: Client Detail

#### Insurance Verification

Lists insurance plans submitted by clients that need review. For Pending
records staff select Verify to mark the plan Eligible or Reject to mark
it Not Eligible.

![Insurance Verification](docs/images/image23.jpg)

Figure 23: Insurance Verification

#### Insurance Records

Lists all client insurance records with insurance ID, provider and plan,
coverage dates, coverage amount and eligibility. Staff can filter by
eligibility, search, add insurance or open a record.

![Insurance Records](docs/images/image24.jpg)

Figure 24: Insurance Records

#### Insurance Detail

Shows one insurance record with its linked client and any invoices that
use it. Staff can verify eligibility, reject it or edit the record.

![Insurance Detail](docs/images/image25.jpg)

Figure 25: Insurance Detail

#### Edit Insurance

Updates the provider, plan, coverage amount, eligibility status and
coverage dates of an insurance record.

![Edit Insurance](docs/images/image26.jpg)

Figure 26: Edit Insurance

#### Invoices

Lists appointment invoices with total, insurance portion, patient
portion and payment status. Filter tabs separate Unpaid, Partially Paid,
Paid, Overdue and Waived invoices.

![Invoices](docs/images/image27.jpg)

Figure 27: Invoices

#### Invoice Detail

Shows the appointment and client the invoice belongs to, the invoice
summary with the split between insurance and patient portions, and the
insurance used on the invoice.

![Invoice Detail](docs/images/image28.jpg)

Figure 28: Invoice Detail

#### My Profile

Lets the intake staff member update their name, email and work phone.

![My Profile](docs/images/image29.jpg)

Figure 29: My Profile

### Field Validation

- **Schedule Appointment:** client, therapist, date and time are
  required, and the date cannot be earlier than today.

- **Double booking:** the system refuses an appointment if the therapist
  or the client already has a scheduled appointment at the same date and
  time.

- **Meeting Location:** optional; if left blank it is set to Online or
  Center of Hope depending on the session format.

- **Add Client:** all fields marked \* are required; the email must be
  valid and not already used, the phone must have at least 10 digits,
  and the state and ZIP / postal code must match the country.

- **Add / Edit Insurance:** client, provider, plan and both coverage
  dates are required; the coverage amount may be left blank until
  verified but cannot be negative, and the end date must be on or after
  the start date.

- **Decline Request / Schedule Appointment:** both buttons are disabled
  for requests that are already Cancelled or Closed; declining sets the
  request to Cancelled and scheduling sets it to Scheduled.

### Code

Source code: [`intake_portal.py`](center_of_hope/intake_portal.py)

## Referral Coordinator View

The referral coordinator portal manages referrals to outside providers
such as psychiatrists, support groups and community services. The menu
contains Referrals, Referral Providers and My Profile.

### Design View

#### Referrals

Lists all referrals with referral ID and client, provider and location,
referral type, referral date, follow-up date and status. Status tabs and
a follow-up filter (All dates, Due Today, Overdue) highlight referrals
that need attention.

![Referrals](docs/images/image30.jpg)

Figure 30: Referrals

#### Referral Detail

Shows the referral details, the outside provider's contact information
and the client's contact information. The Update Referral panel changes
the status and follow-up date.

![Referral Detail](docs/images/image31.jpg)

Figure 31: Referral Detail

#### Referral Providers

Maintains the directory of outside providers with email, phone and
city/state. Add Provider creates a new provider and Edit opens the
provider form beneath the list.

![Referral Providers](docs/images/image32.jpg)

Figure 32: Referral Providers

#### My Profile

Lets the referral coordinator update their name, email and work phone.

![My Profile](docs/images/image33.jpg)

Figure 33: My Profile

### Field Validation

- **Status:** required; must be one of Pending, Sent, Accepted,
  Completed or Declined.

- **Follow-Up Date:** optional, but cannot be earlier than the referral
  date.

- **Provider Name, Email, Phone, Street, City, State:** all required;
  the email must be valid and the phone must have at least 10 digits.

- **My Profile:** first name, last name and a work phone with at least
  10 digits are required; the email is read only.

### Code

Source code: [`referral_portal.py`](center_of_hope/referral_portal.py)

## Administrator View

The administrator portal controls access to the system and gives
management a summary view of activity. The menu contains User
Management, Counseling Reasons and System Reports.

### Design View

#### User Management

Lists every user account with email, role, status and creation date.
Filters by role and status and a search box help find accounts; Edit
opens a user.

![User Management](docs/images/image34.jpg)

Figure 34: User Management

#### Edit User – Therapist

Edits a therapist account: name, email, role and account status, plus
therapist information (gender, date of birth, license number, service
mode, work phone) and specializations.

![Edit User – Therapist](docs/images/image35.jpg)

Figure 35: Edit User – Therapist

#### Edit User – Intake Staff

Edits an intake staff account's identity, work phone, role and account
status. Scheduling and insurance records stay in the intake section.

![Edit User – Intake Staff](docs/images/image36.jpg)

Figure 36: Edit User – Intake Staff

#### Edit User – Referral Coordinator

Edits a referral coordinator account's identity, work phone, role and
account status.

![Edit User – Referral Coordinator](docs/images/image37.jpg)

Figure 37: Edit User – Referral Coordinator

#### Edit User – Client

Edits a client account's identity, status and demographic and contact
details, and lists the client's related request, insurance and
appointment records.

![Edit User – Client](docs/images/image38.jpg)

Figure 38: Edit User – Client

#### Administrator User View

Administrator accounts are shown read only so that administrator roles
and permissions cannot be changed from this screen.

![Administrator User View](docs/images/image39.jpg)

Figure 39: Administrator User View

#### Counseling Reasons

Maintains the list of reasons clients can choose on the request form.
Administrators can search reasons, and Add Reason or Edit opens a
separate page to enter the name. The Other reason lets clients describe
their own reason.

![Counseling Reasons](docs/images/image40.jpg)

Figure 40: Counseling Reasons

#### System Reports

Generates one of four reports: Appointment Summary and Referral Summary
for a selected date range, and Therapist Summary and Client Summary as
current snapshots.

![System Reports](docs/images/image41.jpg)

Figure 41: System Reports

#### Appointment Summary Report

Counts appointments in the date range by status and lists each
appointment with client, therapist, service mode and status. Drop-down
filters under the column headings narrow the list, and Download Report
saves it as a CSV file.

![Appointment Summary Report](docs/images/image42.jpg)

Figure 42: Appointment Summary Report

#### Referral Summary Report

Counts referrals in the date range by each of the five statuses and
lists each referral with client, provider, follow-up date and status.

![Referral Summary Report](docs/images/image43.jpg)

Figure 43: Referral Summary Report

#### Therapist Summary Report

Lists all therapists with license number, service mode and
specializations, with totals for active accounts and service modes.

![Therapist Summary Report](docs/images/image44.jpg)

Figure 44: Therapist Summary Report

#### Client Summary Report

Lists clients with preferred contact, insurance eligibility and all-time
appointment counts, with totals at the top.

![Client Summary Report](docs/images/image45.jpg)

Figure 45: Client Summary Report

### Field Validation

- **First Name, Last Name, Email:** required; the email must be valid
  and must not be used by another account.

- **Phone:** work or client phone numbers must have at least 10 digits.

- **License Number:** required for therapist accounts.

- **Client fields:** street, city, state, ZIP / postal code, country,
  date of birth and preferred contact are required; the state and ZIP
  must match the country, and preferred contact must be Phone, Email or
  Text.

- **Role:** a database account's role cannot be changed, because each
  role has its own profile table; administrator accounts are read only.

- **Counseling reason Name:** required and must be unique; the reserved
  reason Other cannot be renamed.

- **Report dates:** both dates are required for the Appointment and
  Referral summaries, and the end date must be on or after the start
  date.

### Code

Source code: [`admin_portal.py`](center_of_hope/admin_portal.py)
