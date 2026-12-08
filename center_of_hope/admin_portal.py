# Administrator pages: User Management, User Detail / Edit, Administrator User / View, Counseling Reasons, System Reports
# Layout and styling follow "Group 5 UI - Full Set" (administrator screens). Uses the shared styles from client_portal.py.
from common import *
from intake_portal import init_intake
from referral_portal import init_referrals

ROLES=['Client','Therapist','Intake Staff','Referral Coordinator','Administrator']
STATUSES=['Active','Inactive','Suspended']
SPECIALIZATIONS=['Anxiety or Stress','Depression or Low Mood','Relationship or Family Issues','Grief or Loss','Trauma-Related Concerns','Life Transitions or Adjustment','Self-Esteem or Personal Growth']
REPORTS=['Appointment Summary','Referral Summary','Therapist Summary','Client Summary']
REPORT_INFO={'Appointment Summary':'Appointment dates, clients, therapists, formats and statuses','Referral Summary':'Providers, follow-up dates and all five referral statuses',
             'Therapist Summary':'Current credentials, service modes and specializations','Client Summary':'Current contacts, insurance eligibility and all-time appointment counts'}
REPORT_HINT={'Appointment Summary':'Includes appointments dated within the selected range, including both start and end dates.',
             'Referral Summary':'Includes referrals whose ReferralDate falls within the selected range, including both dates. All five referral statuses are supported.',
             'Therapist Summary':'Current snapshot of all therapist records: credentials, service modes and specializations. No date filter applies.',
             'Client Summary':'Current client records and insurance eligibility; appointment counts are all-time. No date filter applies.'}
USERS_PER_PAGE=8
SEARCH_ICON='<div class="ad-sicon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></div>'
ROWS_PER_PAGE=10

# ---------- Sample data (also used by app.py and the other portals) ----------
def init_admin():
    init_intake();init_referrals()
    if 'reason_names' not in S:S.reason_names=['Anxiety or Stress','Depression or Low Mood','Relationship or Family Issues','Grief or Loss','Trauma-Related Concerns','Life Transitions or Adjustment','Self-Esteem or Personal Growth','Other']
    if 'therapist_profile' not in S:S.therapist_profile=dict(first='Emily',last='Carter',email='emily.carter@centerofhope.example',gender='Female',dob=date(1984,6,18),code='+1',phone='(555) 010-1182',license='MI-LPC-6401012846',mode='Both',special=['Anxiety or Stress','Life Transitions or Adjustment'])
    if 'admin_users' not in S:
        S.admin_users={}
        for i,n,e,r,d,s in [('U-102','Emily Carter','emily.carter@centerofhope.example','Therapist','Jan 6, 2026','Active'),('U-103','Marcus Reed','marcus.reed@centerofhope.example','Therapist','Jan 6, 2026','Active'),('U-104','Alex Lopez','alex.lopez@centerofhope.example','Intake Staff','Jan 8, 2026','Active'),('U-105','Nina Brooks','nina.brooks@centerofhope.example','Referral Coordinator','Jan 8, 2026','Active'),('U-101','Dana Hayes','dana.hayes@centerofhope.example','Administrator','Jan 2, 2026','Active'),('1008','Sam Patel','sam.patel@example.com','Client','Oct 29, 2026','Active'),('1012','Jordan Miller',DEFAULT['email'],'Client','Nov 1, 2026','Active'),('1003','Jamie Wilson','jamie.wilson@example.com','Client','Sep 10, 2026','Inactive')]:
            first,last=n.split(' ',1);S.admin_users[i]=dict(first=first,last=last,email=e,role=r,created=d,status=s)
        S.admin_users['U-103'].update(license='MI-LPC-6401013952',mode='In-Person',special=['Relationship or Family Issues'])
        S.admin_users['1008'].update(dob=date(1991,3,3),gender='Male',phone='+1 (555) 010-3340',contact='Email',address='88 Example Ave',city='Mount Pleasant',state='Michigan',zip='48858',country='United States')
    for e,u in S.accounts.items():
        if not any(v['email']==e for v in S.admin_users.values()):
            p=u['profile'];S.admin_users['NEW-'+e]=dict(first=p['first'],last=p['last'],email=e,role='Client',created=fmt(date.today()),status='Active')

