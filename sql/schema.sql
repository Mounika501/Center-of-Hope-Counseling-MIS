# Counseling Management Information System (based on Center of Hope)
# BIS 698 - Group 5 - Physical database design
# Run this whole file once in the selected schema. It can be re-run safely.
# Requires MySQL 8.0.16 or later.

# ---------------------------------------------------------------------
# 1. DROP TABLES (children first, parents last)
# ---------------------------------------------------------------------
DROP TABLE IF EXISTS Invoice;
DROP TABLE IF EXISTS Referral;
DROP TABLE IF EXISTS Appointment;
DROP TABLE IF EXISTS RequestReason;
DROP TABLE IF EXISTS RequestPreferredSlot;
DROP TABLE IF EXISTS Request;
DROP TABLE IF EXISTS Insurance;
DROP TABLE IF EXISTS TherapistSpecialization;
DROP TABLE IF EXISTS TherapistAvailability;
DROP TABLE IF EXISTS Specialization;
DROP TABLE IF EXISTS Reason;
DROP TABLE IF EXISTS ReferralProvider;
DROP TABLE IF EXISTS Client;
DROP TABLE IF EXISTS Therapist;
DROP TABLE IF EXISTS ReferralCoordinator;
DROP TABLE IF EXISTS IntakeStaff;
DROP TABLE IF EXISTS Administrator;
DROP TABLE IF EXISTS User;

# ---------------------------------------------------------------------
# 2. CREATE TABLES (parents first, children after)
# ---------------------------------------------------------------------
# ---------- User supertype ----------
CREATE TABLE User (
  UserID       INT UNSIGNED NOT NULL AUTO_INCREMENT,
  FirstName    VARCHAR(50)  NOT NULL,
  LastName     VARCHAR(50)  NOT NULL,
  Email        VARCHAR(50) NOT NULL,
  PasswordHash VARCHAR(150) NOT NULL,
  AccountStatus ENUM('Active','Inactive','Suspended') NOT NULL DEFAULT 'Active',
  CreatedAt    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  IsClient              TINYINT(1)   NOT NULL DEFAULT 0,
  IsTherapist           TINYINT(1)   NOT NULL DEFAULT 0,
  IsIntakeStaff         TINYINT(1)   NOT NULL DEFAULT 0,
  IsReferralCoordinator TINYINT(1)   NOT NULL DEFAULT 0,
  IsAdministrator       TINYINT(1)   NOT NULL DEFAULT 0,
  PRIMARY KEY (UserID),
  UNIQUE KEY uq_user_email (Email)
);

