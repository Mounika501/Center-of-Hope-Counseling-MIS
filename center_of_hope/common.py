# Shared helpers used by every page: database imports, sample data, small UI helpers.
import streamlit as st
from datetime import date, time
import hashlib, secrets, re, html
# ---------- DATABASE: use db.py and auth.py from the main counseling_mis folder ----------
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from auth import login as db_login, register_client
from db import query, execute, transaction
S=st.session_state
TEAL='#0f766e'
# ---------- Countries, phone codes and states/provinces used on every portal ----------
COUNTRIES=['USA','Canada']
PHONE_CODES=['+1']  # USA and Canada both use +1
US_STATES=['AL','AK','AZ','AR','CA','CO','CT','DE','DC','FL','GA','HI','ID','IL','IN','IA','KS','KY','LA','ME','MD','MA','MI','MN','MS','MO','MT','NE','NV','NH','NJ','NM','NY','NC','ND','OH','OK','OR','PA','RI','SC','SD','TN','TX','UT','VT','VA','WA','WV','WI','WY']
CA_PROVINCES=['AB','BC','MB','NB','NL','NS','NT','NU','ON','PE','QC','SK','YT']
REGIONS={'USA':US_STATES,'Canada':CA_PROVINCES}
ALL_STATES=US_STATES+CA_PROVINCES
def norm_country(c):return {'USA':'USA','US':'USA','United States':'USA','Canada':'Canada','CA':'Canada'}.get((c or '').strip(),None)
def postal_ok(country,z):return bool(re.fullmatch(r'\d{5}(-\d{4})?' if country=='USA' else r'[A-Za-z]\d[A-Za-z][ -]?\d[A-Za-z]\d',(z or '').strip()))
def state_error(country,s):
    if not s:return 'State / Province is required.'
    if country in REGIONS and s not in REGIONS[country]:return f'{s} is not a {"state in the USA" if country=="USA" else "province or territory in Canada"}.'
    return None

DEFAULT=dict(first='Jordan',last='Miller',email='jordan.miller@example.com',dob=date(1994,4,12),gender='Female',address='123 Example Street, Apt 4',city='Mount Pleasant',state='MI',zip='48858',country='USA',phone='+1 (555) 010-9921',contact='Email')
def password_hash(p,salt): return hashlib.pbkdf2_hmac('sha256',p.encode(),bytes.fromhex(salt),200000).hex()
def account(profile,pw,demo=False):
    salt=secrets.token_hex(16)
    return dict(profile=profile,salt=salt,pw=password_hash(pw,salt),demo=demo,requests=[],insurances=[])
requests=[['#1052','Family Counseling','In-Person','No Preference','Any age group','Nov 1, 2026','Submitted'],['#1048','Individual Counseling','Online','Female','35–45','Oct 29, 2026','In Review'],['#1031','Individual Counseling','In-Person','No Preference','Any age group','Oct 12, 2026','Scheduled'],['#1017','Couples Counseling','Either','No Preference','Any age group','Sep 21, 2026','Closed'],['#1009','Individual Counseling','Online','Male','25–35','Aug 30, 2026','Closed']]
PAGES=['Request Counseling','My Requests','My Appointments','My Insurances','My Referrals','My Profile']
def go(p): S.route=p;st.rerun()
def brand():st.markdown('<div class="brand"><span class="heart">♡</span>Center of Hope Counseling</div>',unsafe_allow_html=True)
def heading(t,d):st.markdown(f'<div class="pg-title">{html.escape(t)}</div><div class="pg-sub">{html.escape(d)}</div>',unsafe_allow_html=True)
def btn(t,key=None,primary=False):return st.button(t,key=key,type='primary' if primary else 'secondary')
def profile_fields(p,prefix):
    a,b,c=st.columns(3); first=a.text_input('First Name *',p.get('first',''),key=prefix+'first');last=b.text_input('Last Name *',p.get('last',''),key=prefix+'last');email=c.text_input('Email *',p.get('email',''),key=prefix+'email',placeholder='name@example.com')
    if prefix=='reg':
        a,b=st.columns(2);pw=a.text_input('Password *',type='password');confirm=b.text_input('Confirm Password *',type='password')
    else:pw=confirm=''
    st.divider();st.subheader('Personal Information');a,b=st.columns(2);dob=a.date_input('Date of Birth *',p.get('dob'),min_value=date(1900,1,1),max_value=date.today(),format='MM/DD/YYYY',key=prefix+'dob');gender=b.selectbox('Gender *',['Female','Male','Non-binary','Prefer not to say'],index=['Female','Male','Non-binary','Prefer not to say'].index(p['gender']) if p.get('gender') else None,key=prefix+'gender',placeholder='Select gender');address=st.text_input('Street Address *',p.get('address',''),key=prefix+'address',placeholder='Street address, apartment or unit');a,b,c=st.columns(3);city=a.text_input('City *',p.get('city',''),key=prefix+'city');state=b.text_input('State *',p.get('state',''),key=prefix+'state');zipc=c.text_input('ZIP Code *',p.get('zip',''),key=prefix+'zip');a,b,c=st.columns(3);country=a.selectbox('Country *',COUNTRIES,index=COUNTRIES.index(p['country']) if p.get('country') in COUNTRIES else None,key=prefix+'country');phone=b.text_input('Phone Number *',p.get('phone',''),key=prefix+'phone',placeholder='+1 (555) 000-0000');contact=c.selectbox('Preferred Contact Method',['Email','Phone','Text'],index=['Email','Phone','Text'].index(p.get('contact','Email')),key=prefix+'contact');return dict(first=first,last=last,email=email.strip().lower(),dob=dob,gender=gender,address=address,city=city,state=state,zip=zipc,country=country,phone=phone,contact=contact),pw,confirm
