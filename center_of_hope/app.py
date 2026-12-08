# Center of Hope Counseling - main file. Run from the counseling_mis folder with:
#     streamlit run center_of_hope/app.py
import streamlit as st
st.set_page_config(page_title='Center of Hope Counseling',layout='wide',initial_sidebar_state='expanded')
from common import *
from login_page import show_login
from client_portal import client_portal
from therapist_portal import therapist_portal
from intake_portal import intake_portal
from referral_portal import referral_portal
from admin_portal import init_admin, administrator_portal

# ---------- Page design (colors, cards, tables) ----------
st.markdown('''<style>
.stApp{background:#f5f8fa;color:#334155} h1,h2,h3{color:#0f766e!important} [data-testid=stSidebar]{background:white;border-right:1px solid #e2e8f0;min-width:240px} [data-testid=stHeader]{background:transparent} .block-container{padding:2.5rem 2rem;max-width:1550px} [data-testid=stVerticalBlockBorderWrapper]{background:white;border:1px solid #e5eaf0;border-radius:16px;box-shadow:0 7px 20px #0f766e09;padding:12px} .stButton button{border-radius:10px} .stButton button[kind=primary],.stFormSubmitButton button[kind=primary]{background:#0f766e;color:white;border-color:#0f766e} input,textarea{background:white!important} table{width:100%;border-collapse:collapse;background:white;font-size:14px} th,td{text-align:left;padding:17px 12px;border-bottom:1px solid #e2e8f0} th{background:#f5f8fa;color:#64748b;font-weight:600} .brand{font-weight:bold;color:#0f766e;font-size:18px;line-height:1.25} .heart{display:inline-block;background:#0f766e;color:white;border-radius:10px;padding:8px;margin-right:8px} .pill{border-radius:20px;padding:4px 9px;font-size:12px;font-weight:600} small{color:#64748b} </style>''',unsafe_allow_html=True)
# ---------- Dates: same text size as the other fields on every page ----------
st.markdown('<style>[data-testid=stDateInput] :not([data-testid=stWidgetLabel],[data-testid=stWidgetLabel] *){font-size:16px!important;font-family:"Inter",sans-serif!important;color:#1e293b;text-transform:uppercase!important} [data-testid=stDateInput] input::placeholder{color:#94a3b8!important;text-transform:uppercase!important}</style>',unsafe_allow_html=True)
# ---------- Session setup ----------
if 'accounts' not in S:
    demo=account(DEFAULT.copy(),'Demo123!',True);demo['requests']=requests.copy();demo['insurances']=[dict(provider='Northwind Health',plan='PPO Plus',start=date(2026,1,1),end=date(2026,12,31),amount='$245.00',status='Eligible'),dict(provider='Summit Mutual',plan='HMO Select',start=date(2025,1,1),end=date(2025,12,31),amount='$198.00',status='Not Eligible')];S.accounts={DEFAULT['email']:demo}
if 'route' not in S:S.route='Login'
if 'user' not in S:S.user=None
if 'draft' not in S:S.draft={}
if 'step' not in S:S.step=0

init_admin()

# ---------- Not logged in: show Login / Create Account ----------
if S.user is None:
    show_login()

# ---------- Logged in: open the portal for the user's role ----------
if S.get('role')=='Administrator':administrator_portal()
if S.get('role')=='Intake Staff':intake_portal()
if S.get('role')=='Referral Coordinator':referral_portal()
if S.get('role')=='Therapist':therapist_portal()
client_portal()