# ---------- Subtypes (PK is also an FK to User) ----------
CREATE TABLE Client (
  ClientID               INT UNSIGNED NOT NULL,
  DateOfBirth            DATE         NOT NULL,
  Gender                 VARCHAR(20)  NOT NULL,
  Street                 VARCHAR(30)  NOT NULL,
  City                   VARCHAR(50)  NOT NULL,
  State                  CHAR(2)      NOT NULL,
  ZipCode                VARCHAR(10)   NOT NULL,
  Country                VARCHAR(60)  NOT NULL,
  CountryCode            VARCHAR(5)   NOT NULL,
  PhoneNumber            VARCHAR(20)  NOT NULL,
  PreferredContactMethod ENUM('Phone','Email','Text') NULL,
  PRIMARY KEY (ClientID),
  CONSTRAINT fk_client_user FOREIGN KEY (ClientID)
    REFERENCES User (UserID) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Administrator (
  AdministratorID INT UNSIGNED NOT NULL,
  PRIMARY KEY (AdministratorID),
  CONSTRAINT fk_admin_user FOREIGN KEY (AdministratorID)
    REFERENCES User (UserID) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE IntakeStaff (
  IntakeStaffID INT UNSIGNED NOT NULL,
  CountryCode   VARCHAR(5)   NOT NULL,
  WorkPhone     VARCHAR(20)  NOT NULL,
  PRIMARY KEY (IntakeStaffID),
  CONSTRAINT fk_intake_user FOREIGN KEY (IntakeStaffID)
    REFERENCES User (UserID) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE ReferralCoordinator (
  ReferralCoordinatorID INT UNSIGNED NOT NULL,
  CountryCode           VARCHAR(5)   NOT NULL,
  WorkPhone             VARCHAR(20)  NOT NULL,
  PRIMARY KEY (ReferralCoordinatorID),
  CONSTRAINT fk_refcoord_user FOREIGN KEY (ReferralCoordinatorID)
    REFERENCES User (UserID) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Therapist (
  TherapistID   INT UNSIGNED NOT NULL,
  Gender        VARCHAR(20)  NOT NULL,
  DateOfBirth   DATE         NOT NULL,
  CountryCode   VARCHAR(5)   NOT NULL,
  PhoneNumber   VARCHAR(20)  NOT NULL,
  LicenseNumber VARCHAR(20)  NOT NULL,
  ServiceMode   ENUM('In-Person','Online','Both') NOT NULL,
  PRIMARY KEY (TherapistID),
  UNIQUE KEY uq_therapist_license (LicenseNumber),
  CONSTRAINT fk_therapist_user FOREIGN KEY (TherapistID)
    REFERENCES User (UserID) ON DELETE CASCADE ON UPDATE CASCADE
);

# ---------- Therapist availability and specializations ----------
CREATE TABLE TherapistAvailability (
  AvailabilityID INT UNSIGNED NOT NULL AUTO_INCREMENT,
  TherapistID    INT UNSIGNED NOT NULL,
  AvailableDate  DATE         NOT NULL,
  StartTime      TIME         NOT NULL,
  EndTime        TIME         NOT NULL,
  PRIMARY KEY (AvailabilityID),
  UNIQUE KEY uq_avail_slot (TherapistID, AvailableDate, StartTime),
  CONSTRAINT fk_avail_therapist FOREIGN KEY (TherapistID)
    REFERENCES Therapist (TherapistID) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT chk_avail_time CHECK (EndTime > StartTime)
);

CREATE TABLE Specialization (
  SpecializationID INT UNSIGNED NOT NULL AUTO_INCREMENT,
  SpecializationName        VARCHAR(50)  NOT NULL,
  SpecializationDescription TEXT         NULL,
  PRIMARY KEY (SpecializationID),
  UNIQUE KEY uq_specialization_name (SpecializationName)
);

# many-to-many link between therapists and specializations
CREATE TABLE TherapistSpecialization (
  TherapistID      INT UNSIGNED NOT NULL,
  SpecializationID INT UNSIGNED NOT NULL,
  PRIMARY KEY (TherapistID, SpecializationID),
  CONSTRAINT fk_ts_therapist FOREIGN KEY (TherapistID)
    REFERENCES Therapist (TherapistID) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_ts_specialization FOREIGN KEY (SpecializationID)
    REFERENCES Specialization (SpecializationID) ON DELETE CASCADE ON UPDATE CASCADE
);

# ---------- Service requests ----------
CREATE TABLE Request (
  RequestID                      INT UNSIGNED NOT NULL AUTO_INCREMENT,
  ClientID                       INT UNSIGNED NOT NULL,
  ServiceType                    VARCHAR(50)  NOT NULL,
  AdditionalInformation          TEXT         NULL,
  PreferredTherapistGender       VARCHAR(20)  NULL,
  PreferredTherapistAgeGroup     VARCHAR(30)  NULL,
  PreferredSessionFormat         ENUM('In-Person','Online','Either') NOT NULL,
  AdditionalTherapistPreferences TEXT         NULL,
  RequestStatus                  ENUM('Submitted','In Review','Scheduled','Closed','Cancelled') NOT NULL DEFAULT 'Submitted',
  SubmittedAt                    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (RequestID),
  CONSTRAINT fk_request_client FOREIGN KEY (ClientID)
    REFERENCES Client (ClientID) ON DELETE CASCADE ON UPDATE CASCADE
);

# a request can list several preferred date/time slots
CREATE TABLE RequestPreferredSlot (
  SlotID        INT UNSIGNED NOT NULL AUTO_INCREMENT,
  RequestID     INT UNSIGNED NOT NULL,
  PreferredDate DATE         NULL,
  PreferredTime TIME         NULL,
  PRIMARY KEY (SlotID),
  CONSTRAINT fk_slot_request FOREIGN KEY (RequestID)
    REFERENCES Request (RequestID) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Reason (
  ReasonID INT UNSIGNED NOT NULL AUTO_INCREMENT,
  ReasonName VARCHAR(100) NOT NULL,
  PRIMARY KEY (ReasonID),
  UNIQUE KEY uq_reason_name (ReasonName)
);

# OtherDescription is only filled in when the reason is "Other"
CREATE TABLE RequestReason (
  RequestID        INT UNSIGNED NOT NULL,
  ReasonID         INT UNSIGNED NOT NULL,
  OtherDescription VARCHAR(255) NULL,
  PRIMARY KEY (RequestID, ReasonID),
  CONSTRAINT fk_rr_request FOREIGN KEY (RequestID)
    REFERENCES Request (RequestID) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_rr_reason FOREIGN KEY (ReasonID)
    REFERENCES Reason (ReasonID) ON DELETE RESTRICT ON UPDATE CASCADE
);

# ---------- Insurance ----------
CREATE TABLE Insurance (
  InsuranceID       INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  ClientID          INT UNSIGNED  NOT NULL,
  PlanName          VARCHAR(60)   NOT NULL,
  ProviderName      VARCHAR(60)   NOT NULL,
  Coverage          DECIMAL(10,2) NULL,
  CoverageStartDate DATE          NOT NULL,
  CoverageEndDate   DATE          NOT NULL,
  EligibilityStatus ENUM('Eligible','Not Eligible','Pending') NOT NULL DEFAULT 'Pending',  
  PRIMARY KEY (InsuranceID),
  CONSTRAINT fk_insurance_client FOREIGN KEY (ClientID)
    REFERENCES Client (ClientID) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT chk_insurance_coverage CHECK (Coverage >= 0),
  CONSTRAINT chk_insurance_dates CHECK (CoverageEndDate >= CoverageStartDate)
);

# ---------- Appointments and invoices ----------
CREATE TABLE Appointment (
  AppointmentID   INT UNSIGNED NOT NULL AUTO_INCREMENT,
  ClientID        INT UNSIGNED NOT NULL,
  TherapistID     INT UNSIGNED NOT NULL,
  AppointmentDateTime DATETIME     NOT NULL,
  AppointmentType     ENUM('Online','In-Person') NOT NULL,
  MeetingLocation VARCHAR(255) NULL,
  AppointmentStatus   ENUM('Scheduled','Completed','Cancelled','No-Show','Rescheduled') NOT NULL DEFAULT 'Scheduled',
  CreatedBy       INT UNSIGNED NOT NULL,  # an IntakeStaff member
  CreatedAt       DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (AppointmentID),
  CONSTRAINT fk_appt_client FOREIGN KEY (ClientID)
    REFERENCES Client (ClientID) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_appt_therapist FOREIGN KEY (TherapistID)
    REFERENCES Therapist (TherapistID) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_appt_createdby FOREIGN KEY (CreatedBy)
    REFERENCES IntakeStaff (IntakeStaffID) ON DELETE RESTRICT ON UPDATE CASCADE
);

# One invoice per appointment (UNIQUE AppointmentID). InsuranceID and InsuranceAmount are NULL when no insurance applies
CREATE TABLE Invoice (
  InvoiceID       INT UNSIGNED  NOT NULL AUTO_INCREMENT,
  AppointmentID   INT UNSIGNED  NOT NULL,
  InsuranceID     INT UNSIGNED  NULL,
  IssueDateTime   DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  TotalAmount     DECIMAL(10,2) NOT NULL,
  InsuranceAmount DECIMAL(10,2) NULL,
  PatientAmount   DECIMAL(10,2) NOT NULL,
  PaymentStatus   ENUM('Unpaid','Partially Paid','Paid','Overdue','Waived') NOT NULL DEFAULT 'Unpaid',
  PRIMARY KEY (InvoiceID),
  UNIQUE KEY uq_invoice_appt (AppointmentID),
  CONSTRAINT fk_invoice_appt FOREIGN KEY (AppointmentID)
    REFERENCES Appointment (AppointmentID) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_invoice_insurance FOREIGN KEY (InsuranceID)
    REFERENCES Insurance (InsuranceID) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT chk_invoice_amounts CHECK
    (TotalAmount >= 0 AND PatientAmount >= 0 AND (InsuranceAmount IS NULL OR InsuranceAmount >= 0))
);

# ---------- Referrals ----------
CREATE TABLE ReferralProvider (
  ProviderID  INT UNSIGNED NOT NULL AUTO_INCREMENT,
  ReferralProviderName VARCHAR(60)  NOT NULL,
  Email       VARCHAR(60) NOT NULL,
  CountryCode VARCHAR(5)   NOT NULL,
  PhoneNumber VARCHAR(20)  NOT NULL,
  Street      VARCHAR(50)  NOT NULL,
  City        VARCHAR(50)  NOT NULL,
  State       CHAR(2)      NOT NULL,
  PRIMARY KEY (ProviderID)
);

CREATE TABLE Referral (
  ReferralID   INT UNSIGNED NOT NULL AUTO_INCREMENT,
  ClientID     INT UNSIGNED NOT NULL,
  ProviderID   INT UNSIGNED NOT NULL,
  ReferralType VARCHAR(50)  NOT NULL,
  ReferralStatus ENUM('Pending','Sent','Accepted','Declined','Completed') NOT NULL DEFAULT 'Pending',
  ReferralDate DATE         NOT NULL,
  FollowUpDate DATE         NULL,
  CreatedBy    INT UNSIGNED NOT NULL,  # a ReferralCoordinator
  CreatedAt    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (ReferralID),
  CONSTRAINT fk_referral_client FOREIGN KEY (ClientID)
    REFERENCES Client (ClientID) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_referral_provider FOREIGN KEY (ProviderID)
    REFERENCES ReferralProvider (ProviderID) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_referral_createdby FOREIGN KEY (CreatedBy)
    REFERENCES ReferralCoordinator (ReferralCoordinatorID) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT chk_referral_followup CHECK
    (FollowUpDate IS NULL OR FollowUpDate >= ReferralDate)
);


# ---------------------------------------------------------------------
# 3. SAMPLE DATA (parents first, children after)
# ---------------------------------------------------------------------

# Users: 3 administrators (1-3), 5 intake staff (4-8), 4 referral coordinators (9-12), 12 therapists (13-24), 40 clients (25-64)
INSERT INTO User (UserID, FirstName, LastName, Email, PasswordHash, AccountStatus, IsClient, IsTherapist, IsIntakeStaff, IsReferralCoordinator, IsAdministrator) VALUES
(1, 'Alice', 'Morgan', 'alice.morgan@example.com', '$2b$12$s702OfO3R3beBqpT3ashMvTKB1ijnajZ5d9Ib7SOQA88wipYSH7u0', 'Active', 0, 0, 0, 0, 1),
(2, 'Marcus', 'Bennett', 'marcus.bennett@example.com', '$2b$12$sMNC3Rt3EzYff7wepmim4RFPDhxrdSvCeNublHGHTBnaaU.9ZxjOW', 'Active', 0, 0, 0, 0, 1),
(3, 'Priya', 'Raman', 'priya.raman@example.com', '$2b$12$YdoAlN9OTY6MuwEcewzUSxlkO0kVaLganZE8krpeU7tASwYzW6sb6', 'Active', 0, 0, 0, 0, 1),
(4, 'Brian', 'Cole', 'brian.cole@example.com', '$2b$12$QcSwOl6m5Jms9gktatfSGvl.5TdhaG.EeK48jL7Uix4X0XUnrSCfm', 'Active', 0, 0, 1, 0, 0),
(5, 'Carla', 'Nguyen', 'carla.nguyen@example.com', '$2b$12$1mOZ4IrGpiLez7ZBrtJF/ASzEZy26eUeqJGA8.lHmlq44hVg6D.C6', 'Active', 0, 0, 1, 0, 0),
(6, 'Tasha', 'Williams', 'tasha.williams@example.com', '$2b$12$sI086sZsh8QvyPcHTaoMmBUNtUzNkDRG3OXhlsgGmUG7T4eYSmF1b', 'Active', 0, 0, 1, 0, 0),
(7, 'Jorge', 'Ramirez', 'jorge.ramirez@example.com', '$2b$12$vQ5u2kEo3KIwNN1i0EkIEXxJ7R56b0LQ6sBjRvMhIfCVtaG6jvQrZ', 'Active', 0, 0, 1, 0, 0),
(8, 'Hannah', 'Schultz', 'hannah.schultz@example.com', '$2b$12$kympMpYrQy6qwJtaQxkWZvDjf3B0ZelD1LM3.7pOYu/hDL6e6ggoU', 'Active', 0, 0, 1, 0, 0),
(9, 'Daniel', 'Reyes', 'daniel.reyes@example.com', '$2b$12$Dabz8lJKWABrU5bWv1EhPLqSXCoHNyz6Lz9dNoS4Rh6g1q2uEwXVE', 'Active', 0, 0, 0, 1, 0),
(10, 'Aisha', 'Patel', 'aisha.patel@example.com', '$2b$12$DwufC9NLUKk7bVU.AtHDCx3Z36bPQDGfUIC4hY7Q7EeHsGPSWU0bS', 'Active', 0, 0, 0, 1, 0),
(11, 'Kevin', 'Oneal', 'kevin.oneal@example.com', '$2b$12$PX0QUiZgVUrM.2PmA/hUTGGFAkqFVr1IjRuroSHoFJbDfVAQxnE9Q', 'Active', 0, 0, 0, 1, 0),
(12, 'Linda', 'Foster', 'linda.foster@example.com', '$2b$12$Sde99K9ByV09pmfKKpoUmyqSo/ayDv8Cfw8NpUeit10yRphRBPUB.', 'Active', 0, 0, 0, 1, 0),
(13, 'Elena', 'Petrova', 'elena.petrova@example.com', '$2b$12$owWeGCt.nsy/amcaVfzLDb3NZb4StAURntnFJ6Ed434jA6nqv5nGt', 'Active', 0, 1, 0, 0, 0),
(14, 'Frank', 'Owens', 'frank.owens@example.com', '$2b$12$qwoArnFj.UAOSrOwSCtMKnIuKXCxo/EtT2fsW31R0X3KojchAIQ7x', 'Active', 0, 1, 0, 0, 0),
(15, 'Naomi', 'Brooks', 'naomi.brooks@example.com', '$2b$12$UrgXiexrfmsHAobVcE.puUr4M7ytOAdH3LIht7pBaq0oPIMQYKIIB', 'Active', 0, 1, 0, 0, 0),
(16, 'Samuel', 'Okafor', 'samuel.okafor@example.com', '$2b$12$QgBNszyESxLmsJ8mW.sDmhljy7N8M.4lbcFcwOq1nWqDLkJ2ZI8C/', 'Active', 0, 1, 0, 0, 0),
(17, 'Rebecca', 'Lindgren', 'rebecca.lindgren@example.com', '$2b$12$vKkknDLZmKVEsElaF1LX1BwMzjGgYiZhec41D1Ur/b0Dh7V2qDEk.', 'Active', 0, 1, 0, 0, 0),
(18, 'Miguel', 'Alvarez', 'miguel.alvarez@example.com', '$2b$12$t7mogi/1MiYmyHvpm4VDyOoKPMBN49Obt1DPDATCSwEBOxmkzCfx4', 'Active', 0, 1, 0, 0, 0),
(19, 'Janet', 'Whitfield', 'janet.whitfield@example.com', '$2b$12$RcplAfHzpDcY2f63Mby14m88jKqVxoR.afELMlm4AsoZPS0509QZa', 'Active', 0, 1, 0, 0, 0),
(20, 'Omar', 'Haddad', 'omar.haddad@example.com', '$2b$12$LId84uoNN7K7vhMnzmm9nWEhRR6CpF35o/QJqGfhtN4f5uWuCIXrh', 'Active', 0, 1, 0, 0, 0),
(21, 'Sofia', 'Delgado', 'sofia.delgado@example.com', '$2b$12$VsWXxpkXj/wKAqpbB385kPoz4bMktHSXWvVj3HRIaJKO9wi34GBjd', 'Active', 0, 1, 0, 0, 0),
(22, 'Thomas', 'Kowalski', 'thomas.kowalski@example.com', '$2b$12$GhU4HQNZ7tJ6tEtgRbJX9q/rEQcgX0p5wDJgVMdW/qSUjMBfWMDp4', 'Active', 0, 1, 0, 0, 0),
(23, 'Mei Lin', 'Zhao', 'meilin.zhao@example.com', '$2b$12$9LzfPuRawRsLihrzT9GQECn5AX1UZfcFDHA6JFhj3jHGbSHOAgkfZ', 'Active', 0, 1, 0, 0, 0),
(24, 'Ethan', 'Brandt', 'ethan.brandt@example.com', '$2b$12$SEH3zmXvtH9h.FpCHaPooI1d7Gv2iolCD32O9dqwXdHcryutI8gIz', 'Active', 0, 1, 0, 0, 0),
(25, 'Grace', 'Kim', 'grace.kim@example.com', '$2b$12$49YcyLgWahnggWj5KC/MwYhOkNNyKrgaXQR8Z3CF.UezIdg8k84iG', 'Active', 1, 0, 0, 0, 0),
(26, 'Henry', 'Adams', 'henry.adams@example.com', '$2b$12$V8RfjvjOT4lNYqPYApKX1UmVMTNTxen8AGOe.SDEbKHo.wR24Oyh5', 'Active', 1, 0, 0, 0, 0),
(27, 'Isabel', 'Torres', 'isabel.torres@example.com', '$2b$12$CC9/rxBm5upTS8P/vi6j10iHqspr8DcID06CPhpUQKAaHQsw1Poxs', 'Inactive', 1, 0, 0, 0, 0),
(28, 'Olivia', 'Hart', 'olivia.hart@example.com', '$2b$12$AinAPGhmqE/5t5lS42Q6laJotA0vs98vxO8ow.wCMv0BnXLc26vmi', 'Active', 1, 0, 0, 0, 0),
(29, 'Noah', 'Fischer', 'noah.fischer@example.com', '$2b$12$jUE3vBhADjFfwcF44om6UuJrVpvh.e9nvrtykgmELjzoCLSq2/0tN', 'Active', 1, 0, 0, 0, 0),
(30, 'Amara', 'Johnson', 'amara.johnson@example.com', '$2b$12$wRc6mRm5cvqbgCMrBzqmiQmfHLp9s8MFnA3J5XOp3l4E3ub0ePeBD', 'Active', 1, 0, 0, 0, 0),
(31, 'Liam', 'Mueller', 'liam.mueller@example.com', '$2b$12$LLnupfKnlNw8qXBIUCq4lqy/CQTkLpPekKF5MQrob/dFK1Vk6C9Yr', 'Active', 1, 0, 0, 0, 0),
(32, 'Chloe', 'Anderson', 'chloe.anderson@example.com', '$2b$12$g9ARMZImk7Jknqc1orbf4rtAMMgfyPfMRQXuR6TPlTXyGra7.324f', 'Active', 1, 0, 0, 0, 0),
(33, 'Jacob', 'Tran', 'jacob.tran@example.com', '$2b$12$423AWur7VQwcORq9g8dhGCqlISWN9p4Ixv9lyoThb/NgGg9dOcvO2', 'Active', 1, 0, 0, 0, 0),
(34, 'Maya', 'Srinivasan', 'maya.srinivasan@example.com', '$2b$12$yduxey2s6Q5Acn46hSvTsyaMWyFOPbn3rJRW7YWlB3mnZvebq.wGl', 'Active', 1, 0, 0, 0, 0),
(35, 'Ethan', 'Kowal', 'ethan.kowal@example.com', '$2b$12$KmPRw1yuaeYMtC6MSuwvIiNNjRsxf.3pqzCblmqJnIkUXhonKVkDY', 'Active', 1, 0, 0, 0, 0),
(36, 'Sophia', 'Ramirez', 'sophia.ramirez@example.com', '$2b$12$NQLJh3op2ki5R0xpiKMpNeliYysh9qe1b/2wE.WUiMUq/PlRKD12U', 'Active', 1, 0, 0, 0, 0),
(37, 'Lucas', 'Peterson', 'lucas.peterson@example.com', '$2b$12$rfhTAWdaU5edrGD1puUPPulj5Syd3cjikFmTY4fbfKJD1XuRTlK60', 'Active', 1, 0, 0, 0, 0),
(38, 'Hannah', 'Lee', 'hannah.lee@example.com', '$2b$12$.fGyNslsDgEZ7ZEdTUQO70SlUx4XK/L1YPFmZEtXNzBNBqWuaZgxd', 'Active', 1, 0, 0, 0, 0),
(39, 'Mason', 'Clark', 'mason.clark@example.com', '$2b$12$CpBFEy1dJQN5iz8o8cqDTWKLSLshbq4boNTDV..di4Z4bi.fJQNkb', 'Active', 1, 0, 0, 0, 0),
(40, 'Zoe', 'Campbell', 'zoe.campbell@example.com', '$2b$12$FvaUfTnFzt0OHTPaZbSFPeWVIA2Bc3aA8MUuICUgz9L63C7gsYZMb', 'Active', 1, 0, 0, 0, 0),
(41, 'Aiden', 'Murphy', 'aiden.murphy@example.com', '$2b$12$9tnTSmrxt.EVwi.VCGNFdG1T/Ksy3jSzNVWEx.xeg4b6Y38Q3CcxU', 'Active', 1, 0, 0, 0, 0),
(42, 'Layla', 'Hassan', 'layla.hassan@example.com', '$2b$12$bEZnYtLxQUO9319eawBT0ZtvcOq2/LaGoSQVM4SpO16MX3OQEpU57', 'Active', 1, 0, 0, 0, 0),
(43, 'Caleb', 'Nelson', 'caleb.nelson@example.com', '$2b$12$ACEVoWazKpdY.ltTq62hwhUVs343bEz3VVo7bptJn15V53ja.4pfp', 'Active', 1, 0, 0, 0, 0),
(44, 'Nora', 'Bergstrom', 'nora.bergstrom@example.com', '$2b$12$BnOl3nI0gPhAVQXaDTpwU4cdgs.g2JqBQ7VpUpHX9lDj9jEd7fKtj', 'Active', 1, 0, 0, 0, 0),
(45, 'Ryan', 'Delaney', 'ryan.delaney@example.com', '$2b$12$BGRo.tR5v1yuULpmb2sCIXVa6JAM26cLWJ7I8mzkAkBbfzSWkGnmh', 'Active', 1, 0, 0, 0, 0),
(46, 'Tiana', 'Washington', 'tiana.washington@example.com', '$2b$12$tKdaz1TUlPajluO7SL5bg/q9R0qPp.BS19cfURfhChRh2kENYm/LH', 'Active', 1, 0, 0, 0, 0),
(47, 'Owen', 'Schaefer', 'owen.schaefer@example.com', '$2b$12$.Qr.xGiF6OmA5/AOi2DPqrUshQ3/Yphi9hQ0Q1ZNtS73qGNTDFqkt', 'Active', 1, 0, 0, 0, 0),
(48, 'Fatima', 'Rahman', 'fatima.rahman@example.com', '$2b$12$TyXBTqnMBdqGW0ooO0e/Dtc/X1dNnRGWAMUgxcBXQomX9J8E.uSUW', 'Active', 1, 0, 0, 0, 0),
(49, 'Dylan', 'Foster', 'dylan.foster@example.com', '$2b$12$G.edPxWz3XKnwdmoSQbxh3pjSFrFdQedjnkvvhzIIFW55hV4jswJC', 'Active', 1, 0, 0, 0, 0),
(50, 'Ava', 'Nowak', 'ava.nowak@example.com', '$2b$12$eCW3hqtq/4QeK3tHZCNIStYlOxOsrr2osJeS1nlO/F4RyzoAc9I/I', 'Active', 1, 0, 0, 0, 0),
(51, 'Gabriel', 'Santos', 'gabriel.santos@example.com', '$2b$12$Z3wX1zkxcPbg0Kf0Phz6orz/ehQgxm3K4usDU3qE2m8dzmaK.YQaD', 'Active', 1, 0, 0, 0, 0),
(52, 'Ella', 'Thompson', 'ella.thompson@example.com', '$2b$12$Qv51DnbLUYykdKCV6.T3.C8ifV.eBFS1GYKQ0IGqRn12eIqhSEKIo', 'Active', 1, 0, 0, 0, 0),
(53, 'Isaac', 'Moreno', 'isaac.moreno@example.com', '$2b$12$poQjkavJIHR63hChMKSv4i7sTAi4cchYc8TdNxuXD8FmLn5ffznjN', 'Active', 1, 0, 0, 0, 0),
(54, 'Leah', 'Goldberg', 'leah.goldberg@example.com', '$2b$12$56wYG8xhP3tVr03XOdYlWEDYyA/i2v/ch2RXaYM7aP8Im68UazchP', 'Active', 1, 0, 0, 0, 0),
(55, 'Wyatt', 'Larson', 'wyatt.larson@example.com', '$2b$12$zoSYvanho9a7yXKKDmC5GPYvyeizQgvmRkbSGiAXNYxkplFI.KKBX', 'Active', 1, 0, 0, 0, 0),
(56, 'Jasmine', 'Carter', 'jasmine.carter@example.com', '$2b$12$Wo0WeBb/B6ox4blGoriNLxh8KKfaOWPudcT6iE3yGwXuYtjqc5YgK', 'Active', 1, 0, 0, 0, 0),
(57, 'Xavier', 'Mitchell', 'xavier.mitchell@example.com', '$2b$12$vxIjFOtZgiM46LBaVKQ7PFZeq4KLHAxfwjfCoQDNwnXl1gDKanR/C', 'Active', 1, 0, 0, 0, 0),
(58, 'Priyanka', 'Desai', 'priyanka.desai@example.com', '$2b$12$9WO9CVyrdGVo9jWM4t2IbAR5POmgmnk8jxeGKUOAkTFyXtZ75vRhf', 'Active', 1, 0, 0, 0, 0),
(59, 'Connor', 'Walsh', 'connor.walsh@example.com', '$2b$12$K1UEhk9xC0zezHxfeSNcFBVU7AoZScJjHHy7eV/zavIRjuZxCLBZu', 'Active', 1, 0, 0, 0, 0),
(60, 'Savannah', 'Reed', 'savannah.reed@example.com', '$2b$12$NRSveacMOgL.gynclwE7lbK0F2x8XJCvVsnzboEa3DCiPpnOE/4EH', 'Active', 1, 0, 0, 0, 0),
(61, 'Elijah', 'Barnes', 'elijah.barnes@example.com', '$2b$12$WmV9qeFkklAAPP.gyA9C9/4BqUh3htAdQngaFPX5g1Uvh8.a2b6nw', 'Active', 1, 0, 0, 0, 0),
(62, 'Brianna', 'Cooper', 'brianna.cooper@example.com', '$2b$12$7cmhxFWByS5uV/V56sdbv1hvzd.uOryfR6Xb5yParpmx4x02j8/on', 'Active', 1, 0, 0, 0, 0),
(63, 'Tyler', 'Jensen', 'tyler.jensen@example.com', '$2b$12$tQYhT7dgUDO7bFMh0sZYufA7GmbZBZpAS.Ypsyx8xWPZ2t2AMbe9W', 'Inactive', 1, 0, 0, 0, 0),
(64, 'Kayla', 'Dubois', 'kayla.dubois@example.com', '$2b$12$99U9UiZOo5C/Xz5hofzUsC3CiHpM6xtwt6M1PrUJa6DMmQOZTyhie', 'Active', 1, 0, 0, 0, 0);

# Administrators
INSERT INTO Administrator (AdministratorID) VALUES
(1),
(2),
(3);

# Intake staff
INSERT INTO IntakeStaff (IntakeStaffID, CountryCode, WorkPhone) VALUES
(4, '+1', '989-555-0100'),
(5, '+1', '989-555-0101'),
(6, '+1', '989-555-0102'),
(7, '+1', '989-555-0103'),
(8, '+1', '989-555-0104');

# Referral coordinators
INSERT INTO ReferralCoordinator (ReferralCoordinatorID, CountryCode, WorkPhone) VALUES
(9, '+1', '989-555-0105'),
(10, '+1', '989-555-0106'),
(11, '+1', '989-555-0107'),
(12, '+1', '989-555-0108');

# Therapists
INSERT INTO Therapist (TherapistID, Gender, DateOfBirth, CountryCode, PhoneNumber, LicenseNumber, ServiceMode) VALUES
(13, 'Female', '1984-03-12', '+1', '989-555-0109', 'MI-LPC-100215', 'Both'),
(14, 'Male', '1979-08-30', '+1', '989-555-0110', 'MI-LMSW-100268', 'In-Person'),
(15, 'Female', '1981-06-18', '+1', '989-555-0111', 'MI-LMFT-100357', 'Both'),
(16, 'Male', '1976-01-25', '+1', '989-555-0112', 'MI-LPC-100388', 'Online'),
(17, 'Female', '1988-09-09', '+1', '989-555-0113', 'MI-LMSW-100426', 'Both'),
(18, 'Male', '1983-11-14', '+1', '989-555-0114', 'MI-LP-100482', 'In-Person'),
(19, 'Female', '1972-04-02', '+1', '989-555-0115', 'MI-LMFT-100539', 'Both'),
(20, 'Male', '1986-07-21', '+1', '989-555-0116', 'MI-LPC-100598', 'Online'),
(21, 'Female', '1990-12-05', '+1', '989-555-0117', 'MI-LMSW-100651', 'Both'),
(22, 'Male', '1969-02-27', '+1', '989-555-0118', 'MI-LP-100708', 'In-Person'),
(23, 'Female', '1985-10-16', '+1', '989-555-0119', 'MI-LPC-100773', 'Both'),
(24, 'Male', '1992-05-30', '+1', '989-555-0120', 'MI-LMSW-100819', 'Online');

# Clients
INSERT INTO Client (ClientID, DateOfBirth, Gender, Street, City, State, ZipCode, Country, CountryCode, PhoneNumber, PreferredContactMethod) VALUES
(25, '1998-05-14', 'Female', '123 Main St', 'Mount Pleasant', 'MI', '48858', 'USA', '+1', '989-555-0121', 'Email'),
(26, '1990-11-02', 'Male', '45 Oak Ave', 'Mount Pleasant', 'MI', '48858', 'USA', '+1', '989-555-0122', 'Phone'),
(27, '2001-07-21', 'Female', '9 Maple Court', 'Alma', 'MI', '48801', 'USA', '+1', '989-555-0123', NULL),
(28, '1979-02-28', 'Female', '438 Lake Dr', 'Midland', 'MI', '48640', 'USA', '+1', '989-555-0124', 'Phone'),
(29, '2000-06-17', 'Male', '812 Washington St', 'Big Rapids', 'MI', '49307', 'USA', '+1', '989-555-0125', 'Phone'),
(30, '1983-06-16', 'Female', '626 Crawford Rd', 'Shepherd', 'MI', '48883', 'USA', '+1', '989-555-0126', 'Phone'),
(31, '1987-09-09', 'Male', '718 Mission St', 'Saginaw', 'MI', '48601', 'USA', '+1', '989-555-0127', 'Text'),
(32, '1976-01-28', 'Female', '789 Oak Ave', 'Farwell', 'MI', '48622', 'USA', '+1', '989-555-0128', NULL),
(33, '2003-03-25', 'Male', '434 Bellows St', 'Shepherd', 'MI', '48883', 'USA', '+1', '989-555-0129', NULL),
(34, '1980-11-04', 'Female', '670 University Ave', 'Edmore', 'MI', '48829', 'USA', '+1', '989-555-0130', 'Email'),
(35, '1994-10-28', 'Male', '505 Mission St', 'Big Rapids', 'MI', '49307', 'USA', '+1', '989-555-0131', 'Email'),
(36, '2003-09-03', 'Female', '865 Elm St', 'Mount Pleasant', 'MI', '48858', 'USA', '+1', '989-555-0132', 'Phone'),
(37, '1971-08-21', 'Male', '795 Oak Ave', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0133', 'Phone'),
(38, '1975-02-28', 'Female', '685 Franklin St', 'Farwell', 'MI', '48622', 'USA', '+1', '989-555-0134', 'Phone'),
(39, '1972-07-25', 'Male', '425 Pine St', 'Edmore', 'MI', '48829', 'USA', '+1', '989-555-0135', NULL),
(40, '2006-10-06', 'Non-binary', '43 Lincoln Rd', 'Mount Pleasant', 'MI', '48858', 'USA', '+1', '989-555-0136', 'Email'),
(41, '1974-10-23', 'Male', '720 Franklin St', 'Alma', 'MI', '48801', 'USA', '+1', '989-555-0137', 'Email'),
(42, '1976-01-15', 'Female', '239 Maple Court', 'Alma', 'MI', '48801', 'USA', '+1', '989-555-0138', 'Text'),
(43, '1996-11-18', 'Male', '827 University Ave', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0139', 'Phone'),
(44, '1985-05-08', 'Female', '369 River Rd', 'Edmore', 'MI', '48829', 'USA', '+1', '989-555-0140', 'Phone'),
(45, '1969-10-13', 'Male', '62 University Ave', 'Big Rapids', 'MI', '49307', 'USA', '+1', '989-555-0141', 'Phone'),
(46, '2006-02-18', 'Female', '288 Washington St', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0142', 'Text'),
(47, '1998-01-23', 'Male', '833 Lake Dr', 'Mount Pleasant', 'MI', '48858', 'USA', '+1', '989-555-0143', 'Phone'),
(48, '1988-03-04', 'Female', '953 Mission St', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0144', NULL),
(49, '2001-07-05', 'Non-binary', '952 Pine St', 'Mount Pleasant', 'MI', '48858', 'USA', '+1', '989-555-0145', 'Text'),
(50, '2002-08-11', 'Female', '620 Pickard St', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0146', NULL),
(51, '1997-08-05', 'Male', '181 University Ave', 'Midland', 'MI', '48640', 'USA', '+1', '989-555-0147', 'Text'),
(52, '1985-01-15', 'Female', '885 Maple Court', 'Saginaw', 'MI', '48601', 'USA', '+1', '989-555-0148', NULL),
(53, '1989-09-13', 'Male', '898 University Ave', 'Farwell', 'MI', '48622', 'USA', '+1', '989-555-0149', 'Phone'),
(54, '1995-05-25', 'Female', '722 Oak Ave', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0150', 'Email'),
(55, '1987-07-08', 'Male', '502 River Rd', 'Saginaw', 'MI', '48601', 'USA', '+1', '989-555-0151', 'Text'),
(56, '1975-09-04', 'Female', '684 Lincoln Rd', 'Edmore', 'MI', '48829', 'USA', '+1', '989-555-0152', NULL),
(57, '1970-10-04', 'Male', '189 University Ave', 'Saginaw', 'MI', '48601', 'USA', '+1', '989-555-0153', 'Text'),
(58, '1970-05-24', 'Female', '558 Oak Ave', 'Edmore', 'MI', '48829', 'USA', '+1', '989-555-0154', NULL),
(59, '1968-03-25', 'Male', '850 Chippewa Dr', 'Farwell', 'MI', '48622', 'USA', '+1', '989-555-0155', NULL),
(60, '1994-05-24', 'Female', '56 Chippewa Dr', 'Saginaw', 'MI', '48601', 'USA', '+1', '989-555-0156', NULL),
(61, '1987-04-14', 'Male', '829 Main St', 'Clare', 'MI', '48617', 'USA', '+1', '989-555-0157', NULL),
(62, '2006-09-14', 'Female', '535 University Ave', 'Midland', 'MI', '48640', 'USA', '+1', '989-555-0158', 'Text'),
(63, '1984-08-26', 'Male', '588 Bellows St', 'Mount Pleasant', 'MI', '48859', 'USA', '+1', '989-555-0159', 'Email'),
(64, '1979-01-17', 'Female', '220 Oak Ave', 'Big Rapids', 'MI', '49307', 'USA', '+1', '989-555-0160', 'Phone');

# Specializations
INSERT INTO Specialization (SpecializationID, SpecializationName, SpecializationDescription) VALUES
(1, 'Anxiety or Stress', 'Support for anxiety, worry and everyday stress'),
(2, 'Depression or Low Mood', 'Treatment for depression and persistent low mood'),
(3, 'Relationship or Family Issues', 'Counseling for couples, families and relationship concerns'),
(4, 'Grief or Loss', 'Support for bereavement and major losses'),
(5, 'Trauma-Related Concerns', 'Trauma-informed care for trauma and PTSD'),
(6, 'Life Transitions or Adjustment', 'Help adjusting to major life changes'),
(7, 'Self-Esteem or Personal Growth', 'Counseling focused on confidence, self-esteem and personal development');

# Which specializations each therapist has
INSERT INTO TherapistSpecialization (TherapistID, SpecializationID) VALUES
(13, 1),
(13, 3),
(13, 6),
(14, 4),
(14, 5),
(14, 7),
(15, 2),
(15, 4),
(15, 5),
(16, 4),
(16, 6),
(16, 7),
(17, 1),
(17, 5),
(17, 7),
(18, 2),
(18, 4),
(18, 6),
(19, 3),
(19, 4),
(19, 5),
(20, 3),
(20, 5),
(20, 7),
(21, 1),
(21, 5),
(21, 7),
(22, 4),
(22, 5),
(22, 6),
(23, 1),
(23, 6),
(23, 7),
(24, 1),
(24, 2),
(24, 4);

# Open availability windows in November 2026
INSERT INTO TherapistAvailability (AvailabilityID, TherapistID, AvailableDate, StartTime, EndTime) VALUES
(1, 13, '2026-11-02', '10:00:00', '15:00:00'),
(2, 13, '2026-11-17', '09:00:00', '12:00:00'),
(3, 13, '2026-11-20', '13:00:00', '17:00:00'),
(4, 14, '2026-11-02', '13:00:00', '17:00:00'),
(5, 14, '2026-11-12', '09:00:00', '12:00:00'),
(6, 14, '2026-11-13', '08:00:00', '11:00:00'),
(7, 15, '2026-11-04', '08:00:00', '11:00:00'),
(8, 15, '2026-11-16', '13:00:00', '17:00:00'),
(9, 15, '2026-11-17', '10:00:00', '15:00:00'),
(10, 16, '2026-11-02', '10:00:00', '15:00:00'),
(11, 16, '2026-11-04', '10:00:00', '15:00:00'),
(12, 16, '2026-11-16', '08:00:00', '11:00:00'),
(13, 17, '2026-11-06', '08:00:00', '11:00:00'),
(14, 17, '2026-11-13', '13:00:00', '17:00:00'),
(15, 17, '2026-11-20', '08:00:00', '11:00:00'),
(16, 18, '2026-11-03', '13:00:00', '17:00:00'),
(17, 18, '2026-11-18', '10:00:00', '15:00:00'),
(18, 18, '2026-11-19', '13:00:00', '17:00:00'),
(19, 19, '2026-11-05', '08:00:00', '11:00:00'),
(20, 19, '2026-11-12', '08:00:00', '11:00:00'),
(21, 19, '2026-11-17', '09:00:00', '12:00:00'),
(22, 20, '2026-11-03', '08:00:00', '11:00:00'),
(23, 20, '2026-11-18', '09:00:00', '12:00:00'),
(24, 20, '2026-11-20', '09:00:00', '12:00:00'),
(25, 21, '2026-11-02', '08:00:00', '11:00:00'),
(26, 21, '2026-11-03', '08:00:00', '11:00:00'),
(27, 21, '2026-11-12', '10:00:00', '15:00:00'),
(28, 22, '2026-11-09', '13:00:00', '17:00:00'),
(29, 22, '2026-11-11', '09:00:00', '12:00:00'),
(30, 22, '2026-11-12', '13:00:00', '17:00:00'),
(31, 23, '2026-11-03', '08:00:00', '11:00:00'),
(32, 23, '2026-11-10', '13:00:00', '17:00:00'),
(33, 23, '2026-11-18', '09:00:00', '12:00:00'),
(34, 24, '2026-11-02', '08:00:00', '11:00:00'),
(35, 24, '2026-11-04', '09:00:00', '12:00:00'),
(36, 24, '2026-11-17', '13:00:00', '17:00:00'),
(37, 13, '2026-12-03', '10:00:00', '15:00:00'),
(38, 13, '2026-12-10', '09:00:00', '12:00:00'),
(39, 14, '2026-12-04', '13:00:00', '17:00:00'),
(40, 15, '2026-12-08', '08:00:00', '11:00:00'),
(41, 16, '2026-12-09', '10:00:00', '15:00:00');

# Reasons for seeking counseling (same options and order as the Counseling Needs page)
INSERT INTO Reason (ReasonID, ReasonName) VALUES
(1, 'Anxiety or Stress'),
(2, 'Depression or Low Mood'),
(3, 'Relationship or Family Issues'),
(4, 'Grief or Loss'),
(5, 'Trauma-Related Concerns'),
(6, 'Life Transitions or Adjustment'),
(7, 'Self-Esteem or Personal Growth'),
(8, 'Other');

# Outside referral providers
INSERT INTO ReferralProvider (ProviderID, ReferralProviderName, Email, CountryCode, PhoneNumber, Street, City, State) VALUES
(1, 'Great Lakes Psychiatry', 'intake@greatlakespsych.example.com', '+1', '989-555-0161', '200 Health Pkwy', 'Saginaw', 'MI'),
(2, 'Community Recovery Center', 'info@communityrecovery.example.com', '+1', '989-555-0162', '15 Hope Way', 'Midland', 'MI'),
(3, 'Mid-Michigan Primary Care Associates', 'referrals@midmichiganpca.example.com', '+1', '989-555-0163', '1010 S Mission St', 'Mount Pleasant', 'MI'),
(4, 'Isabella County Support Network', 'office@isabellasupport.example.com', '+1', '989-555-0164', '320 E Broadway St', 'Mount Pleasant', 'MI'),
(5, 'Tri-County Crisis Services', 'intake@tricountycrisis.example.com', '+1', '989-555-0165', '88 Superior St', 'Alma', 'MI'),
(6, 'Northern Lakes Behavioral Health', 'admissions@northernlakesbh.example.com', '+1', '989-555-0166', '410 N McEwan St', 'Clare', 'MI'),
(7, 'Heartland Family Services', 'contact@heartlandfamily.example.com', '+1', '989-555-0167', '72 Maple St', 'Big Rapids', 'MI'),
(8, 'Saginaw Valley Wellness Center', 'referrals@saginawvalleywc.example.com', '+1', '989-555-0168', '950 Tittabawassee Rd', 'Saginaw', 'MI'),
(9, 'Bridges Youth & Family Center', 'info@bridgesyfc.example.com', '+1', '989-555-0169', '601 Eastman Ave', 'Midland', 'MI'),
(10, 'Riverbend Recovery Program', 'admissions@riverbendrecovery.example.com', '+1', '989-555-0170', '19 River Rd', 'Alma', 'MI');

# Insurance plans for the first 32 clients
INSERT INTO Insurance (InsuranceID, ClientID, PlanName, ProviderName, Coverage, CoverageStartDate, CoverageEndDate, EligibilityStatus) VALUES
(1, 25, 'Campus Care Plan', 'BlueCare Michigan', '155.00', '2026-07-01', '2027-06-30', 'Eligible'),
(2, 26, 'Standard PPO', 'Midwest Health', '275.00', '2026-07-01', '2027-06-30', 'Pending'),
(3, 27, 'Employee Choice Plan', 'Great Lakes Mutual', '255.00', '2026-01-01', '2026-12-31', 'Not Eligible'),
(4, 28, 'Standard PPO', 'Midwest Health', '140.00', '2026-07-01', '2027-06-30', 'Eligible'),
(5, 29, 'Family Care Plan', 'Heartland Wellness Plan', '345.00', '2026-01-01', '2026-12-31', 'Eligible'),
(6, 30, 'Employee Choice Plan', 'Great Lakes Mutual', '175.00', '2026-07-01', '2027-06-30', 'Eligible'),
(7, 31, 'Campus Care Plan', 'BlueCare Michigan', '300.00', '2026-01-01', '2026-12-31', 'Eligible'),
(8, 32, 'Silver PPO', 'Midwest Health', '165.00', '2026-01-01', '2026-12-31', 'Eligible'),
(9, 33, 'Family Care Plan', 'Heartland Wellness Plan', '310.00', '2026-07-01', '2027-06-30', 'Pending'),
(10, 34, 'Essential HMO', 'Northern Plains Health', '275.00', '2026-07-01', '2027-06-30', 'Eligible'),
(11, 35, 'Student Health Plan', 'BlueCare Michigan', '380.00', '2026-07-01', '2027-06-30', 'Eligible'),
(12, 36, 'Employee Choice Plan', 'Great Lakes Mutual', '245.00', '2026-07-01', '2027-06-30', 'Not Eligible'),
(13, 37, 'Campus Care Plan', 'BlueCare Michigan', '400.00', '2026-07-01', '2027-06-30', 'Not Eligible'),
(14, 38, 'Silver PPO', 'Midwest Health', '395.00', '2026-01-01', '2026-12-31', 'Pending'),
(15, 39, 'Campus Care Plan', 'BlueCare Michigan', '220.00', '2026-01-01', '2026-12-31', 'Eligible'),
(16, 40, 'Essential HMO', 'Northern Plains Health', '225.00', '2026-01-01', '2026-12-31', 'Eligible'),
(17, 41, 'Standard PPO', 'Midwest Health', '175.00', '2026-01-01', '2026-12-31', 'Eligible'),
(18, 42, 'Standard PPO', 'Midwest Health', '385.00', '2026-07-01', '2027-06-30', 'Pending'),
(19, 43, 'Silver PPO', 'Midwest Health', '365.00', '2026-01-01', '2026-12-31', 'Eligible'),
(20, 44, 'Student Health Plan', 'BlueCare Michigan', '220.00', '2026-01-01', '2026-12-31', 'Eligible'),
(21, 45, 'Employee Choice Plan', 'Great Lakes Mutual', '275.00', '2026-07-01', '2027-06-30', 'Eligible'),
(22, 46, 'Standard PPO', 'Midwest Health', '360.00', '2026-07-01', '2027-06-30', 'Eligible'),
(23, 47, 'Employee Choice Plan', 'Great Lakes Mutual', '145.00', '2026-01-01', '2026-12-31', 'Eligible'),
(24, 48, 'Essential HMO', 'Northern Plains Health', '335.00', '2026-01-01', '2026-12-31', 'Pending'),
(25, 49, 'Silver PPO', 'Midwest Health', '205.00', '2026-01-01', '2026-12-31', 'Eligible'),
(26, 50, 'Employee Choice Plan', 'Great Lakes Mutual', '345.00', '2026-01-01', '2026-12-31', 'Eligible'),
(27, 51, 'Standard PPO', 'Midwest Health', '375.00', '2026-01-01', '2026-12-31', 'Pending'),
(28, 52, 'Silver PPO', 'Midwest Health', '380.00', '2026-07-01', '2027-06-30', 'Eligible'),
(29, 53, 'Family Care Plan', 'Heartland Wellness Plan', '305.00', '2026-01-01', '2026-12-31', 'Eligible'),
(30, 54, 'Employee Choice Plan', 'Great Lakes Mutual', '370.00', '2026-07-01', '2027-06-30', 'Eligible'),
(31, 55, 'Employee Choice Plan', 'Great Lakes Mutual', '190.00', '2026-01-01', '2026-12-31', 'Eligible'),
(32, 56, 'Campus Care Plan', 'BlueCare Michigan', '265.00', '2026-01-01', '2026-12-31', 'Eligible');

# Service requests
INSERT INTO Request (RequestID, ClientID, ServiceType, AdditionalInformation, PreferredTherapistGender, PreferredTherapistAgeGroup, PreferredSessionFormat, AdditionalTherapistPreferences, RequestStatus, SubmittedAt) VALUES
(1, 25, 'Individual Counseling', NULL, NULL, 'Any', 'Either', 'Prefers evening appointments.', 'Closed', '2026-09-15 09:00:00'),
(2, 26, 'Couples Counseling', NULL, 'Male', 'Any', 'In-Person', NULL, 'In Review', '2026-10-12 09:15:00'),
(3, 27, 'Individual Counseling', 'Feeling overwhelmed with coursework.', NULL, '35-45', 'Online', NULL, 'Closed', '2026-09-20 06:00:00'),
(4, 28, 'Individual Counseling', 'Experiencing ongoing stress at home.', NULL, NULL, 'Either', 'Prefers evening appointments.', 'Scheduled', '2026-09-27 07:00:00'),
(5, 29, 'Individual Counseling', 'Looking for support during a difficult transition.', NULL, '45-55', 'Online', NULL, 'In Review', '2026-10-09 11:30:00'),
(6, 30, 'Individual Counseling', 'Struggling to balance work and caregiving.', NULL, NULL, 'Either', NULL, 'Scheduled', '2026-09-13 12:00:00'),
(7, 31, 'Couples Counseling', NULL, 'Male', 'Any', 'Either', 'Prefers someone with couples experience.', 'Closed', '2026-09-05 08:00:00'),
(8, 32, 'Individual Counseling', NULL, NULL, 'Any', 'Online', 'Prefers evening appointments.', 'In Review', '2026-10-04 10:45:00'),
(9, 33, 'Group Counseling', 'Feeling overwhelmed with coursework.', NULL, NULL, 'Either', NULL, 'In Review', '2026-10-16 17:45:00'),
(10, 34, 'Individual Counseling', 'Struggling to balance work and caregiving.', 'Female', NULL, 'In-Person', 'Prefers evening appointments.', 'Closed', '2026-09-27 12:00:00'),
(11, 35, 'Couples Counseling', 'Experiencing ongoing stress at home.', NULL, NULL, 'Either', 'Prefers someone with couples experience.', 'Scheduled', '2026-09-18 07:00:00'),
(12, 36, 'Individual Counseling', 'Looking for support during a difficult transition.', 'Female', '45-55', 'Either', NULL, 'Cancelled', '2026-10-05 12:00:00'),
(13, 37, 'Individual Counseling', NULL, 'Male', NULL, 'In-Person', 'Would like a therapist familiar with college students.', 'Closed', '2026-09-07 06:00:00'),
(14, 38, 'Couples Counseling', 'Recent job change and trouble sleeping.', NULL, 'Any', 'Online', 'Prefers someone with couples experience.', 'Closed', '2026-09-04 13:00:00'),
(15, 39, 'Family Counseling', 'Experiencing ongoing stress at home.', NULL, NULL, 'Online', 'Prefers a therapist who has worked with families.', 'In Review', '2026-10-14 16:00:00'),
(16, 40, 'Group Counseling', NULL, 'Female', NULL, 'Either', NULL, 'Scheduled', '2026-11-07 12:00:00'),
(17, 41, 'Couples Counseling', NULL, NULL, '45-55', 'In-Person', NULL, 'Submitted', '2026-10-14 15:15:00'),
(18, 42, 'Individual Counseling', 'Would like help coping after a family loss.', 'Female', 'Any', 'Online', NULL, 'Closed', '2026-09-06 10:00:00'),
(19, 43, 'Individual Counseling', 'Struggling to balance work and caregiving.', NULL, NULL, 'In-Person', NULL, 'Closed', '2026-10-02 10:00:00'),
(20, 44, 'Individual Counseling', 'Experiencing ongoing stress at home.', 'Male', '35-45', 'Either', NULL, 'Closed', '2026-09-01 12:00:00'),
(21, 45, 'Individual Counseling', 'Feeling overwhelmed with coursework.', NULL, '35-45', 'Online', NULL, 'Closed', '2026-10-04 11:00:00'),
(22, 46, 'Group Counseling', NULL, NULL, '45-55', 'In-Person', NULL, 'In Review', '2026-10-15 11:00:00'),
(23, 47, 'Individual Counseling', 'Looking for support during a difficult transition.', NULL, '35-45', 'Online', 'Would like a therapist familiar with college students.', 'Submitted', '2026-10-22 17:45:00'),
(24, 48, 'Individual Counseling', NULL, NULL, '45-55', 'Either', 'Prefers evening appointments.', 'Scheduled', '2026-10-20 11:00:00'),
(25, 49, 'Couples Counseling', 'Would like help coping after a family loss.', 'Female', NULL, 'Either', NULL, 'In Review', '2026-10-06 13:00:00'),
(26, 50, 'Individual Counseling', 'Experiencing ongoing stress at home.', 'Male', '45-55', 'Either', 'Would like a therapist familiar with college students.', 'In Review', '2026-10-27 11:30:00'),
(27, 51, 'Group Counseling', 'Would like help coping after a family loss.', 'Female', '35-45', 'In-Person', 'Would like a therapist familiar with college students.', 'Closed', '2026-09-28 14:00:00'),
(28, 52, 'Group Counseling', 'Experiencing ongoing stress at home.', NULL, NULL, 'Either', NULL, 'Scheduled', '2026-09-01 11:00:00'),
(29, 53, 'Family Counseling', 'Looking for support during a difficult transition.', NULL, '25-35', 'In-Person', NULL, 'Scheduled', '2026-09-04 11:00:00'),
(30, 54, 'Individual Counseling', 'Experiencing ongoing stress at home.', NULL, '25-35', 'Online', NULL, 'Closed', '2026-10-10 13:00:00'),
(31, 55, 'Individual Counseling', 'Struggling to balance work and caregiving.', NULL, '35-45', 'Online', 'Prefers evening appointments.', 'Scheduled', '2026-09-03 04:00:00'),
(32, 56, 'Group Counseling', 'Would like help coping after a family loss.', 'Female', '25-35', 'Online', NULL, 'Scheduled', '2026-10-21 05:00:00'),
(33, 57, 'Individual Counseling', NULL, 'Male', '45-55', 'In-Person', 'Would like a therapist familiar with college students.', 'Closed', '2026-09-27 04:00:00'),
(34, 58, 'Family Counseling', NULL, NULL, '35-45', 'In-Person', 'Prefers a therapist who has worked with families.', 'In Review', '2026-10-28 17:00:00'),
(35, 59, 'Couples Counseling', NULL, NULL, '45-55', 'Either', 'Prefers someone with couples experience.', 'Scheduled', '2026-09-12 10:00:00');

# Preferred appointment slots for each request
INSERT INTO RequestPreferredSlot (SlotID, RequestID, PreferredDate, PreferredTime) VALUES
(1, 1, '2026-09-25', '09:00:00'),
(2, 1, '2026-09-28', '16:30:00'),
(3, 2, '2026-11-02', '13:30:00'),
(4, 2, '2026-10-26', '16:00:00'),
(5, 3, '2026-10-05', '12:30:00'),
(6, 4, '2026-10-15', '09:00:00'),
(7, 5, '2026-10-28', '13:00:00'),
(8, 5, '2026-10-20', '11:30:00'),
(9, 6, '2026-09-30', '15:00:00'),
(10, 7, '2026-09-23', '15:30:00'),
(11, 7, '2026-09-14', '12:00:00'),
(12, 8, '2026-10-22', '13:30:00'),
(13, 8, '2026-10-12', '14:30:00'),
(14, 9, '2026-11-02', '16:00:00'),
(15, 9, '2026-10-22', '14:00:00'),
(16, 10, '2026-10-13', '16:00:00'),
(17, 11, '2026-09-28', '13:00:00'),
(18, 12, '2026-10-20', '15:00:00'),
(19, 13, '2026-09-28', '15:00:00'),
(20, 14, '2026-09-25', '12:00:00'),
(21, 15, '2026-10-20', '16:00:00'),
(22, 15, '2026-11-02', '16:00:00'),
(23, 16, '2026-11-13', '09:00:00'),
(24, 17, '2026-10-29', '12:30:00'),
(25, 18, '2026-09-11', '16:00:00'),
(26, 19, '2026-10-13', '13:30:00'),
(27, 19, '2026-10-19', '12:30:00'),
(28, 20, '2026-09-17', '15:00:00'),
(29, 21, '2026-10-26', '16:30:00'),
(30, 22, '2026-10-27', '11:30:00'),
(31, 22, '2026-11-05', '09:30:00'),
(32, 23, '2026-11-04', '16:00:00'),
(33, 23, '2026-11-12', '10:30:00'),
(34, 24, '2026-10-26', '15:30:00'),
(35, 24, '2026-10-26', '15:30:00'),
(36, 25, '2026-10-19', '09:30:00'),
(37, 26, '2026-11-16', '13:30:00'),
(38, 27, '2026-10-09', '10:00:00'),
(39, 27, '2026-10-07', '11:00:00'),
(40, 28, '2026-09-11', '16:00:00'),
(41, 29, '2026-09-18', '16:00:00'),
(42, 29, '2026-09-22', '09:30:00'),
(43, 30, '2026-10-20', '09:00:00'),
(44, 31, '2026-09-22', '09:00:00'),
(45, 32, '2026-11-06', '15:30:00'),
(46, 33, '2026-10-05', '13:00:00'),
(47, 33, '2026-10-09', '12:30:00'),
(48, 34, '2026-11-17', '13:30:00'),
(49, 34, '2026-11-11', '15:00:00'),
(50, 35, '2026-10-01', '16:00:00');

# Reasons selected on each request (ReasonID 8 = Other, with a description)
INSERT INTO RequestReason (RequestID, ReasonID, OtherDescription) VALUES
(1, 7, NULL),
(2, 1, NULL),
(3, 7, NULL),
(4, 5, NULL),
(4, 1, NULL),
(5, 3, NULL),
(6, 3, NULL),
(6, 4, NULL),
(7, 2, NULL),
(8, 7, NULL),
(9, 4, NULL),
(9, 1, NULL),
(10, 7, NULL),
(10, 8, 'Caring for an aging parent'),
(11, 1, NULL),
(11, 4, NULL),
(12, 3, NULL),
(12, 8, 'Questions about parenting after divorce'),
(13, 3, NULL),
(14, 4, NULL),
(15, 4, NULL),
(16, 2, NULL),
(17, 1, NULL),
(17, 3, NULL),
(18, 6, NULL),
(18, 3, NULL),
(19, 5, NULL),
(19, 4, NULL),
(20, 5, NULL),
(20, 3, NULL),
(21, 6, NULL),
(21, 5, NULL),
(22, 4, NULL),
(23, 3, NULL),
(23, 5, NULL),
(24, 1, NULL),
(25, 1, NULL),
(26, 3, NULL),
(27, 6, NULL),
(28, 2, NULL),
(28, 6, NULL),
(28, 8, 'Adjusting to a new job'),
(29, 5, NULL),
(29, 2, NULL),
(29, 8, 'Difficulty sleeping during exam periods'),
(30, 3, NULL),
(30, 8, 'Communication difficulties after relocation'),
(31, 1, NULL),
(32, 4, NULL),
(32, 6, NULL),
(33, 6, NULL),
(33, 2, NULL),
(34, 5, NULL),
(34, 8, 'Caring for an aging parent'),
(35, 7, NULL),
(35, 3, NULL);

# Appointments: 36 past (Sept 14 - Oct 30, 2026) and 12 upcoming in November 2026
INSERT INTO Appointment (AppointmentID, ClientID, TherapistID, AppointmentDateTime, AppointmentType, MeetingLocation, AppointmentStatus, CreatedBy, CreatedAt) VALUES
(1, 31, 19, '2026-09-14 10:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1007', 'Completed', 4, '2026-09-07 12:00:00'),
(2, 52, 21, '2026-09-15 12:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1014', 'No-Show', 6, '2026-09-03 13:00:00'),
(3, 55, 20, '2026-09-16 10:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1021', 'Completed', 6, '2026-09-04 09:00:00'),
(4, 42, 15, '2026-09-17 12:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1028', 'Completed', 8, '2026-09-07 13:00:00'),
(5, 44, 16, '2026-09-17 15:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1035', 'Completed', 7, '2026-09-02 16:00:00'),
(6, 52, 16, '2026-09-21 09:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1042', 'Cancelled', 6, '2026-09-02 15:00:00'),
(7, 59, 23, '2026-09-21 15:00:00', 'In-Person', 'Center of Hope - Room 4', 'Completed', 4, '2026-09-13 12:00:00'),
(8, 37, 17, '2026-09-22 11:00:00', 'In-Person', 'Center of Hope - Room 1', 'Completed', 6, '2026-09-10 09:00:00'),
(9, 44, 16, '2026-09-22 13:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1063', 'Completed', 8, '2026-09-03 16:00:00'),
(10, 53, 21, '2026-09-22 13:00:00', 'In-Person', 'Center of Hope - Room 3', 'Completed', 6, '2026-09-07 15:00:00'),
(11, 38, 16, '2026-09-24 14:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1077', 'Completed', 4, '2026-09-06 15:00:00'),
(12, 42, 16, '2026-09-28 09:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1084', 'Completed', 6, '2026-09-09 14:00:00'),
(13, 27, 17, '2026-10-01 11:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1091', 'Completed', 7, '2026-09-23 08:00:00'),
(14, 30, 18, '2026-10-01 15:00:00', 'In-Person', 'Center of Hope - Room 1', 'Completed', 4, '2026-09-16 15:00:00'),
(15, 28, 13, '2026-10-05 10:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1105', 'Completed', 5, '2026-09-28 08:00:00'),
(16, 44, 13, '2026-10-05 14:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1112', 'Completed', 4, '2026-09-04 13:00:00'),
(17, 25, 19, '2026-10-05 14:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1119', 'Completed', 4, '2026-09-18 13:00:00'),
(18, 34, 19, '2026-10-06 14:00:00', 'In-Person', 'Center of Hope - Room 4', 'Completed', 7, '2026-09-30 14:00:00'),
(19, 27, 24, '2026-10-07 11:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1133', 'Completed', 5, '2026-09-23 08:00:00'),
(20, 51, 13, '2026-10-07 15:00:00', 'In-Person', 'Center of Hope - Room 1', 'Cancelled', 5, '2026-10-01 16:00:00'),
(21, 35, 20, '2026-10-08 12:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1147', 'Completed', 7, '2026-09-21 11:00:00'),
(22, 42, 23, '2026-10-09 09:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1154', 'Completed', 4, '2026-09-08 13:00:00'),
(23, 31, 14, '2026-10-09 10:00:00', 'In-Person', 'Center of Hope - Room 2', 'Completed', 6, '2026-09-06 13:00:00'),
(24, 57, 14, '2026-10-12 10:00:00', 'In-Person', 'Center of Hope - Room 1', 'Completed', 8, '2026-09-28 08:00:00'),
(25, 34, 19, '2026-10-12 11:00:00', 'In-Person', 'Center of Hope - Room 4', 'Completed', 5, '2026-09-30 13:00:00'),
(26, 38, 13, '2026-10-12 14:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1182', 'No-Show', 7, '2026-09-06 18:00:00'),
(27, 35, 21, '2026-10-13 16:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1189', 'Completed', 6, '2026-09-21 10:00:00'),
(28, 45, 21, '2026-10-14 15:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1196', 'Completed', 4, '2026-10-05 16:00:00'),
(29, 43, 17, '2026-10-15 14:00:00', 'In-Person', 'Center of Hope - Room 1', 'Cancelled', 4, '2026-10-04 13:00:00'),
(30, 44, 13, '2026-10-16 12:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1210', 'Completed', 7, '2026-09-04 15:00:00'),
(31, 54, 23, '2026-10-19 14:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1217', 'Completed', 8, '2026-10-13 17:00:00'),
(32, 27, 19, '2026-10-23 10:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1224', 'Completed', 5, '2026-09-22 11:00:00'),
(33, 28, 19, '2026-10-26 14:00:00', 'In-Person', 'Center of Hope - Room 4', 'Completed', 6, '2026-09-30 09:00:00'),
(34, 44, 16, '2026-10-27 11:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1238', 'Completed', 5, '2026-09-04 16:00:00'),
(35, 55, 24, '2026-10-27 15:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1245', 'Completed', 7, '2026-09-04 06:00:00'),
(36, 31, 24, '2026-10-29 11:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1252', 'Completed', 5, '2026-09-08 10:00:00'),
(37, 53, 21, '2026-11-02 10:00:00', 'In-Person', 'Center of Hope - Room 1', 'Scheduled', 8, '2026-09-06 14:00:00'),
(38, 30, 16, '2026-11-02 12:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1266', 'Scheduled', 4, '2026-09-16 13:00:00'),
(39, 48, 14, '2026-11-02 15:00:00', 'In-Person', 'Center of Hope - Room 2', 'Scheduled', 6, '2026-10-21 16:00:00'),
(40, 52, 23, '2026-11-03 10:00:00', 'In-Person', 'Center of Hope - Room 3', 'Scheduled', 7, '2026-09-02 13:00:00'),
(41, 59, 18, '2026-11-03 15:00:00', 'In-Person', 'Center of Hope - Room 4', 'Scheduled', 4, '2026-09-15 13:00:00'),
(42, 56, 24, '2026-11-04 10:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1294', 'Scheduled', 7, '2026-10-24 06:00:00'),
(43, 28, 21, '2026-11-12 11:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1301', 'Scheduled', 8, '2026-09-28 10:00:00'),
(44, 55, 16, '2026-11-16 08:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1308', 'Scheduled', 6, '2026-09-04 07:00:00'),
(45, 35, 20, '2026-11-20 09:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1315', 'Scheduled', 4, '2026-09-21 10:00:00'),
(46, 53, 17, '2026-11-20 10:00:00', 'In-Person', 'Center of Hope - Room 4', 'Scheduled', 5, '2026-09-07 15:00:00'),
(47, 30, 20, '2026-11-20 11:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1329', 'Scheduled', 5, '2026-09-15 15:00:00'),
(48, 40, 13, '2026-11-20 16:00:00', 'Online', 'https://meet.centerofhope.example.com/session-1336', 'Scheduled', 5, '2026-11-08 15:00:00');

# Invoices for completed appointments (insurance covers 80% when the client has eligible coverage)
INSERT INTO Invoice (InvoiceID, AppointmentID, InsuranceID, IssueDateTime, TotalAmount, InsuranceAmount, PatientAmount, PaymentStatus) VALUES
(1, 1, 7, '2026-09-14 12:00:00', '120.00', '96.00', '24.00', 'Waived'),
(2, 3, 31, '2026-09-16 11:00:00', '150.00', '120.00', '30.00', 'Paid'),
(3, 4, NULL, '2026-09-17 13:00:00', '120.00', NULL, '120.00', 'Paid'),
(4, 5, 20, '2026-09-17 18:00:00', '120.00', '96.00', '24.00', 'Overdue'),
(5, 7, NULL, '2026-09-21 18:00:00', '150.00', NULL, '150.00', 'Paid'),
(6, 8, NULL, '2026-09-22 12:00:00', '150.00', NULL, '150.00', 'Overdue'),
(7, 9, 20, '2026-09-22 15:00:00', '120.00', '96.00', '24.00', 'Paid'),
(8, 10, 29, '2026-09-22 14:00:00', '120.00', '96.00', '24.00', 'Overdue'),
(9, 11, NULL, '2026-09-24 15:00:00', '120.00', NULL, '120.00', 'Overdue'),
(10, 12, NULL, '2026-09-28 11:00:00', '100.00', NULL, '100.00', 'Paid'),
(11, 13, NULL, '2026-10-01 13:00:00', '150.00', NULL, '150.00', 'Paid'),
(12, 14, 6, '2026-10-01 17:00:00', '100.00', '80.00', '20.00', 'Overdue'),
(13, 15, 4, '2026-10-05 12:00:00', '100.00', '80.00', '20.00', 'Paid'),
(14, 16, 20, '2026-10-05 17:00:00', '100.00', '80.00', '20.00', 'Waived'),
(15, 17, 1, '2026-10-05 17:00:00', '100.00', '80.00', '20.00', 'Partially Paid'),
(16, 18, 10, '2026-10-06 16:00:00', '150.00', '120.00', '30.00', 'Paid'),
(17, 19, NULL, '2026-10-07 13:00:00', '150.00', NULL, '150.00', 'Paid'),
(18, 21, 11, '2026-10-08 14:00:00', '120.00', '96.00', '24.00', 'Waived'),
(19, 22, NULL, '2026-10-09 10:00:00', '150.00', NULL, '150.00', 'Paid'),
(20, 23, 7, '2026-10-09 12:00:00', '100.00', '80.00', '20.00', 'Overdue'),
(21, 24, NULL, '2026-10-12 12:00:00', '150.00', NULL, '150.00', 'Unpaid'),
(22, 25, 10, '2026-10-12 12:00:00', '150.00', '120.00', '30.00', 'Paid'),
(23, 27, 11, '2026-10-13 18:00:00', '150.00', '120.00', '30.00', 'Unpaid'),
(24, 28, 21, '2026-10-14 16:00:00', '150.00', '120.00', '30.00', 'Unpaid'),
(25, 30, 20, '2026-10-16 13:00:00', '150.00', '120.00', '30.00', 'Unpaid'),
(26, 31, 30, '2026-10-19 16:00:00', '120.00', '96.00', '24.00', 'Paid'),
(27, 32, NULL, '2026-10-23 13:00:00', '120.00', NULL, '120.00', 'Unpaid'),
(28, 33, 4, '2026-10-26 16:00:00', '120.00', '96.00', '24.00', 'Paid'),
(29, 34, 20, '2026-10-27 13:00:00', '100.00', '80.00', '20.00', 'Unpaid'),
(30, 35, 31, '2026-10-27 18:00:00', '100.00', '80.00', '20.00', 'Paid'),
(31, 36, 7, '2026-10-29 13:00:00', '120.00', '96.00', '24.00', 'Unpaid');

# Referrals to outside providers
INSERT INTO Referral (ReferralID, ClientID, ProviderID, ReferralType, ReferralStatus, ReferralDate, FollowUpDate, CreatedBy) VALUES
(1, 64, 6, 'Psychiatric Evaluation', 'Accepted', '2026-09-25', NULL, 9),
(2, 39, 2, 'Substance Use Support', 'Pending', '2026-09-28', NULL, 12),
(3, 55, 6, 'Psychiatric Evaluation', 'Sent', '2026-10-07', '2026-10-28', 12),
(4, 53, 4, 'Support Group', 'Completed', '2026-10-09', '2026-10-23', 11),
(5, 50, 5, 'Crisis Stabilization', 'Sent', '2026-09-25', '2026-10-09', 10),
(6, 51, 2, 'Substance Use Support', 'Accepted', '2026-10-30', '2026-11-20', 10),
(7, 47, 5, 'Crisis Stabilization', 'Sent', '2026-09-25', '2026-10-09', 11),
(8, 61, 2, 'Substance Use Support', 'Accepted', '2026-09-29', '2026-10-27', 10),
(9, 45, 8, 'Medication Management', 'Accepted', '2026-09-23', NULL, 9),
(10, 26, 5, 'Crisis Stabilization', 'Accepted', '2026-10-09', '2026-10-30', 10),
(11, 25, 10, 'Substance Use Support', 'Sent', '2026-10-27', '2026-11-10', 10),
(12, 54, 1, 'Psychiatric Evaluation', 'Sent', '2026-10-29', '2026-11-26', 10),
(13, 60, 3, 'Primary Care Follow-up', 'Pending', '2026-09-30', '2026-10-14', 9),
(14, 41, 8, 'Medication Management', 'Sent', '2026-10-30', '2026-11-20', 11),
(15, 50, 7, 'Family Support Services', 'Accepted', '2026-10-29', NULL, 11),
(16, 32, 7, 'Family Support Services', 'Sent', '2026-10-12', '2026-11-09', 9),
(17, 59, 1, 'Psychiatric Evaluation', 'Sent', '2026-10-03', '2026-10-24', 9),
(18, 48, 9, 'Family Support Services', 'Pending', '2026-09-26', '2026-10-10', 12),
(19, 63, 4, 'Support Group', 'Completed', '2026-09-23', NULL, 12),
(20, 33, 8, 'Medication Management', 'Accepted', '2026-09-24', '2026-10-15', 12),
(21, 50, 4, 'Support Group', 'Accepted', '2026-09-26', '2026-10-10', 10),
(22, 39, 7, 'Family Support Services', 'Sent', '2026-09-25', '2026-10-16', 9),
(23, 36, 1, 'Psychiatric Evaluation', 'Accepted', '2026-10-07', '2026-10-28', 10),
(24, 43, 3, 'Primary Care Follow-up', 'Accepted', '2026-09-30', '2026-10-21', 9),
(25, 34, 10, 'Substance Use Support', 'Sent', '2026-09-28', '2026-10-26', 9),
(26, 56, 9, 'Family Support Services', 'Sent', '2026-10-15', NULL, 11),
(27, 60, 4, 'Support Group', 'Declined', '2026-10-24', '2026-11-07', 9),
(28, 46, 4, 'Support Group', 'Declined', '2026-10-03', '2026-10-31', 9),
(29, 41, 8, 'Medication Management', 'Declined', '2026-10-05', '2026-10-26', 12),
(30, 63, 5, 'Crisis Stabilization', 'Completed', '2026-10-16', '2026-11-13', 11);

# ---------------------------------------------------------------------
# 4. USEFUL QUERIES (read only)
# ---------------------------------------------------------------------

# Appointments with client, therapist and invoice status
SELECT a.AppointmentID, a.AppointmentDateTime, a.AppointmentType, a.AppointmentStatus,
       CONCAT(cu.FirstName, ' ', cu.LastName) AS Client,
       CONCAT(tu.FirstName, ' ', tu.LastName) AS Therapist,
       i.TotalAmount, i.PaymentStatus
FROM Appointment a
JOIN User cu ON cu.UserID = a.ClientID
JOIN User tu ON tu.UserID = a.TherapistID
LEFT JOIN Invoice i ON i.AppointmentID = a.AppointmentID
ORDER BY a.AppointmentDateTime;

# Upcoming scheduled appointments for each therapist
SELECT CONCAT(tu.FirstName, ' ', tu.LastName) AS Therapist,
       COUNT(*) AS UpcomingAppointments
FROM Appointment a
JOIN User tu ON tu.UserID = a.TherapistID
WHERE a.AppointmentStatus = 'Scheduled'
GROUP BY a.TherapistID, tu.FirstName, tu.LastName
ORDER BY UpcomingAppointments DESC;

# Therapists and their specializations
SELECT CONCAT(u.FirstName, ' ', u.LastName) AS Therapist, t.ServiceMode,
       GROUP_CONCAT(s.SpecializationName ORDER BY s.SpecializationName SEPARATOR ', ') AS Specializations
FROM Therapist t
JOIN User u ON u.UserID = t.TherapistID
JOIN TherapistSpecialization ts ON ts.TherapistID = t.TherapistID
JOIN Specialization s ON s.SpecializationID = ts.SpecializationID
GROUP BY t.TherapistID, u.FirstName, u.LastName, t.ServiceMode;

# Outstanding balances by client (unpaid, overdue or partially paid invoices)
SELECT CONCAT(cu.FirstName, ' ', cu.LastName) AS Client,
       SUM(i.PatientAmount) AS AmountOwed
FROM Invoice i
JOIN Appointment a ON a.AppointmentID = i.AppointmentID
JOIN User cu ON cu.UserID = a.ClientID
WHERE i.PaymentStatus IN ('Unpaid', 'Overdue', 'Partially Paid')
GROUP BY a.ClientID, cu.FirstName, cu.LastName
ORDER BY AmountOwed DESC;

# Open requests that still need to be scheduled, with the reasons given
SELECT r.RequestID, CONCAT(cu.FirstName, ' ', cu.LastName) AS Client, r.ServiceType,
       r.PreferredSessionFormat, r.RequestStatus,
       GROUP_CONCAT(rs.ReasonName ORDER BY rs.ReasonName SEPARATOR ', ') AS Reasons
FROM Request r
JOIN User cu ON cu.UserID = r.ClientID
JOIN RequestReason rr ON rr.RequestID = r.RequestID
JOIN Reason rs ON rs.ReasonID = rr.ReasonID
WHERE r.RequestStatus IN ('Submitted', 'In Review')
GROUP BY r.RequestID, cu.FirstName, cu.LastName, r.ServiceType, r.PreferredSessionFormat, r.RequestStatus;

# Referrals by provider and status
SELECT p.ReferralProviderName AS Provider, rf.ReferralStatus, COUNT(*) AS Referrals
FROM Referral rf
JOIN ReferralProvider p ON p.ProviderID = rf.ProviderID
GROUP BY p.ProviderID, p.ReferralProviderName, rf.ReferralStatus
ORDER BY p.ReferralProviderName, rf.ReferralStatus;