def valid(p):return all(p.values()) and bool(re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',p['email'])) and len(re.sub(r'\D','',p['phone']))>=10 and p['country'] in COUNTRIES and not state_error(p['country'],p['state']) and postal_ok(p['country'],p['zip'])
def pill(v):
    bg,fg={'Scheduled':('#dcfce7','#166534'),'Completed':('#dcfce7','#166534'),'Eligible':('#dcfce7','#166534'),'In Review':('#e0f2fe','#075985'),'Accepted':('#e0f2fe','#075985'),'Pending':('#fef3c7','#92400e'),'Declined':('#fee2e2','#991b1b'),'Cancelled':('#fee2e2','#991b1b'),'Not Eligible':('#fee2e2','#991b1b')}.get(v,('#eef2f7','#334155'));return f'<span class="pill" style="background:{bg};color:{fg}">{html.escape(v)}</span>'
def table(headers,rows,status_col):
    def cell(v):return html.escape(str(v)).replace('\n','<br>')
    st.markdown('<table><thead><tr>'+''.join('<th>'+cell(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+(pill(v) if i==status_col else cell(v))+'</td>' for i,v in enumerate(r))+'</tr>' for r in rows)+'</tbody></table>',unsafe_allow_html=True)
def filters(options,key):return st.radio('Status',options,horizontal=True,label_visibility='collapsed',key=key)
def fmt(d):return d.strftime('%b %d, %Y').replace(' 0',' ')

# ---------- DATABASE: load a client's real data from MySQL ----------
def load_client_account(user_id):
    u=query("SELECT u.FirstName,u.LastName,u.Email,c.* FROM User u JOIN Client c ON c.ClientID=u.UserID WHERE u.UserID=%s",(user_id,))[0]
    country=norm_country(u['Country']) or 'USA'
    gender=u['Gender'] if u['Gender'] in ['Female','Male','Non-binary','Prefer not to say'] else 'Prefer not to say'
    profile=dict(first=u['FirstName'],last=u['LastName'],email=u['Email'],dob=u['DateOfBirth'],gender=gender,address=u['Street'],city=u['City'],state=u['State'],zip=u['ZipCode'],country=country,phone=u['PhoneNumber'],contact=u['PreferredContactMethod'] or 'Email')
    reqs=query("SELECT * FROM Request WHERE ClientID=%s ORDER BY SubmittedAt DESC",(user_id,))
    requests=[[f"#{r['RequestID']}",r['ServiceType'],r['PreferredSessionFormat'],r['PreferredTherapistGender'] or 'No Preference',r['PreferredTherapistAgeGroup'] or 'Any age group',fmt(r['SubmittedAt']),r['RequestStatus']] for r in reqs]
    ins=query("SELECT * FROM Insurance WHERE ClientID=%s ORDER BY InsuranceID",(user_id,))
    insurances=[dict(id=i['InsuranceID'],provider=i['ProviderName'],plan=i['PlanName'],start=i['CoverageStartDate'],end=i['CoverageEndDate'],amount=f"${i['Coverage']:.2f}" if i['Coverage'] is not None else 'Not yet verified',status=i['EligibilityStatus']) for i in ins]
    return dict(profile=profile,salt='',pw='',demo=False,requests=requests,insurances=insurances,db_id=user_id)

# ---------- Shared look for every logged-in page (sidebar, titles, cards) ----------
PORTAL_CSS='''<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
.stApp :is(p,label,input,textarea,th,td,button,.pg-title,.pg-sub,.sb-brand,.sb-user,.stp,.tb-h,.tb-c,.rv-t,.rv-l,.rv-v,.note,.req,.sec){font-family:'Inter',sans-serif!important}
[data-testid=stSidebar]{background:#fff;border-right:1px solid #e2e8f0}
.sb-brand{display:flex;align-items:center;gap:12px;color:#0f766e;font-size:17px;font-weight:600;line-height:1.25;margin-bottom:22px}
.sb-logo{background:#0f766e;color:#fff;min-width:44px;height:44px;border-radius:11px;display:flex;align-items:center;justify-content:center;font-size:24px}
.sb-user{background:#f0faf8;border-radius:10px;padding:16px;margin-bottom:22px;color:#0f766e;font-weight:600;font-size:16px}
.sb-user span{display:block;color:#475569;font-weight:400;font-size:14px;margin-top:6px}
[data-testid=stSidebar] .stButton button{justify-content:flex-start!important;background:transparent!important;border:none!important;box-shadow:none!important;color:#475569!important;padding:10px 14px}
[data-testid=stSidebar] .stButton button > div{justify-content:flex-start!important}
[data-testid=stSidebar] .stButton button p{font-size:16px!important}
[data-testid=stSidebar] .stButton button:hover{background:#f0fdfa!important;color:#0f766e!important}
[data-testid=stSidebar] .stButton :is(button[kind=primary],button[data-testid=stBaseButton-primary]){background:#e6f7f4!important;color:#0f766e!important}
[data-testid=stSidebar] .stButton :is(button[kind=primary],button[data-testid=stBaseButton-primary]) p{font-weight:600}
.st-key-logout button,.st-key-logout button p{color:#dc2626!important}
.pg-title{color:#0f766e;font-size:38px;font-weight:700;line-height:1.2}
.pg-sub{color:#64748b;font-size:18px;margin:6px 0 22px}
.sec{color:#0f766e;font-size:20px;font-weight:600;margin:2px 0 6px}
.req{color:#64748b;font-size:15px}
.st-key-pillbar [role=radiogroup]{gap:10px}
.st-key-pillbar [role=radiogroup] label{border:1px solid #e2e8f0;border-radius:10px;padding:8px 18px;background:#fff;margin:0}
.st-key-pillbar [role=radiogroup] label > div:first-child{display:none}
.st-key-pillbar [role=radiogroup] label p{font-size:16px;color:#475569}
.st-key-pillbar [role=radiogroup] label:has(input:checked){background:#e6f7f4;border-color:#e6f7f4}
.st-key-pillbar [role=radiogroup] label:has(input:checked) p{color:#0f766e;font-weight:600}
.st-key-newreq{align-items:flex-end}
.st-key-newreq button{background:#0f766e!important;border:none!important;height:46px;padding:0 20px;border-radius:10px!important}
.st-key-newreq button p{color:#fff;font-size:16px!important;font-weight:600}
:is(.st-key-req_table,.st-key-rc_card){background:#fff;border-radius:16px;box-shadow:0 6px 24px rgba(15,23,42,0.06);padding:10px 28px 16px}
.st-key-rc_card{padding:24px 28px 18px}
.st-key-req_table hr{margin:0!important;border-color:#eef2f6}
.tb-h{color:#64748b;font-size:15px;font-weight:500;padding:12px 0 4px}
.tb-c{color:#334155;font-size:16px}
.tb-c small{display:block;color:#94a3b8;font-size:13px}
.tb-foot{display:flex;justify-content:space-between;align-items:center;color:#64748b;font-size:15px;padding:12px 0 2px;font-family:'Inter',sans-serif}
.tb-pg span{display:inline-block;border:1px solid #e2e8f0;border-radius:8px;width:34px;height:34px;line-height:32px;text-align:center;color:#cbd5e1;margin:0 8px}
.st-key-req_table .stButton button{background:transparent!important;border:none!important;box-shadow:none!important}
.st-key-req_table .stButton button p{color:#0f766e;font-weight:600;font-size:16px!important}
.stp-row{display:flex;gap:12px;margin:0 0 20px}
.stp{flex:1;border:1px solid #e2e8f0;border-radius:10px;padding:12px 14px;display:flex;align-items:center;gap:10px;background:#fff;color:#475569;font-size:15px}
.stp b{min-width:24px;height:24px;border-radius:50%;border:1px solid #cbd5e1;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:500}
.stp.on{background:#e6f7f4;border-color:#e6f7f4;color:#0f766e;font-weight:600}
.stp.on b{background:#0f766e;color:#fff;border-color:#0f766e}
.st-key-rc_card [data-testid=stWidgetLabel] p{font-size:15px;color:#334155;font-weight:500}
.st-key-rc_card :is([data-baseweb=input],[data-baseweb=select] > div,[data-baseweb=textarea]){border:1px solid #cbd5e1!important;border-radius:8px!important;background:#fff!important}
.st-key-rc_card :is([data-baseweb=input] > div,textarea){background:#fff!important}
.st-key-rc_card hr{margin:10px 0!important;border-color:#e2e8f0}
.st-key-reasons [data-testid=stCheckbox]{width:100%;border:1px solid #e2e8f0;border-radius:8px;padding:9px 14px;background:#fff}
.st-key-reasons [data-testid=stCheckbox] label{width:100%}
.st-key-reasons [data-testid=stCheckbox]:has(input:checked){background:#ecfdf9;border-color:#0f766e}
.st-key-reasons [data-testid=stCheckbox]:has(input:checked) p{color:#0f766e;font-weight:600}
.st-key-service [role=radiogroup]{gap:10px;width:100%}
.st-key-service [role=radiogroup] label{width:100%;border:1px solid #e2e8f0;border-radius:8px;padding:9px 14px;margin:0;background:#fff}
.st-key-service [role=radiogroup] label:has(input:checked){background:#ecfdf9;border-color:#0f766e}
.st-key-service [role=radiogroup] label:has(input:checked) p{color:#0f766e;font-weight:600}
.st-key-slots .stButton button{background:transparent!important;border:none!important;box-shadow:none!important;color:#475569}
.st-key-add_slot button{border:1px solid #cbd5e1!important;background:#fff!important}
.st-key-add_slot button p{color:#0f766e;font-weight:600}
.note{background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:14px 16px;color:#475569;font-size:15px;margin-top:8px}
.note b{display:block;color:#0f766e;margin-bottom:4px}
[class*="st-key-rcard"]{border:1px solid #e2e8f0;border-radius:10px;padding:14px 16px}
[class*="st-key-redit"]{align-items:flex-end}
[class*="st-key-redit"] button{background:transparent!important;border:none!important;box-shadow:none!important;min-height:0;padding:0}
[class*="st-key-redit"] button p{color:#0f766e;font-weight:600;font-size:14px!important}
.rv-t{color:#0f766e;font-size:17px;font-weight:600}
.rv-l{color:#64748b;font-size:13px;margin-top:10px}
.rv-v{color:#334155;font-size:15px}
:is(.st-key-back_btn,.st-key-next_btn){align-items:flex-end}
.st-key-back_btn button{border:1px solid #cbd5e1!important;background:#fff!important;height:46px;border-radius:10px!important}
.st-key-back_btn button p{color:#0f766e;font-weight:600;font-size:16px!important}
.st-key-next_btn button{background:#0f766e!important;border:none!important;height:46px;border-radius:10px!important}
.st-key-next_btn button p{color:#fff;font-weight:600;font-size:16px!important}
</style>'''
def portal_css():st.markdown(PORTAL_CSS,unsafe_allow_html=True)
def sidebar_header(name,role):
    st.markdown(f'<div class="sb-brand"><div class="sb-logo">♡</div><div>Center of Hope<br>Counseling</div></div><div class="sb-user">{html.escape(name)}<span>{html.escape(role)}</span></div>',unsafe_allow_html=True)