ADMIN_CSS='''<style>
[class*="st-key-adfsel_"] [data-baseweb=select] > div{border:none!important;background-color:transparent!important;min-height:0!important;color:#64748b!important;font-size:15px!important;font-weight:500!important;cursor:pointer} 
[class*="st-key-adfsel_"] [data-baseweb=select] > div > div:first-child{padding-left:0!important} [class*="st-key-adfsel_"] [data-baseweb=select] > div{display:inline-flex!important;flex-wrap:nowrap!important;width:auto!important;max-width:100%;gap:2px} [class*="st-key-adfsel_"] [data-baseweb=select] > div > div:first-child{flex:0 1 auto!important;width:auto!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis} [class*="st-key-adfsel_"] [data-baseweb=select] > div *{white-space:nowrap} [class*="st-key-adfsel_"] [data-baseweb=select] > div > div:last-child{padding-left:0!important;flex:0 0 auto}
[class*="st-key-adcard"]{background:#fff;border-radius:16px;box-shadow:0 8px 28px rgba(15,23,42,0.06);padding:26px 30px 24px}
.st-key-ad_form [data-testid=stForm],[class*="st-key-adcard"] [data-testid=stForm]{border:none;padding:0;background:transparent}
[class*="st-key-adcard"] [data-testid=stWidgetLabel] p{font-size:16px!important;color:#334155;font-weight:500}
[class*="st-key-adcard"] :is([data-baseweb=input],[data-baseweb=select] > div){border:1px solid #cbd5e1!important;border-radius:8px!important;background:#fff!important;min-height:50px}
[class*="st-key-adcard"] :is([data-baseweb=input] > div,input){background:#fff!important;font-size:16px!important}
[class*="st-key-adcard"] input:disabled{background:#f8fafc!important;color:#334155!important;-webkit-text-fill-color:#334155!important}
[class*="st-key-adcard"] [data-baseweb=input]:has(input:disabled),[class*="st-key-adcard"] [data-baseweb=input]:has(input:disabled) > div{background:#f8fafc!important}
[class*="st-key-adcard"] hr{margin:12px 0!important;border-color:#e2e8f0}
.st-key-adrole [data-baseweb=select] > div{border:1px solid #cbd5e1!important;border-radius:10px!important;background:#fff!important;min-height:50px}
.st-key-adrole [data-baseweb=select] div{color:#0f766e!important;font-weight:600;font-size:16px}
.st-key-adrole *{font-size:16px!important;font-family:'Inter',sans-serif!important}
.ad-sicon{display:none} :is(.st-key-adsearch,.st-key-rsearch2) input{background-color:#fff!important;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%2364748b' stroke-width='2' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-3.5-3.5'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 14px center!important;background-size:20px 20px!important;padding-right:44px!important}
:is(.st-key-adsearch,.st-key-rsearch2) [data-baseweb=input]{border:1px solid #cbd5e1!important;border-radius:10px!important;background:#fff!important;min-height:50px}
:is(.st-key-adsearch,.st-key-rsearch2) :is([data-baseweb=input] > div,input){background-color:#fff!important;font-size:16px!important}
.st-key-adspecs{border:1px solid #cbd5e1;border-radius:10px;padding:16px 22px;gap:6px}
.st-key-adspecs [data-testid=stCheckbox] p{font-size:16px!important;color:#334155}
:is(.st-key-ad_back,.st-key-ad_add,.st-key-ad_save,.st-key-rs_save,.st-key-ad_dl){align-items:flex-end}
:is(.st-key-ad_back,.st-key-ad_cancel,.st-key-rs_cancel,.st-key-ad_dl) button{background:#fff!important;border:1px solid #cbd5e1!important;border-radius:10px!important;min-height:48px;padding:0 20px!important}
:is(.st-key-ad_back,.st-key-ad_cancel,.st-key-rs_cancel,.st-key-ad_dl) button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
:is(.st-key-ad_add,.st-key-ad_save,.st-key-rs_save,.st-key-ad_gen) button{background:#0f766e!important;border:none!important;border-radius:10px!important;min-height:50px;padding:0 22px!important}
:is(.st-key-ad_add,.st-key-ad_save,.st-key-rs_save,.st-key-ad_gen) button :is(p,span){color:#fff!important;font-size:16px!important;font-weight:600}
.st-key-ad_gen button{width:100%}
[class*="st-key-adtype_"]{background:#f8fafc;border-radius:10px;padding:14px 18px 16px;gap:2px}
[class*="st-key-adtype_"] .stButton button{background:transparent!important;border:none!important;box-shadow:none!important;padding:0!important;min-height:0;justify-content:flex-start}
[class*="st-key-adtype_"] .stButton button p{color:#0f766e!important;font-weight:600;font-size:17px!important}
.ad-tdesc{color:#64748b;font-size:15px;font-family:'Inter',sans-serif}
[data-testid=stHorizontalBlock]:has(.ad-pgtxt):not(:has(.cp-foot)){padding:0!important;justify-content:flex-end;gap:12px;flex-wrap:nowrap}
[data-testid=stHorizontalBlock]:has(.ad-pgtxt):not(:has(.cp-foot)) > [data-testid=stColumn]{flex:0 0 auto!important;width:auto!important;min-width:0!important}
[class*="st-key-adpg_"] .stButton button{background:#fff!important;border:1px solid #e2e8f0!important;border-radius:8px!important;width:36px!important;height:36px!important;min-height:36px!important;padding:0!important;box-shadow:none!important}
[class*="st-key-adpg_"] .stButton button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:500}
[class*="st-key-adpg_"] .stButton button:disabled{background:#fff!important;opacity:1}
[class*="st-key-adpg_"] .stButton button:disabled :is(p,span){color:#cbd5e1!important}
[data-testid=stHorizontalBlock]:has(.ad-pgtxt):not(:has(.cp-foot)){align-items:center!important}
[data-testid=stHorizontalBlock]:has(.ad-pgtxt):not(:has(.cp-foot)) > [data-testid=stColumn] > div{justify-content:center!important;height:36px}
[data-testid=stColumn]:has(> div .ad-pgtxt) :is([data-testid=stElementContainer],.element-container,[data-testid=stMarkdown],[data-testid=stMarkdownContainer]){margin:0!important;padding:0!important}
.ad-pgtxt{color:#64748b;font-size:15px;line-height:36px;height:36px;margin:0;text-align:center;font-family:'Inter',sans-serif;white-space:nowrap}
.st-key-tbl{padding-bottom:26px!important}
.ad-hint{color:#64748b;font-size:15px;font-family:'Inter',sans-serif;margin-top:2px}
.ad-sub{color:#64748b;font-size:16px;font-family:'Inter',sans-serif;margin-top:4px}
.ad-chip{display:inline-block;background:#e6f9f5;color:#0f766e;border-radius:8px;padding:4px 12px;font-size:14px;font-weight:600;margin-left:12px;vertical-align:middle;font-family:'Inter',sans-serif}
.ad-tiles{display:grid;gap:18px;margin:16px 32px 18px}
.ad-tile{background:#f8fafc;border-radius:10px;padding:16px 20px}
.ad-tile span{display:block;color:#64748b;font-size:14px;font-family:'Inter',sans-serif}
.ad-tile b{display:block;color:#0f766e;font-size:32px;font-weight:600;margin-top:4px;font-family:'Inter',sans-serif}
.ad-rec{color:#1e293b;font-size:16px;line-height:1.5;font-family:'Inter',sans-serif;margin-bottom:12px}
</style>'''

def fields_grid(items,cols=2):
    for k in range(0,len(items),cols):
        cs=st.columns(cols)
        for c,(label,value) in zip(cs,items[k:k+cols]):
            c.markdown(f'<div class="cp-l">{html.escape(label)}</div><div class="cp-v">{html.escape(str(value if value not in (None,"") else "—"))}</div>',unsafe_allow_html=True)

def pager(prefix,page_key,pages):
    y,z,w=st.columns([.5,1.1,.5],vertical_alignment='center')
    with y:
        with st.container(key=f'adpg_{prefix}_prev'):
            if st.button('‹',key=f'{prefix}_p',disabled=S[page_key]<=1):S[page_key]-=1;st.rerun()
    z.markdown(f'<div class="ad-pgtxt">Page {S[page_key]} of {pages}</div>',unsafe_allow_html=True)
    with w:
        with st.container(key=f'adpg_{prefix}_next'):
            if st.button('›',key=f'{prefix}_n',disabled=S[page_key]>=pages):S[page_key]+=1;st.rerun()

def foot(text,prefix,page_key,pages):
    x,y=st.columns([6,2.1],vertical_alignment='center')
    x.markdown(f'<div class="cp-foot" style="padding:6px 0">{html.escape(text)}</div>',unsafe_allow_html=True)
    with y:pager(prefix,page_key,pages)

def tiles(items):
    st.markdown(f'<div class="ad-tiles" style="grid-template-columns:repeat({len(items)},1fr)">'+''.join(f'<div class="ad-tile"><span>{html.escape(l)}</span><b>{v}</b></div>' for l,v in items)+'</div>',unsafe_allow_html=True)

def page_rows(rows,page_key,per_page):
    pages=max(1,-(-len(rows)//per_page));S[page_key]=min(max(S.get(page_key,1),1),pages)
    return rows[(S[page_key]-1)*per_page:S[page_key]*per_page],pages

# ---------- Loading users and reasons ----------
def load_db_users():
    users={}
    specs={}
    for r in query("SELECT ts.TherapistID,s.SpecializationName FROM TherapistSpecialization ts JOIN Specialization s ON s.SpecializationID=ts.SpecializationID",()):
        specs.setdefault(r['TherapistID'],[]).append(r['SpecializationName'])
    for u in query("SELECT u.UserID,u.FirstName,u.LastName,u.Email,u.AccountStatus,u.CreatedAt,u.IsClient,u.IsTherapist,u.IsIntakeStaff,u.IsReferralCoordinator,u.IsAdministrator,"
                   "c.DateOfBirth AS CDob,c.Gender AS CGender,c.Street,c.City,c.State,c.ZipCode,c.Country,c.CountryCode AS CCode,c.PhoneNumber AS CPhone,c.PreferredContactMethod,"
                   "t.Gender AS TGender,t.DateOfBirth AS TDob,t.CountryCode AS TCode,t.PhoneNumber AS TPhone,t.LicenseNumber,t.ServiceMode,"
                   "i.CountryCode AS ICode,i.WorkPhone AS IPhone,r.CountryCode AS RCode,r.WorkPhone AS RPhone "
                   "FROM User u LEFT JOIN Client c ON c.ClientID=u.UserID LEFT JOIN Therapist t ON t.TherapistID=u.UserID "
                   "LEFT JOIN IntakeStaff i ON i.IntakeStaffID=u.UserID LEFT JOIN ReferralCoordinator r ON r.ReferralCoordinatorID=u.UserID ORDER BY u.UserID",()):
        role=('Administrator' if u['IsAdministrator'] else 'Therapist' if u['IsTherapist'] else 'Intake Staff' if u['IsIntakeStaff'] else 'Referral Coordinator' if u['IsReferralCoordinator'] else 'Client')
        d=dict(id=str(u['UserID']),uid=u['UserID'],first=u['FirstName'],last=u['LastName'],email=u['Email'],role=role,status=u['AccountStatus'],
               created=fmt(u['CreatedAt']),created_full=fmt(u['CreatedAt'])+' · '+u['CreatedAt'].strftime('%I:%M %p').lstrip('0'))
        if role=='Therapist':d.update(gender=u['TGender'],dob=u['TDob'],phone=f"{u['TCode']} {u['TPhone']}",license=u['LicenseNumber'],mode=u['ServiceMode'],special=specs.get(u['UserID'],[]))
        elif role=='Intake Staff':d.update(phone=f"{u['ICode']} {u['IPhone']}" if u['IPhone'] else '')
        elif role=='Referral Coordinator':d.update(phone=f"{u['RCode']} {u['RPhone']}" if u['RPhone'] else '')
        elif role=='Client' and u['CPhone']:
            d.update(dob=u['CDob'],gender=u['CGender'],phone=f"{u['CCode']} {u['CPhone']}",contact=u['PreferredContactMethod'] or 'Email',street=u['Street'],city=u['City'],state=u['State'],zip=u['ZipCode'],country=u['Country'])
        users[d['id']]=d
    reasons=[dict(id=f"R-{r['ReasonID']:02}",name=r['ReasonName']) for r in query("SELECT ReasonID,ReasonName FROM Reason ORDER BY ReasonID",())]
    return users,reasons

def load_demo_users():
    users={}
    for i,u in S.admin_users.items():
        d=dict(id=i,uid=None,first=u['first'],last=u['last'],email=u['email'],role=u['role'],status=u['status'],created=u['created'],created_full=u['created'])
        if i=='U-102':
            p=S.therapist_profile;d.update(created_full='Jan 6, 2026 · 8:30 AM',gender=p['gender'],dob=p['dob'],phone=p['code']+' '+p['phone'],license=p['license'],mode=p['mode'],special=list(p['special']))
        elif u['role']=='Therapist':d.update(gender='Male',dob=None,phone='',license=u.get('license',''),mode=u.get('mode','Both'),special=list(u.get('special',[])))
        elif u['role']=='Intake Staff':d.update(phone='+1 (555) 010-2200')
        elif u['role']=='Referral Coordinator':d.update(phone=S.rc_profile['code']+' '+S.rc_profile['phone'])
        elif u['role']=='Client':
            acct=S.accounts.get(u['email'],{}).get('profile',{})
            src=u if 'phone' in u else acct
            d.update(dob=src.get('dob'),gender=src.get('gender',''),phone=src.get('phone',''),contact=src.get('contact','Email'),street=src.get('address',''),city=src.get('city',''),
                     state={'Michigan':'MI'}.get(src.get('state',''),src.get('state','')),zip=src.get('zip',''),country=norm_country(src.get('country','')) or src.get('country',''))
            if i=='1008':d.update(related=['Client #1008 · Request #1048','Insurance #INS-1008 · Appointment #2036'])
        users[i]=d
    reasons=[dict(id=f'R-{k+1:02}',name=n) for k,n in enumerate(S.reason_names)]
    return users,reasons

def related_records(u):
    if u.get('related'):return u['related']
    if not u.get('uid'):return ['Client #'+u['id']]
    try:
        req=query("SELECT RequestID FROM Request WHERE ClientID=%s ORDER BY SubmittedAt DESC LIMIT 1",(u['uid'],))
        ins=query("SELECT InsuranceID FROM Insurance WHERE ClientID=%s ORDER BY CoverageEndDate DESC LIMIT 1",(u['uid'],))
        apt=query("SELECT AppointmentID FROM Appointment WHERE ClientID=%s ORDER BY AppointmentDateTime DESC LIMIT 1",(u['uid'],))
        line1='Client #'+u['id']+(' – Request #'+str(req[0]['RequestID']) if req else '')
        line2=' – '.join(([f"Insurance #INS-{ins[0]['InsuranceID']}"] if ins else [])+([f"Appointment #{apt[0]['AppointmentID']}"] if apt else []))
        return [line1]+([line2] if line2 else [])
    except Exception:
        return ['Client #'+u['id']]

# ---------- Report data ----------
def report_rows(kind,start,end,uid_mode,users):
    from datetime import datetime
    if kind=='Appointment Summary':
        if uid_mode:
            data=query("SELECT a.AppointmentID,a.AppointmentDateTime,a.AppointmentType,a.AppointmentStatus,cu.FirstName AS CF,cu.LastName AS CL,tu.FirstName AS TF,tu.LastName AS TL FROM Appointment a JOIN User cu ON cu.UserID=a.ClientID JOIN User tu ON tu.UserID=a.TherapistID WHERE DATE(a.AppointmentDateTime) BETWEEN %s AND %s ORDER BY a.AppointmentDateTime",(start,end))
            return [dict(id='#A-'+str(a['AppointmentID']),day=fmt(a['AppointmentDateTime']),clock=a['AppointmentDateTime'].strftime('%I:%M %p').lstrip('0'),client=a['CF']+' '+a['CL'],therapist='Dr. '+a['TF']+' '+a['TL'],mode=a['AppointmentType'],status=a['AppointmentStatus']) for a in data]
        return [dict(id='#A-'+r['id'].lstrip('#'),day=r['day'],clock=r['clock'],client=r['client'],therapist=r['therapist'],mode=r['mode'],status=r['status']) for r in S.ia if start<=datetime.strptime(r['day'],'%b %d, %Y').date()<=end]
    if kind=='Referral Summary':
        if uid_mode:
            data=query("SELECT r.ReferralID,r.ReferralStatus,r.FollowUpDate,u.FirstName,u.LastName,p.ReferralProviderName FROM Referral r JOIN User u ON u.UserID=r.ClientID JOIN ReferralProvider p ON p.ProviderID=r.ProviderID WHERE r.ReferralDate BETWEEN %s AND %s ORDER BY r.ReferralDate DESC,r.ReferralID DESC",(start,end))
            return [dict(ref=f"#{r['ReferralID']} · {r['FirstName']} {r['LastName']}",provider=r['ReferralProviderName'],follow=fmt(r['FollowUpDate']) if r['FollowUpDate'] else '—',status=r['ReferralStatus']) for r in data]
        return [dict(ref=f"#{r['id']} · {r['client']}",provider=S.rc_providers[r['provider']]['name'],follow=fmt(r['follow']) if r['follow'] else '—',status=r['status']) for r in S.rc_records if start<=r['created']<=end]
    if kind=='Therapist Summary':
        return [dict(name='Dr. '+u['first']+' '+u['last'],license=u.get('license',''),mode=u.get('mode',''),special='; '.join(u.get('special',[])) or '—',status=u['status']) for u in users.values() if u['role']=='Therapist']
    if uid_mode:
        data=query("SELECT u.FirstName,u.LastName,c.PreferredContactMethod,(SELECT i.EligibilityStatus FROM Insurance i WHERE i.ClientID=u.UserID ORDER BY i.CoverageEndDate DESC LIMIT 1) AS Elig,(SELECT COUNT(*) FROM Appointment a WHERE a.ClientID=u.UserID) AS Appts FROM User u JOIN Client c ON c.ClientID=u.UserID ORDER BY u.LastName,u.FirstName",())
        return [dict(name=r['FirstName']+' '+r['LastName'],contact=r['PreferredContactMethod'] or '—',elig=r['Elig'] or '—',appts=int(r['Appts'])) for r in data]
    rows=[]
    for n,p in S.ic.items():
        ins=[r['status'] for r in S.ii if r['client']==n]
        rows.append(dict(name=n,contact=p['contact'],elig=ins[0] if ins else '—',appts=sum(r['client']==n for r in S.ia)))
    return rows


def administrator_portal():
    import csv,io
    from client_portal import CLIENT_CSS,page_head,table_head,cell,badge,APPT_COLORS,REF_COLORS,INS_COLORS,GREEN,RED,YELLOW
    STATUS_COLORS={'Active':GREEN,'Inactive':RED,'Suspended':YELLOW}
    init_admin()
    db=S.get('db_user');uid=db['id'] if db and 'Administrator' in db.get('roles',[]) else None
    # ---------- Load users and reasons once per login ----------
    if S.get('ad_uid','none')!=uid:
        try:users,reasons=load_db_users() if uid else load_demo_users()
        except Exception as e:
            st.error('Could not load data from the database: '+str(e));st.stop()
        S.ad_uid=uid;S.ad_users=users;S.ad_reasons=reasons;S.ad_page=1;S.pop('ad_reason',None);S.pop('ad_report',None)
    users=S.ad_users;reasons=S.ad_reasons
    me=db['name'] if uid else 'Dana Hayes'
    st.markdown((CLIENT_CSS+ADMIN_CSS).replace('\n',' '),unsafe_allow_html=True)

    # ================= SIDEBAR =================
    with st.sidebar:
        st.markdown(f'<div class="cp-brand"><div class="cp-logo">♡</div><div>Center of Hope<br>Counseling</div></div>'
                    f'<div class="cp-user">{html.escape(me)}<span>Administrator</span></div>',unsafe_allow_html=True)
        for label,ic in [('User Management',':material/group:'),('Counseling Reasons',':material/format_list_bulleted:'),('System Reports',':material/lab_profile:')]:
            active=S.route==label or (label=='User Management' and S.route=='User Detail') or (label=='Counseling Reasons' and S.route=='Edit Reason')
            if st.button(label,icon=ic,key='adnav'+label,use_container_width=True,type='primary' if active else 'secondary'):go(label)
        with st.container(key='sb_bottom'):
            st.divider()
            if st.button('Log Out',icon=':material/logout:',key='adlogout'):
                S.user=None;S.role='Client';S.pop('ad_uid',None);go('Login')
    if S.pop('ad_saved',False):st.success('Changes saved successfully.')

    # ================= USER MANAGEMENT =================
    if S.route=='User Management':
        page_head('User Management','Manage account identities, roles and access status across Center of Hope Counseling.')
        a,b,_,c=st.columns([1.25,2.4,.3,1.6],vertical_alignment='center')
        with a:
            with st.container(key='adrole'):
                role=st.selectbox('Role',['All roles']+ROLES,label_visibility='collapsed',key='ad_role_filter')
        with b:
            with st.container(key='pills'):status=filters(['All']+STATUSES,'ad_status_filter')
        with c:
            with st.container(key='adsearch'):q=st.text_input('Search',placeholder='Search by name or email',label_visibility='collapsed',key='ad_q').lower().strip();st.markdown(SEARCH_ICON,unsafe_allow_html=True)
        rows=[u for u in users.values() if (role=='All roles' or u['role']==role) and (status=='All' or u['status']==status) and (not q or q in (u['first']+' '+u['last']+' '+u['email']).lower())]
        order={'Therapist':0,'Intake Staff':1,'Referral Coordinator':2,'Administrator':3,'Client':4}
        rows.sort(key=lambda u:order.get(u['role'],5))
        shown,pages=page_rows(rows,'ad_page',USERS_PER_PAGE)
        with st.container(key='tbl'):
            widths=[1.5,2.4,1.5,.9,1.1,.8]
            table_head(widths,['User','Email','Role','Status','Created',''])
            for u in shown:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],u['first']+' '+u['last'],'#'+u['id'],bold=True);cell(c[1],u['email']);cell(c[2],u['role'])
                c[3].markdown(badge(u['status'],STATUS_COLORS),unsafe_allow_html=True);cell(c[4],u['created'])
                if c[5].button('View →' if u['role']=='Administrator' else 'Edit →',key='adedit'+u['id']):S.ad_selected=u['id'];go('User Detail')
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No users found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} of {len(rows)} users','um','ad_page',pages)

    # ================= USER DETAIL / EDIT and ADMINISTRATOR VIEW =================
    elif S.route=='User Detail':
        u=users.get(S.get('ad_selected'))
        if not u:go('User Management')
        protected=u['role']=='Administrator';name=u['first']+' '+u['last']
        page_head('Administrator User / View' if protected else 'User Detail / Edit',f"{name} · User #{u['id']}")
        a,b=st.columns([4,1.1],vertical_alignment='center')
        a.markdown(badge(u['status'],STATUS_COLORS),unsafe_allow_html=True)
        with b:
            with st.container(key='ad_back'):
                if st.button('Back to Users',icon=':material/arrow_back:'):go('User Management')
        st.write('')
        if protected:
            # ---------- Administrator User / View (read only) ----------
            a,b=st.columns(2,gap='medium')
            with a:
                with st.container(key='adcard_acct'):
                    st.markdown('<div class="cp-sec">Account Identity</div>',unsafe_allow_html=True)
                    x,y=st.columns(2)
                    x.text_input('First Name',u['first'],disabled=True,key='av_first');y.text_input('Last Name',u['last'],disabled=True,key='av_last')
                    st.text_input('Email',u['email'],disabled=True,key='av_email')
                    st.divider()
                    st.markdown('<div class="cp-sec">Role &amp; Account Status · Read only</div>',unsafe_allow_html=True)
                    x,y=st.columns(2)
                    x.text_input('Role','Administrator',disabled=True,key='av_role');y.text_input('Account Status',u['status'],disabled=True,key='av_status')
                    st.markdown('<div class="ad-hint">Administrator access settings are read only.</div>',unsafe_allow_html=True)
                    st.divider()
                    fields_grid([('User ID','#'+u['id']),('Created At',u['created'])])
            with b:
                with st.container(key='adcard_info'):
                    st.markdown('<div class="cp-sec">Administrator Information</div><div class="ad-rec" style="margin-bottom:0">Role and permissions are protected. This account is available for review only.</div>',unsafe_allow_html=True)
            st.write('')
            st.markdown('<div class="cp-note white"><b>Account access</b>Administrator roles and permissions cannot be changed from this view.</div>',unsafe_allow_html=True)
        else:
            # ---------- User Detail / Edit ----------
            with st.container(key='ad_form'):
                with st.form('admin_edit_'+u['id']):
                    a,b=st.columns(2,gap='medium')
                    with a:
                        with st.container(key='adcard_acct'):
                            st.markdown('<div class="cp-sec">Account Identity</div>',unsafe_allow_html=True)
                            x,y=st.columns(2)
                            first=x.text_input('First Name *',u['first'])
                            last=y.text_input('Last Name *',u['last'])
                            email=st.text_input('Email *',u['email'])
                            st.divider()
                            st.markdown('<div class="cp-sec">Role &amp; Account Status</div>',unsafe_allow_html=True)
                            x,y=st.columns(2)
                            new_role=x.selectbox('Role *',ROLES[:4],index=ROLES.index(u['role']) if u['role'] in ROLES[:4] else 0)
                            new_status=y.selectbox('Account Status *',STATUSES,index=STATUSES.index(u['status']) if u['status'] in STATUSES else 0)
                            st.markdown('<div class="ad-hint">Account status options: Active, Inactive, Suspended.</div>',unsafe_allow_html=True)
                            st.divider()
                            fields_grid([('User ID','#'+u['id']),('Created At',u['created_full'])])
                            st.divider()
                            x,y,z=st.columns([2.2,1,1.5],vertical_alignment='center')
                            x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                            with y:
                                with st.container(key='ad_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                            with z:
                                with st.container(key='ad_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
                    extra={}
                    with b:
                        with st.container(key='adcard_info'):
                            if u['role']=='Therapist':
                                st.markdown('<div class="cp-sec">Therapist Information</div>',unsafe_allow_html=True)
                                fields_grid([('Gender',u.get('gender')),('Date of Birth',fmt(u['dob']) if u.get('dob') else '—')])
                                st.markdown('<div style="height:14px"></div>',unsafe_allow_html=True)
                                x,y=st.columns(2);modes=['In-Person','Online','Both']
                                extra['license']=x.text_input('License Number *',u.get('license',''))
                                extra['mode']=y.selectbox('Service Mode *',modes,index=modes.index(u['mode']) if u.get('mode') in modes else 2)
                                extra['phone']=st.text_input('Work Phone *',u.get('phone',''))
                                st.markdown('<div class="cp-lbl" style="font-size:16px;margin-top:6px">Therapist Specializations</div>',unsafe_allow_html=True)
                                with st.container(key='adspecs'):
                                    extra['special']=[v for v in SPECIALIZATIONS if st.checkbox(v,value=v in u.get('special',[]),key=f"adsp_{u['id']}_{v}")]
                                st.markdown('<div class="ad-hint" style="font-size:14px">Select to add; clear a selection to remove.</div>',unsafe_allow_html=True)
                            elif u['role'] in ('Intake Staff','Referral Coordinator'):
                                st.markdown(f'<div class="cp-sec">{u["role"]} Information</div>',unsafe_allow_html=True)
                                extra['phone']=st.text_input('Work Phone *',u.get('phone',''))
                                note=('Manage account and work contact details. Scheduling and insurance records remain in the Intake Staff section.' if u['role']=='Intake Staff'
                                      else 'Manage account and work contact details. Referrals and external providers remain in the Referral Coordinator section.')
                                st.markdown(f'<div class="ad-hint" style="color:#334155">{note}</div>',unsafe_allow_html=True)
                            else:
                                st.markdown('<div class="cp-sec">Client Information</div>',unsafe_allow_html=True)
                                x,y=st.columns(2)
                                extra['dob']=x.date_input('Date of Birth *',u.get('dob'),min_value=date(1900,1,1),max_value=date.today(),format='MM/DD/YYYY')
                                extra['gender']=y.text_input('Gender',u.get('gender',''))
                                x,y=st.columns(2)
                                extra['phone']=x.text_input('Phone *',u.get('phone',''))
                                extra['contact']=y.text_input('Preferred Contact *',u.get('contact',''))
                                x,y=st.columns(2)
                                extra['street']=x.text_input('Street *',u.get('street',''))
                                extra['city']=y.text_input('City *',u.get('city',''))
                                x,y,z=st.columns(3)
                                cur_c=norm_country(u.get('country'));cur_s=(u.get('state') or '').upper()
                                extra['state']=x.selectbox('State / Province *',ALL_STATES,index=ALL_STATES.index(cur_s) if cur_s in ALL_STATES else None,placeholder='Select state')
                                extra['zip']=y.text_input('ZIP / Postal Code *',u.get('zip',''))
                                extra['country']=z.selectbox('Country *',COUNTRIES,index=COUNTRIES.index(cur_c) if cur_c in COUNTRIES else None,placeholder='Select country')
                                st.markdown('<div class="cp-sec" style="font-size:19px;margin-top:10px">Related records</div><div class="ad-rec">'+'<br>'.join(html.escape(l) for l in related_records(u))+'</div>'
                                            '<div class="ad-hint" style="color:#334155">Update client demographics and preferred contact details. Related clinical and billing records are reviewed in their own sections.</div>',unsafe_allow_html=True)
            if cancel:go('User Management')
            if save:
                err=None
                if not first.strip() or not last.strip():err='First and last name are required.'
                elif not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email.strip()):err='Please enter a valid email address.'
                elif any(v['email'].lower()==email.strip().lower() and k!=u['id'] for k,v in users.items()):err='This email is already used by another account.'
                elif 'phone' in extra and len(re.sub(r'\D','',extra['phone']))<10:err='Please enter a valid phone number.'
                elif u['role']=='Therapist' and not extra['license'].strip():err='License number is required.'
                elif u['role']=='Client':
                    extra.update(city=extra['city'].strip(),state=extra['state'] or '',zip=extra['zip'].strip().upper(),country=extra['country'] or '')
                    if not extra['street'].strip() or not extra['city'] or not extra['zip'] or not extra['country'] or not extra['state'] or extra['dob'] is None or not extra['contact'].strip():err='Please complete all required client fields.'
                    elif state_error(extra['country'],extra['state']):err=state_error(extra['country'],extra['state'])
                    elif not postal_ok(extra['country'],extra['zip']):err='Enter a valid 5-digit ZIP code.' if extra['country']=='USA' else 'Enter a valid Canadian postal code, for example K1A 0B1.'
                if not err and u.get('uid') and new_role!=u['role']:err='Changing a user’s role is not supported for database accounts, because each role needs its own profile record. Keep the current role.'
                if not err and u.get('uid') and u['role']=='Client':
                    if extra.get('contact') not in ('Phone','Email','Text'):err='Preferred Contact must be Phone, Email or Text.'
                if err:st.error(err)
                else:
                    if u.get('uid'):
                        # Save to User and the role's own table
                        def split_phone(v):
                            m=re.match(r'^(\+\d{1,4})\s*(.*)$',v.strip());return (m.group(1),m.group(2)) if m else ('+1',v.strip())
                        try:
                            with transaction() as cur:
                                cur.execute("UPDATE User SET FirstName=%s,LastName=%s,Email=%s,AccountStatus=%s WHERE UserID=%s",(first.strip(),last.strip(),email.strip().lower(),new_status,u['uid']))
                                if u['role']=='Therapist':
                                    cc,ph=split_phone(extra['phone'])
                                    cur.execute("UPDATE Therapist SET LicenseNumber=%s,ServiceMode=%s,CountryCode=%s,PhoneNumber=%s WHERE TherapistID=%s",(extra['license'].strip(),extra['mode'],cc,ph,u['uid']))
                                    cur.execute("DELETE FROM TherapistSpecialization WHERE TherapistID=%s",(u['uid'],))
                                    for v in extra['special']:
                                        cur.execute("INSERT INTO TherapistSpecialization (TherapistID,SpecializationID) SELECT %s,SpecializationID FROM Specialization WHERE SpecializationName=%s",(u['uid'],v))
                                elif u['role']=='Intake Staff':
                                    cc,ph=split_phone(extra['phone']);cur.execute("UPDATE IntakeStaff SET CountryCode=%s,WorkPhone=%s WHERE IntakeStaffID=%s",(cc,ph,u['uid']))
                                elif u['role']=='Referral Coordinator':
                                    cc,ph=split_phone(extra['phone']);cur.execute("UPDATE ReferralCoordinator SET CountryCode=%s,WorkPhone=%s WHERE ReferralCoordinatorID=%s",(cc,ph,u['uid']))
                                elif u['role']=='Client':
                                    cc,ph=split_phone(extra['phone'])
                                    cur.execute("UPDATE Client SET DateOfBirth=%s,Gender=%s,CountryCode=%s,PhoneNumber=%s,PreferredContactMethod=%s,Street=%s,City=%s,State=%s,ZipCode=%s,Country=%s WHERE ClientID=%s",
                                                (extra['dob'],extra['gender'],cc,ph,extra['contact'],extra['street'].strip(),extra['city'],extra['state'].upper(),extra['zip'],extra['country'],u['uid']))
                        except Exception as ex:st.error('Could not save to the database: '+str(ex));st.stop()
                    u.update(first=first.strip(),last=last.strip(),email=email.strip(),role=new_role,status=new_status,**extra)
                    S.ad_saved=True;go('User Management')
            st.write('')
            st.markdown('<div class="cp-note white"><b>Account access</b>Inactive and Suspended accounts cannot sign in. Confirm the user’s responsibilities before changing their role or account status.</div>',unsafe_allow_html=True)

    # ================= COUNSELING REASONS =================
    elif S.route=='Counseling Reasons':
        page_head('Counseling Reasons','Manage the reasons clients can select when requesting counseling.')
        a,_,b=st.columns([1.6,3,1.1],vertical_alignment='center')
        with a:
            with st.container(key='rsearch2'):q=st.text_input('Search',placeholder='Search counseling reasons',label_visibility='collapsed',key='ad_rq').lower().strip();st.markdown(SEARCH_ICON,unsafe_allow_html=True)
        with b:
            with st.container(key='ad_add'):
                if st.button('Add Reason',icon=':material/add:'):S.ad_reason=-1;go('Edit Reason')
        hits=[(k,r) for k,r in enumerate(reasons) if not q or q in (r['name']+' #'+r['id']).lower()]
        S.ad_rpage=1
        with st.container(key='tbl'):
            widths=[1.2,5,.8]
            table_head(widths,['Reason ID','Name',''])
            for k,r in hits:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],'#'+r['id']);cell(c[1],r['name'])
                if c[2].button('Edit',key=f'reason{k}'):S.ad_reason=k;go('Edit Reason')
                st.divider()
            if not hits:st.markdown('<div class="cp-tnote">No counseling reasons found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(hits)} of {len(reasons)} counseling reasons','cr','ad_rpage',1)
        st.write('')
        st.markdown('<div class="cp-note white"><b>About “Other”</b>When a client chooses Other, their description is saved with that counseling request. This directory only maintains reason names.</div>',unsafe_allow_html=True)


    # ================= ADD / EDIT REASON (separate page) =================
    elif S.route=='Edit Reason':
        k=S.get('ad_reason')
        if k is None or k>=len(reasons):go('Counseling Reasons')
        page_head('Add Reason' if k<0 else 'Edit Reason','Add a reason clients can select when requesting counseling.' if k<0 else 'Update the name of this counseling reason.')
        with st.container(key='redit_back_rs'):
            if st.button('← Back to Counseling Reasons'):S.pop('ad_reason',None);go('Counseling Reasons')
        with st.container(key='adcard_reason'):
            st.markdown(f'<div class="cp-sec">{"Add Reason" if k<0 else "Edit Reason · #"+reasons[k]["id"]}</div>',unsafe_allow_html=True)
            with st.form('edit_reason_'+str(k)):
                rname=st.text_input('Name *','' if k<0 else reasons[k]['name'])
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='rs_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='rs_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
            if cancel:S.pop('ad_reason',None);go('Counseling Reasons')
            if save:
                n=rname.strip()
                if not n or any(r['name'].lower()==n.lower() for j,r in enumerate(reasons) if j!=k):st.error('Enter a unique reason name.')
                elif k>=0 and reasons[k]['name']=='Other' and n!='Other':st.error('“Other” is reserved for custom descriptions and cannot be renamed.')
                else:
                    if uid:
                        try:
                            if k<0:new_id=execute("INSERT INTO Reason (ReasonName) VALUES (%s)",(n,))
                            else:execute("UPDATE Reason SET ReasonName=%s WHERE ReasonID=%s",(n,int(reasons[k]['id'].split('-')[1])))
                        except Exception as ex:st.error('Could not save the reason: '+str(ex));st.stop()
                    if k<0:
                        nums=[int(r['id'].split('-')[1]) for r in reasons if r['id'].split('-')[1].isdigit()]
                        reasons.append(dict(id=f"R-{(new_id if uid else max(nums,default=0)+1):02}",name=n))
                    else:reasons[k]['name']=n
                    S.reason_names=[r['name'] for r in reasons if r['name']!='Other']+(['Other'] if any(r['name']=='Other' for r in reasons) else [])
                    S.pop('ad_reason',None);S.ad_saved=True;go('Counseling Reasons')
    # ================= SYSTEM REPORTS =================
    else:
        page_head('System Reports','Generate and download reports from Center of Hope’s existing records.')
        if 'ad_kind' not in S:S.ad_kind=REPORTS[0]
        def defaults(k):return (date(2026,9,1) if k=='Referral Summary' else date(2026,11,1),date(2026,11,30))
        def pick(k):
            s,e=defaults(k);S.ad_kind=k;S.ad_report=(k,s,e) if k in REPORTS[:2] else (k,None,None);S.ad_rep_page=1
        kind=S.ad_kind;dated=kind in REPORTS[:2]
        with st.container(key='adcard_gen'):
            st.markdown('<div class="cp-sec">Generate a Report</div>',unsafe_allow_html=True)
            if dated:
                a,b,c,d=st.columns([1,1,1,.55],vertical_alignment='bottom')
                kind=a.selectbox('Report type',REPORTS,key='ad_kind')
                s0,e0=defaults(kind)
                lbl=('Referral date from','Referral date to') if kind=='Referral Summary' else ('Start date','End date')
                start=b.date_input(lbl[0],s0,format='MM/DD/YYYY',key='ad_s_'+kind)
                end=c.date_input(lbl[1],e0,format='MM/DD/YYYY',key='ad_e_'+kind)
            else:
                a,_,d=st.columns([1.45,1,.55],vertical_alignment='bottom')
                kind=a.selectbox('Report type',REPORTS,key='ad_kind');start=end=None
            with d:
                with st.container(key='ad_gen'):gen=st.button('Generate Report',use_container_width=True)
            current=S.get('ad_report') if S.get('ad_report',(None,))[0]==kind else None
            hint='Four summary reports. Appointments use appointment dates; referrals use referral dates. Therapist and client reports are current snapshots.' if (kind=='Appointment Summary' and not current) else REPORT_HINT[kind]
            st.markdown(f'<div class="ad-hint" style="margin-top:6px">{hint}</div>',unsafe_allow_html=True)
            if gen:
                if dated and (start is None or end is None):st.error('Please choose both dates.')
                elif dated and start>end:st.error('End date must be on or after start date.')
                else:S.ad_report=(kind,start,end);S.ad_rep_page=1;st.rerun()
        st.write('')
        if not current:current=(kind,)+(((start,end) if start and end and start<=end else defaults(kind)) if dated else (None,None))
        if current:
            _,start,end=current
            try:rows=report_rows(kind,start,end,bool(uid),users)
            except Exception as e:
                st.error('Could not build the report from the database: '+str(e));rows=[]
            demo=not uid
            # ---------- Dropdown filters for each report ----------
            # (column number, field, first option) - each dropdown sits right under its column heading
            F={'Appointment Summary':[(3,'therapist','Therapist'),(4,'mode','Service mode'),(5,'status','Status')],'Referral Summary':[(3,'status','Status')],
               'Therapist Summary':[(2,'mode','Service mode'),(3,'special','Specializations')]}.get(kind,[(2,'elig','Eligibility')])
            vals=lambda r,k:[x for x in (r[k].split('; ') if k=='special' else [str(r[k])]) if x and x!='—']
            # Full option lists, so every value shows even when the current rows don't have it
            FULL={'status':['Scheduled','Completed','Cancelled','No-Show','Rescheduled'] if kind=='Appointment Summary' else ['Pending','Sent','Accepted','Declined','Completed'],
                  'mode':['In-Person','Online'] if kind=='Appointment Summary' else ['In-Person','Online','Both'],'elig':['Eligible','Not Eligible','Pending'],
                  'therapist':sorted('Dr. '+u['first']+' '+u['last'] for u in users.values() if u['role']=='Therapist'),
                  'special':['Anxiety or Stress','Depression or Low Mood','Relationship or Family Issues','Grief or Loss','Trauma-Related Concerns','Life Transitions or Adjustment','Self-Esteem or Personal Growth']}
            opts={k:[lab]+FULL[k]+sorted({x for r in rows for x in vals(r,k)}-set(FULL[k])) for _,k,lab in F}
            for _,k,lab in F:
                v=S.get(f'adf_{kind}_{k}',lab)
                if v in opts[k] and v!=lab:rows=[r for r in rows if v in vals(r,k)]
            def frow(widths,headers):
                c=st.columns(widths,vertical_alignment='center');fcols=[i for i,_,_ in F]
                for j,h in enumerate(headers):
                    if j not in fcols:c[j].markdown(f'<div class="cp-h">{h}</div>',unsafe_allow_html=True)
                for i,k,lab in F:
                    with c[i]:
                        with st.container(key='adfsel_'+k):st.selectbox(lab,opts[k],key=f'adf_{kind}_{k}',label_visibility='collapsed')
                st.divider()
            with st.container(key='tbl'):
                st.markdown('<div style="height:18px"></div>',unsafe_allow_html=True)
                x,y=st.columns([4,1.2],vertical_alignment='center')
                if kind=='Appointment Summary':
                    rng=(f"{start:%b} {start.day}–{end.day}, {end.year}" if (start.month,start.year)==(end.month,end.year) else fmt(start)+' – '+fmt(end))
                    x.markdown(f'<div class="cp-sec" style="margin:0">{kind}{"<span class=ad-chip>Example data</span>" if demo else ""}</div><div class="ad-sub">{rng} · All appointment statuses</div>',unsafe_allow_html=True)
                else:
                    x.markdown(f'<div class="cp-sec" style="margin:0">{kind}{" · Example data" if demo else ""}</div>',unsafe_allow_html=True)
                if kind=='Appointment Summary':
                    headers=['Appointment','Date','Time','Client','Therapist','Service mode','Status'];csv_rows=[[r['id'],r['day'],r['clock'],r['client'],r['therapist'],r['mode'],r['status']] for r in rows]
                elif kind=='Referral Summary':
                    headers=['Referral / Client','Provider','Follow-up','Status'];csv_rows=[[r['ref'],r['provider'],r['follow'],r['status']] for r in rows]
                elif kind=='Therapist Summary':
                    headers=['Therapist','License number','Service mode','Specializations','Status'];csv_rows=[[r['name'],r['license'],r['mode'],r['special'],r['status']] for r in rows]
                else:
                    headers=['Client','Preferred contact','Eligibility','Appointments (all-time)'];csv_rows=[[r['name'],r['contact'],r['elig'],r['appts']] for r in rows]
                out=io.StringIO();w=csv.writer(out);w.writerow(headers);w.writerows(csv_rows)
                with y:
                    with st.container(key='ad_dl'):
                        st.download_button(':material/download: Download Report',out.getvalue(),file_name=kind.lower().replace(' ','_')+'.csv',mime='text/csv')
                cnt=lambda key,val:sum(r[key]==val for r in rows)
                shown,pages=page_rows(rows,'ad_rep_page',ROWS_PER_PAGE)
                if kind=='Appointment Summary':
                    tiles([('Total appointments',len(rows)),('Completed',cnt('status','Completed')),('Scheduled',cnt('status','Scheduled')),('Cancelled',cnt('status','Cancelled'))])
                    widths=[1.1,1.4,1.6,1.8,1.2,1.3]
                    frow(widths,['Appointment','Date &amp; time','Client','Therapist','Service mode','Status'])
                    for r in shown:
                        c=st.columns(widths,vertical_alignment='center')
                        cell(c[0],r['id']);cell(c[1],r['day'],r['clock']);cell(c[2],r['client'],bold=True);cell(c[3],r['therapist']);cell(c[4],r['mode'])
                        c[5].markdown(badge(r['status'],APPT_COLORS),unsafe_allow_html=True);st.divider()
                    text=f"Showing {len(shown)} of {len(rows)} appointments · {len(set(r['client'] for r in rows))} clients · {len(set(r['therapist'] for r in rows))} therapists"
                elif kind=='Referral Summary':
                    tiles([('Referrals',len(rows)),('Pending',cnt('status','Pending')),('Sent',cnt('status','Sent')),('Accepted',cnt('status','Accepted')),('Declined',cnt('status','Declined')),('Completed',cnt('status','Completed'))])
                    widths=[2,2,2,2]
                    frow(widths,['Referral / Client','Provider','Follow-up','Status'])
                    for r in shown:
                        c=st.columns(widths,vertical_alignment='center')
                        cell(c[0],r['ref']);cell(c[1],r['provider']);cell(c[2],r['follow'])
                        c[3].markdown(badge(r['status'],REF_COLORS),unsafe_allow_html=True);st.divider()
                    text=f'Showing {len(shown)} of {len(rows)} referrals'
                elif kind=='Therapist Summary':
                    tiles([('Therapists displayed',len(rows)),('Active accounts',cnt('status','Active')),('Both service modes',cnt('mode','Both')),('In-Person only',cnt('mode','In-Person'))])
                    widths=[2,2,2,2]
                    frow(widths,['Therapist','License number','Service mode','Specializations'])
                    for r in shown:
                        c=st.columns(widths,vertical_alignment='center')
                        cell(c[0],r['name']);cell(c[1],r['license']);cell(c[2],r['mode']);cell(c[3],r['special']);st.divider()
                    text=f'Showing {len(shown)} of {len(rows)} therapists'
                else:
                    tiles([('Clients displayed',len(rows)),('Eligible',cnt('elig','Eligible')),('Pending',cnt('elig','Pending')),('Appointments (all-time)',sum(r['appts'] for r in rows))])
                    widths=[2,2,2,2]
                    frow(widths,['Client','Preferred contact','Eligibility','Appointments (all-time)'])
                    for r in shown:
                        c=st.columns(widths,vertical_alignment='center')
                        cell(c[0],r['name']);cell(c[1],r['contact'])
                        c[2].markdown(badge(r['elig'],INS_COLORS) if r['elig']!='—' else '<div class="cp-c">—</div>',unsafe_allow_html=True)
                        cell(c[3],str(r['appts']));st.divider()
                    text=f'Showing {len(shown)} of {len(rows)} clients'
                if not shown:st.markdown('<div class="cp-tnote">No records found for this report.</div>',unsafe_allow_html=True)
                foot(text,'rp','ad_rep_page',pages)
    st.stop()