# Intake Staff pages: Request Queue, Request Details, Schedule Appointment, Appointments, Clients, Client Detail, Add Client,
# Insurance Verification, Insurance Records, Insurance Detail, Edit Insurance, Invoices, Invoice Details, My Profile
# Layout and styling follow "Group 5 UI - Full Set" (intake staff screens). Uses the shared styles from client_portal.py.
from common import *
from datetime import datetime,timedelta

# ---------- Sample data (also used by the Administrator, Therapist and Client portals in demo mode) ----------
def init_intake():
    if 'iq' in S:return
    S.iq=[dict(id=i,client=c,service=s,mode=m,pref=p,submitted=d,status=t) for i,c,s,m,p,d,t in [('#1052','Jordan Miller','Family Counseling','In-Person','No Preference','Nov 1, 2026','Submitted'),('#1051','Avery Brooks','Individual Counseling','Online','Female · 35-45','Oct 31, 2026','Submitted'),('#1048','Sam Patel','Individual Counseling','Online','Female · 35-45','Oct 29, 2026','In Review'),('#1044','Riley Chen','Couples Counseling','Either','No Preference','Oct 25, 2026','In Review'),('#1031','Morgan Diaz','Individual Counseling','In-Person','No Preference','Oct 12, 2026','Scheduled'),('#1017','Taylor Nguyen','Couples Counseling','Either','No Preference','Sep 21, 2026','Closed')]]
    S.ic={n:dict(id=i,dob=d,phone=p,email=n.lower().replace(' ','.')+'@example.com',contact=k,gender=g,address=a) for n,i,d,p,k,g,a in [('Jordan Miller','#1012','Apr 12, 1994','+1 (555) 010-9921','Email','Female','123 Example Street, Mount Pleasant, MI 48858, US'),('Sam Patel','#1008','Mar 3, 1991','+1 (555) 010-3340','Email','Male','88 Example Ave, Mount Pleasant, MI 48858, US'),('Riley Chen','#1006','Jul 22, 1988','+1 (555) 010-6612','Phone','—','—'),('Morgan Diaz','#C-1039','Nov 9, 1999','+1 (555) 010-8120','Email','—','—')]}
    for n in ['Avery Brooks','Taylor Nguyen','Jamie Wilson','Casey Rivera']:S.ic[n]=dict(id='—',dob='—',phone='—',email='—',contact='—',gender='—',address='—')
    S.ic['Taylor Nguyen']['id']='#C-1038'
    S.ia=[dict(id=i,client=c,day=d,clock=t,therapist=h,mode=m,location=l,status=s,by=b) for i,c,d,t,h,m,l,s,b in [('#2036','Sam Patel','Nov 5, 2026','10:00 AM','Dr. Emily Carter','Online','Online','Scheduled','A. Lopez'),('#2035','Riley Chen','Nov 5, 2026','1:00 PM','Dr. Marcus Reed','In-Person','Center of Hope, Room 2','Scheduled','A. Lopez'),('#2032','Jamie Wilson','Oct 29, 2026','3:00 PM','Dr. Emily Carter','Online','Online','Completed','J. Kim'),('#2030','Casey Rivera','Oct 27, 2026','11:00 AM','Dr. Emily Carter','In-Person','Center of Hope, Room 1','Completed','J. Kim'),('#2024','Morgan Diaz','Oct 22, 2026','11:00 AM','Dr. Marcus Reed','In-Person','Center of Hope, Room 2','Completed','J. Kim'),('#2016','Morgan Diaz','Oct 8, 2026','4:00 PM','Dr. Marcus Reed','In-Person','Center of Hope, Room 2','Completed','J. Kim'),('#2010','Taylor Nguyen','Sep 24, 2026','9:30 AM','Dr. Emily Carter','Online','Online','Cancelled','J. Kim')]]
    S.ii=[dict(id=i,client=c,provider=p,plan=l,start=a,end=b,amount=v,status=s) for i,c,p,l,a,b,v,s in [('#INS-1008','Sam Patel','Northwind Health','PPO Plus',date(2026,1,1),date(2026,12,31),245.,'Pending'),('#INS-1007','Jordan Miller','Summit Mutual','HMO Select',date(2026,1,1),date(2026,12,31),198.,'Pending'),('#INS-1006','Riley Chen','Northwind Health','Silver',date(2026,3,1),date(2027,2,28),310.,'Eligible'),('#INS-1005','Morgan Diaz','Northwind Health','Silver',date(2026,1,1),date(2026,12,31),310.,'Not Eligible'),('#INS-1004','Taylor Nguyen','Summit Mutual','HMO Select',date(2025,1,1),date(2025,12,31),198.,'Not Eligible')]]
    S.iv=[dict(id=i,client=c,appointment=a,issued=d,total=t,insurance=v,status=s) for i,c,a,d,t,v,s in [('#INV-4018','Sam Patel','#2036','Nov 2, 2026',180,135,'Unpaid'),('#INV-4017','Jamie Wilson','#2032','Oct 29, 2026',150,120,'Paid'),('#INV-4016','Casey Rivera','#2030','Oct 27, 2026',150,0,'Unpaid'),('#INV-4015','Morgan Diaz','#2024','Oct 22, 2026',160,120,'Partially Paid'),('#INV-4009','Morgan Diaz','#2016','Oct 8, 2026',160,120,'Paid')]]
    S.ip=dict(first='Alex',last='Lopez',email='alex.lopez@centerofhope.example',code='+1',phone='(555) 010-2200')

REQ_STATUSES=['Submitted','In Review','Scheduled','Closed','Cancelled']
APPT_STATUSES=['Scheduled','Completed','Cancelled','No-Show','Rescheduled']
INS_STATUSES=['Pending','Eligible','Not Eligible']
INV_STATUSES=['Unpaid','Partially Paid','Paid','Overdue','Waived']

IN_CSS='''<style>
[class*="st-key-incard"]{background:#fff;border-radius:16px;box-shadow:0 8px 28px rgba(15,23,42,0.06);padding:26px 30px 24px}
[class*="st-key-incard"] [data-testid=stForm]{border:none;padding:0;background:transparent}
[class*="st-key-incard"] [data-testid=stWidgetLabel] p{font-size:15px!important;color:#334155;font-weight:500}
[class*="st-key-incard"] :is([data-baseweb=input],[data-baseweb=select] > div){border:1px solid #cbd5e1!important;border-radius:8px!important;background:#fff!important;min-height:48px}
[class*="st-key-incard"] :is([data-baseweb=input] > div,input){background:#fff!important;font-size:15px!important}
[class*="st-key-incard"] input:disabled{background:#f8fafc!important;color:#334155!important;-webkit-text-fill-color:#334155!important}
[class*="st-key-incard"] [data-baseweb=input]:has(input:disabled),[class*="st-key-incard"] [data-baseweb=input]:has(input:disabled) > div{background:#f8fafc!important}
[class*="st-key-incard"] hr{margin:12px 0!important;border-color:#e2e8f0}
.st-key-insel_ther [data-baseweb=select] > div,.st-key-insel_sort [data-baseweb=select] > div{border:none!important;background-color:transparent!important;min-height:0!important;color:#64748b!important;font-size:15px!important;font-weight:500!important;cursor:pointer} 
:is(.st-key-insel_ther,.st-key-insel_sort) [data-baseweb=select] > div > div:first-child{padding-left:0!important} :is(.st-key-insel_ther,.st-key-insel_sort) [data-baseweb=select] > div{display:inline-flex!important;flex-wrap:nowrap!important;width:auto!important;max-width:100%;gap:2px} :is(.st-key-insel_ther,.st-key-insel_sort) [data-baseweb=select] > div > div:first-child{flex:0 1 auto!important;width:auto!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis} :is(.st-key-insel_ther,.st-key-insel_sort) [data-baseweb=select] > div *{white-space:nowrap} :is(.st-key-insel_ther,.st-key-insel_sort) [data-baseweb=select] > div > div:last-child{padding-left:0!important;flex:0 0 auto}
.st-key-insearch [data-baseweb=input]{border:1px solid #cbd5e1!important;border-radius:10px!important;background:#fff!important;min-height:50px}
.st-key-insearch :is([data-baseweb=input] > div,input){background-color:#fff!important;font-size:16px!important}
.st-key-insearch input{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%2364748b' stroke-width='2' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-3.5-3.5'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 14px center!important;background-size:20px 20px!important;padding-right:44px!important}
.st-key-intabs [role=radiogroup]{gap:10px;flex-wrap:wrap}
.st-key-intabs [role=radiogroup] label{border:1px solid #e2e8f0;border-radius:10px;padding:9px 20px;background:#fff;margin:0!important}
.st-key-intabs [role=radiogroup] label > div:first-child,.st-key-intabs [role=radiogroup] label > div:not(:has(p)){display:none!important}
.st-key-intabs [role=radiogroup] label p{font-size:16px!important;color:#475569}
.st-key-intabs [role=radiogroup] label:has(input:checked){background:#e6f9f5;border-color:#e6f9f5}
.st-key-intabs [role=radiogroup] label:has(input:checked) p{color:#0f766e;font-weight:600}
[class*="inrt_"]{align-items:flex-end}
[class*="inbt_"] :is(.stButton,.stFormSubmitButton) button{background:#0f766e!important;border:none!important;border-radius:10px!important;min-height:48px!important;padding:0 22px!important;box-shadow:none!important}
[class*="inbt_"] :is(.stButton,.stFormSubmitButton) button :is(p,span){color:#fff!important;font-size:16px!important;font-weight:600}
[class*="inbw_"] :is(.stButton,.stFormSubmitButton) button,[class*="inbr_"] :is(.stButton,.stFormSubmitButton) button{background:#fff!important;border:1px solid #cbd5e1!important;border-radius:10px!important;min-height:48px!important;padding:0 22px!important;box-shadow:none!important}
[class*="inbw_"] :is(.stButton,.stFormSubmitButton) button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
[class*="inbr_"] :is(.stButton,.stFormSubmitButton) button :is(p,span){color:#b91c1c!important;font-size:16px!important;font-weight:600}
[class*="inlk_"] .stButton button{background:transparent!important;border:none!important;box-shadow:none!important;padding:0!important;min-height:0!important}
[class*="inlk_"] .stButton button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
.st-key-tbl [class*="inrej"] .stButton button p{color:#b91c1c!important}
[class*="ingr_pg"] .stButton button{background:#fff!important;border:1px solid #e2e8f0!important;border-radius:8px!important;width:36px!important;height:36px!important;min-height:36px!important;padding:0!important;box-shadow:none!important}
[class*="ingr_pg"] .stButton button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:500}
[class*="ingr_pg"] .stButton button:disabled{background:#fff!important;opacity:1}
[class*="ingr_pg"] .stButton button:disabled :is(p,span){color:#cbd5e1!important}
.in-pgtxt{color:#64748b;font-size:15px;line-height:36px;height:36px;margin:0;text-align:center;font-family:'Inter',sans-serif;white-space:nowrap}
[data-testid=stHorizontalBlock]:has([class*="ingr_"]):not(:has([data-testid=stHorizontalBlock])),[data-testid=stHorizontalBlock]:has([class*="ingl_"]):not(:has([data-testid=stHorizontalBlock])){padding:0!important;justify-content:flex-end;align-items:center!important;flex-wrap:nowrap;gap:12px}
[data-testid=stHorizontalBlock]:has([class*="ingl_"]):not(:has([data-testid=stHorizontalBlock])){justify-content:flex-start;gap:18px}
[data-testid=stHorizontalBlock]:has([class*="ingr_"]):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn],[data-testid=stHorizontalBlock]:has([class*="ingl_"]):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn]{flex:0 0 auto!important;width:auto!important;min-width:0!important}
[data-testid=stColumn]:has(> div .in-pgtxt) :is([data-testid=stElementContainer],.element-container,[data-testid=stMarkdown],[data-testid=stMarkdownContainer]){margin:0!important;padding:0!important}
.st-key-tbl{padding-bottom:26px!important}
[data-testid=stHorizontalBlock]:has(> [data-testid=stColumn] [class*="incard_eq"]){align-items:stretch!important}
[data-testid=stColumn]:has([class*="incard_eq"]),[data-testid=stColumn]:has([class*="incard_eq"]) div:has([class*="incard_eq"]){display:flex!important;flex-direction:column!important;flex-grow:1}
[data-testid=stColumn]:has([class*="incard_eq"]) div:has([class*="incard_eq"]){height:100%}
[class*="incard_eq"]{flex:1 1 auto!important}
.in-tsec{color:#0f766e;font-size:21px;font-weight:600;padding:22px 32px 4px;font-family:'Inter',sans-serif}
.in-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.in-head .cp-sec{margin:0}
.in-inline{display:flex;align-items:center;gap:12px;margin-top:16px;font-family:'Inter',sans-serif}
.in-inline span.lbl{color:#64748b;font-size:14px}
.in-txt{color:#475569;font-size:16px;line-height:1.5;margin:6px 0 12px;font-family:'Inter',sans-serif}
.in-small{color:#64748b;font-size:15px;margin:4px 0 2px;font-family:'Inter',sans-serif}
.in-idr{color:#64748b;font-size:15px;text-align:right;padding-top:6px;font-family:'Inter',sans-serif}
.in-total{display:flex;justify-content:space-between;align-items:center;padding:10px 0;font-family:'Inter',sans-serif}
.in-total span{color:#334155;font-size:18px}
.in-total b{color:#0f766e;font-size:40px;font-weight:700}
.in-slots{background:#f8fafc;border-radius:10px;padding:16px 22px;margin:6px 0 10px;font-family:'Inter',sans-serif}
.in-slots b{display:block;color:#475569;font-weight:600;font-size:16px;margin-bottom:6px}
.in-slots span{color:#475569;font-weight:600;font-size:16px}
.in-box{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:16px 22px;margin:10px 0;font-family:'Inter',sans-serif}
.in-box .t{display:flex;align-items:center;gap:12px;color:#0f766e;font-weight:600;font-size:16px;margin-bottom:8px}
.in-box div.d{color:#475569;font-size:15px}
.cp-row{padding:9px 0!important}
[class*="st-key-infilt_"] [data-baseweb=select] > div{border:1px solid #cbd5e1!important;border-radius:10px!important;background:#fff!important;min-height:50px}
[class*="st-key-infilt_"] *{font-size:15px!important;font-family:'Inter',sans-serif!important}
.st-key-innote_av{background:#ecfdf8;border-radius:12px;padding:12px 20px}
.in-avnote{color:#475569;font-size:14px;font-family:'Inter',sans-serif}
.in-avnote b{display:block;color:#0f766e;font-size:15px;font-weight:600;margin-bottom:4px}
.in-th,.in-tl{padding:16px 0;font-family:'Inter',sans-serif;line-height:1.55}
.in-th b{display:block;color:#0f766e;font-size:17px;font-weight:600}
.in-th small{display:block;color:#64748b;font-size:13px;margin-bottom:4px}
.in-th span,.in-tl span{display:block;color:#334155;font-size:15px}
.in-tl b{display:block;color:#1e293b;font-size:15px;font-weight:600}
.in-tl small{display:block;color:#64748b;font-size:13px}
.in-tl span.none{color:#94a3b8}
</style>'''

# ---------- Small helpers ----------
def tl(t):return t.strftime('%I:%M %p').lstrip('0')
def dtl(d):return f'{fmt(d)} · {tl(d)}' if d else '—'
def money(v):return 'Not yet verified' if v is None else f'${v:,.2f}'
def cov_short(s,e):return f'{s:%b} {s.day} – {fmt(e)}'
def cov_long(s,e):return f'{fmt(s)} – {fmt(e)}'
def to_time(v):
    if isinstance(v,timedelta):return (datetime.min+v).time()
    return v
def parse_day(s):
    try:return datetime.strptime(s,'%b %d, %Y').date()
    except Exception:return None
def parse_dt(day,clock):
    try:return datetime.strptime(day+' '+clock,'%b %d, %Y %I:%M %p')
    except Exception:return datetime(2026,1,1)
def end_card():st.markdown('<div style="height:14px"></div>',unsafe_allow_html=True)

def fields_grid(items,cols=2):
    for k in range(0,len(items),cols):
        cs=st.columns(cols)
        for c,(label,value) in zip(cs,items[k:k+cols]):
            c.markdown(f'<div class="cp-l">{html.escape(label)}</div><div class="cp-v">{html.escape(str(value if value not in (None,"") else "—"))}</div>',unsafe_allow_html=True)

def kv_rows(items):
    st.markdown(''.join(f'<div class="cp-row"><span>{html.escape(k)}</span><b>{html.escape(str(v))}</b></div>' for k,v in items),unsafe_allow_html=True)

def pager(prefix,page_key,pages):
    y,z,w=st.columns(3,vertical_alignment='center')
    with y:
        with st.container(key=f'ingr_pg{prefix}_p'):
            if st.button('‹',key=f'inpgp{prefix}',disabled=S[page_key]<=1):S[page_key]-=1;st.rerun()
    z.markdown(f'<div class="in-pgtxt">Page {S[page_key]} of {pages}</div>',unsafe_allow_html=True)
    with w:
        with st.container(key=f'ingr_pg{prefix}_n'):
            if st.button('›',key=f'inpgn{prefix}',disabled=S[page_key]>=pages):S[page_key]+=1;st.rerun()

def foot(text,prefix,page_key,pages):
    x,y=st.columns([6,2.1],vertical_alignment='center')
    x.markdown(f'<div class="cp-foot" style="padding:6px 0">{html.escape(text)}</div>',unsafe_allow_html=True)
    with y:pager(prefix,page_key,pages)

def page_rows(rows,page_key,per_page):
    pages=max(1,-(-len(rows)//per_page));S[page_key]=min(max(S.get(page_key,1),1),pages)
    return rows[(S[page_key]-1)*per_page:S[page_key]*per_page],pages

def split_address(a):
    # "88 Example Ave, Mount Pleasant, MI 48858, US" -> parts
    m=re.match(r'^(.*?),\s*(.*?),\s*([A-Z]{2})\s*(\d{5})?,?\s*(.*)$',a or '')
    if not m:return dict(street=a if a and a!='—' else '',city='',state='',zip='',country='')
    return dict(street=m.group(1),city=m.group(2),state=m.group(3),zip=m.group(4) or '',country=m.group(5) or '')

# ---------- Loading data ----------
def load_db(uid):
    u=query("SELECT u.FirstName,u.LastName,u.Email,i.CountryCode,i.WorkPhone FROM User u JOIN IntakeStaff i ON i.IntakeStaffID=u.UserID WHERE u.UserID=%s",(uid,))[0]
    prof=dict(first=u['FirstName'],last=u['LastName'],email=u['Email'],code=u['CountryCode'],phone=u['WorkPhone'])
    clients={}
    for c in query("SELECT u.UserID,u.FirstName,u.LastName,u.Email,u.AccountStatus,u.CreatedAt,c.* FROM User u JOIN Client c ON c.ClientID=u.UserID ORDER BY u.LastName,u.FirstName",()):
        clients[c['UserID']]=dict(key=c['UserID'],label='#'+str(c['UserID']),first=c['FirstName'],last=c['LastName'],name=c['FirstName']+' '+c['LastName'],email=c['Email'],dob=c['DateOfBirth'],gender=c['Gender'],
                                 code=c['CountryCode'],phone=c['PhoneNumber'],contact=c['PreferredContactMethod'] or '—',street=c['Street'],city=c['City'],state=c['State'],zip=c['ZipCode'],country=c['Country'],
                                 status=c['AccountStatus'],created=c['CreatedAt'])
    reasons={};slots={}
    for r in query("SELECT rr.RequestID,rs.ReasonName,rr.OtherDescription FROM RequestReason rr JOIN Reason rs ON rs.ReasonID=rr.ReasonID",()):
        reasons.setdefault(r['RequestID'],[]).append(r['ReasonName']+(f" ({r['OtherDescription']})" if r['OtherDescription'] else ''))
    for s in query("SELECT RequestID,PreferredDate,PreferredTime FROM RequestPreferredSlot ORDER BY SlotID",()):
        if s['PreferredDate'] and s['PreferredTime'] is not None:slots.setdefault(s['RequestID'],[]).append(datetime.combine(s['PreferredDate'],to_time(s['PreferredTime'])))
    requests=[]
    for q in query("SELECT * FROM Request ORDER BY SubmittedAt DESC,RequestID DESC",()):
        c=clients.get(q['ClientID'])
        requests.append(dict(key=q['RequestID'],label='#'+str(q['RequestID']),ckey=q['ClientID'],client=c['name'] if c else '—',service=q['ServiceType'],format=q['PreferredSessionFormat'],
                             tgender=q['PreferredTherapistGender'] or '',tage=q['PreferredTherapistAgeGroup'] or '',info=q['AdditionalInformation'] or '',tpref=q['AdditionalTherapistPreferences'] or '',
                             status=q['RequestStatus'],submitted=q['SubmittedAt'],reasons=', '.join(reasons.get(q['RequestID'],[])) or '—',slots=slots.get(q['RequestID'],[]),src=None))
    therapists=[(t['UserID'],'Dr. '+t['FirstName']+' '+t['LastName']) for t in query("SELECT u.UserID,u.FirstName,u.LastName FROM User u JOIN Therapist t ON t.TherapistID=u.UserID WHERE u.AccountStatus='Active' ORDER BY u.LastName",())]
    appts=[]
    for a in query("SELECT a.*,tu.FirstName AS TF,tu.LastName AS TL,bu.FirstName AS BF,bu.LastName AS BL FROM Appointment a JOIN User tu ON tu.UserID=a.TherapistID JOIN User bu ON bu.UserID=a.CreatedBy ORDER BY a.AppointmentDateTime DESC",()):
        c=clients.get(a['ClientID']);loc=a['MeetingLocation'] or '—'
        if loc.startswith('http'):loc='Online'
        appts.append(dict(key=a['AppointmentID'],label='#'+str(a['AppointmentID']),ckey=a['ClientID'],client=c['name'] if c else '—',tkey=a['TherapistID'],therapist='Dr. '+a['TF']+' '+a['TL'],
                          dt=a['AppointmentDateTime'],mode=a['AppointmentType'],location=loc,status=a['AppointmentStatus'],by=a['BF'][0]+'. '+a['BL']))
    ins=[]
    for i in query("SELECT * FROM Insurance ORDER BY InsuranceID DESC",()):
        c=clients.get(i['ClientID'])
        ins.append(dict(key=i['InsuranceID'],label='#INS-'+str(i['InsuranceID']),ckey=i['ClientID'],client=c['name'] if c else '—',provider=i['ProviderName'],plan=i['PlanName'],amount=float(i['Coverage']) if i['Coverage'] is not None else None,
                        start=i['CoverageStartDate'],end=i['CoverageEndDate'],status=i['EligibilityStatus'],src=None))
    invs=[]
    for v in query("SELECT * FROM Invoice ORDER BY IssueDateTime DESC,InvoiceID DESC",()):
        invs.append(dict(key=v['InvoiceID'],label='#INV-'+str(v['InvoiceID']),akey=v['AppointmentID'],ikey=v['InsuranceID'],issued=v['IssueDateTime'],total=float(v['TotalAmount']),
                         insurance=float(v['InsuranceAmount'] or 0),patient=float(v['PatientAmount']),status=v['PaymentStatus']))
    # Therapists page: contact details, specializations, service mode and recorded availability
    tspecs={};tav={}
    for r in query("SELECT ts.TherapistID,s.SpecializationName FROM TherapistSpecialization ts JOIN Specialization s ON s.SpecializationID=ts.SpecializationID ORDER BY s.SpecializationID",()):
        tspecs.setdefault(r['TherapistID'],[]).append(r['SpecializationName'])
    for r in query("SELECT TherapistID,AvailableDate,StartTime,EndTime FROM TherapistAvailability ORDER BY AvailableDate,StartTime",()):
        tav.setdefault(r['TherapistID'],[]).append((r['AvailableDate'],to_time(r['StartTime']),to_time(r['EndTime'])))
    tlist=[dict(id=t['UserID'],name=t['FirstName']+' '+t['LastName'],gender=t['Gender'] or '—',status=t['AccountStatus'],license=t['LicenseNumber'] or '—',email=t['Email'],
                phone=((t['CountryCode'] or '')+' '+(t['PhoneNumber'] or '')).strip() or '—',mode=t['ServiceMode'] or '—',specs=tspecs.get(t['UserID'],[]),avail=tav.get(t['UserID'],[]))
           for t in query("SELECT u.UserID,u.FirstName,u.LastName,u.Email,u.AccountStatus,t.Gender,t.CountryCode,t.PhoneNumber,t.LicenseNumber,t.ServiceMode FROM User u JOIN Therapist t ON t.TherapistID=u.UserID ORDER BY u.UserID",())]
    return dict(prof=prof,clients=clients,requests=requests,therapists=therapists,appts=appts,ins=ins,invs=invs,tlist=tlist)

def load_demo():
    init_intake()
    clients={}
    for n,c in S.ic.items():
        first,last=(n.split(' ',1)+[''])[:2];addr=split_address(c['address'])
        clients[n]=dict(key=n,label=c['id'],first=first,last=last,name=n,email=c['email'],dob=parse_day(c['dob']),gender=c['gender'],code='',phone=c['phone'],contact=c['contact'],
                        status='Active',created=datetime(2026,10,29,8,45) if n=='Sam Patel' else None,**addr)
    for email,u in S.get('accounts',{}).items():
        p=u['profile'];n=p['first']+' '+p['last']
        if n not in clients:
            addr=split_address(p.get('address',''))
            clients[n]=dict(key=n,label='—',first=p['first'],last=p['last'],name=n,email=email,dob=p.get('dob'),gender=p.get('gender',''),code='',phone=p.get('phone',''),contact=p.get('contact',''),status='Active',created=None,**addr)
        for r in u.get('requests',[]):
            if not any(x['id']==r[0] and x['client']==n for x in S.iq) and not (u.get('demo') and int(r[0][1:])<=1052):
                S.iq.append(dict(id=r[0],client=n,service=r[1],mode=r[2],pref=r[3]+' · '+r[4],submitted=r[5],status=r[6]))
    requests=[]
    for q in S.iq:
        g,a=(q['pref'].split(' · ')+[''])[:2] if ' · ' in q['pref'] else ('','')
        is48=q['id']=='#1048'
        requests.append(dict(key=q['id'],label=q['id'],ckey=q['client'],client=q['client'],service=q['service'],format=q['mode'],tgender=g,tage=a,
                             info='Prefers evening sessions.' if is48 else '',tpref='',status=q['status'],submitted=datetime.combine(parse_day(q['submitted']) or date(2026,1,1),time(8,45)),
                             reasons='Anxiety or Stress' if is48 else '—',slots=[datetime(2026,11,3,10),datetime(2026,11,5,14,30)] if is48 else [],src=q))
    therapists=[('Dr. Emily Carter','Dr. Emily Carter'),('Dr. Marcus Reed','Dr. Marcus Reed')]
    appts=[dict(key=a['id'],label=a['id'],ckey=a['client'],client=a['client'],tkey=a['therapist'],therapist=a['therapist'],dt=parse_dt(a['day'],a['clock']),mode=a['mode'],location=a['location'],status=a['status'],by=a['by']) for a in S.ia]
    ins=[dict(key=i['id'],label=i['id'],ckey=i['client'],client=i['client'],provider=i['provider'],plan=i['plan'],amount=i['amount'],start=i['start'],end=i['end'],status=i['status'],src=i) for i in S.ii]
    invs=[]
    for v in S.iv:
        ik=next((i['id'] for i in S.ii if i['client']==v['client'] and v['insurance']),None)
        issued=datetime.combine(parse_day(v['issued']) or date(2026,1,1),time(9,30))
        invs.append(dict(key=v['id'],label=v['id'],akey=v['appointment'],ikey=ik,issued=issued,total=float(v['total']),insurance=float(v['insurance']),patient=float(v['total']-v['insurance']),status=v['status']))
    tlist=[dict(id='U-102',name='Emily Carter',gender='Female',status='Active',license='MI-LPC-6401012846',email='emily.carter@centerofhope.example',phone='+1 (555) 010-1182',mode='Both',
                specs=['Anxiety or Stress','Life Transitions or Adjustment'],avail=[(date(2026,11,3),time(10),time(11)),(date(2026,11,4),time(14),time(16)),(date(2026,11,6),time(9),time(12))]),
           dict(id='U-103',name='Marcus Reed',gender='Male',status='Active',license='MI-LPC-6401013952',email='marcus.reed@centerofhope.example',phone='+1 (555) 010-1190',mode='In-Person',
                specs=['Relationship or Family Issues'],avail=[(date(2026,11,5),time(13),time(17)),(date(2026,11,12),time(9),time(12))])]
    return dict(prof=dict(S.ip),clients=clients,requests=requests,therapists=therapists,appts=appts,ins=ins,invs=invs,tlist=tlist)


def intake_portal():
    from client_portal import CLIENT_CSS,page_head,table_head,cell,badge,REQUEST_COLORS,APPT_COLORS,INS_COLORS,GREY,BLUE,GREEN,RED,YELLOW,time_options,time_label
    INV_COLORS={'Unpaid':YELLOW,'Partially Paid':YELLOW,'Paid':GREEN,'Overdue':RED,'Waived':GREY}
    ACCT_COLORS={'Active':GREEN,'Inactive':RED,'Suspended':YELLOW}
    db=S.get('db_user');uid=db['id'] if db and 'Intake Staff' in db.get('roles',[]) else None
    # ---------- Load everything once per login ----------
    if S.get('in_uid','none')!=uid:
        try:D=load_db(uid) if uid else load_demo()
        except Exception as e:
            st.error('Could not load intake data from the database: '+str(e));st.stop()
        S.in_uid=uid;S.in_data=D
        for k in ['in_sel_req','in_sel_client','in_sel_ins','in_sel_inv','in_sched_req','in_edit_ins']:S.pop(k,None)
    elif uid and S.route in ('Request Queue','Appointments','Clients','Therapists','Insurance Verification','Insurance Records','Invoices'):
        # Everything is saved in MySQL, so list pages reload to show the newest client requests and insurance
        try:S.in_data=load_db(uid)
        except Exception as e:st.error('Could not refresh data from the database: '+str(e))
    D=S.in_data;P=D['prof'];clients=D['clients']
    st.markdown((CLIENT_CSS+IN_CSS).replace('\n',' '),unsafe_allow_html=True)

    def client_ins(ck):return [i for i in D['ins'] if i['ckey']==ck]
    def client_appts(ck):return sorted([a for a in D['appts'] if a['ckey']==ck],key=lambda a:a['dt'],reverse=True)
    def client_reqs(ck):return [r for r in D['requests'] if r['ckey']==ck]
    def appt(k):return next((a for a in D['appts'] if a['key']==k),None)
    def insr(k):return next((i for i in D['ins'] if i['key']==k),None)
    def pref_text(r):return ' · '.join(v for v in [r['tgender'],r['tage']] if v) or 'No Preference'
    def phone(c):return (c['code']+' '+c['phone']).strip() if c else '—'
    def save_db(sql,params):
        # Write to MySQL for database users; demo users only change the session copy
        if not uid:return True
        try:execute(sql,params);return True
        except Exception as e:st.error('Could not save to the database: '+str(e));return False
    def save_ins_status(i,s):return save_db("UPDATE Insurance SET EligibilityStatus=%s WHERE InsuranceID=%s",(s,i['key']))
    def set_ins_status(i,s):
        i['status']=s
        if i.get('src'):i['src']['status']=s
    def set_req_status(r,s):
        r['status']=s
        if r.get('src'):
            r['src']['status']=s
            for u in S.get('accounts',{}).values():
                if u['profile']['first']+' '+u['profile']['last']==r['client']:
                    for x in u['requests']:
                        if x[0]==r['label']:x[6]=s
    def open_page(route,**sel):
        for k,v in sel.items():S[k]=v
        go(route)

    # ================= SIDEBAR =================
    nav=[('Request Queue',':material/format_list_bulleted:'),('Clients',':material/group:'),('Therapists',':material/groups:'),('Appointments',':material/calendar_today:'),('Insurance Verification',':material/shield:'),
         ('Insurance Records',':material/file_copy:'),('Invoices',':material/request_quote:'),('My Profile',':material/person:')]
    parent={'Request Details':'Request Queue','Schedule Appointment':'Appointments' if not S.get('in_sched_req') else 'Request Queue','Client Detail':'Clients','Add Client':'Clients',
            'Insurance Detail':'Insurance Records','Edit Insurance':'Insurance Records','Invoice Details':'Invoices'}
    with st.sidebar:
        st.markdown(f'<div class="cp-brand"><div class="cp-logo">♡</div><div>Center of Hope<br>Counseling</div></div>'
                    f'<div class="cp-user">{html.escape(P["first"]+" "+P["last"])}<span>Intake Staff</span></div>',unsafe_allow_html=True)
        for label,ic in nav:
            active=S.route==label or parent.get(S.route)==label
            if st.button(label,icon=ic,key='innav'+label,use_container_width=True,type='primary' if active else 'secondary'):
                S.pop('in_sched_req',None);go(label)
        with st.container(key='sb_bottom'):
            st.divider()
            if st.button('Log Out',icon=':material/logout:',key='inlogout'):
                S.user=None;S.role='Client';S.pop('in_uid',None);go('Login')
    msg=S.pop('in_saved',None)
    if msg:st.markdown('<style>.in-toast{position:fixed;top:72px;right:28px;z-index:999999;max-width:460px;background:#0f766e;color:#fff;font-size:18px;font-weight:600;line-height:1.4;padding:18px 24px;border-radius:12px;box-shadow:0 12px 32px rgba(15,23,42,.25);animation:intoast 10.6s forwards} @keyframes intoast{0%{opacity:0;transform:translateY(-12px)} 3%{opacity:1;transform:none} 95%{opacity:1} 100%{opacity:0;visibility:hidden}}</style><div class="in-toast">✓ '+html.escape(msg)+'</div>',unsafe_allow_html=True)
    route=S.route

    # ================= REQUEST QUEUE =================
    if route=='Request Queue':
        page_head('Request Queue','Review incoming counseling requests and schedule appointments.')
        a,b=st.columns([3.2,1.3],vertical_alignment='center')
        with a:
            with st.container(key='pills'):f=filters(['All']+REQ_STATUSES,'in_rq_f')
        with b:
            with st.container(key='insearch'):q=st.text_input('Search',placeholder='Search by client or request ID',label_visibility='collapsed',key='in_rq_q').lower().strip()
        rows=[r for r in D['requests'] if (f=='All' or r['status']==f) and (not q or q in (r['client']+' '+r['label']).lower())]
        shown,pages=page_rows(rows,'in_pg_q',6)
        with st.container(key='tbl'):
            widths=[.9,1.5,1.8,1.1,1.5,1.3,1.3,.6]
            table_head(widths,['Request','Client','Service Type','Format','Preferred Therapist','Submitted','Status',''])
            for r in shown:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],r['label']);cell(c[1],r['client']);cell(c[2],r['service']);cell(c[3],r['format']);cell(c[4],pref_text(r));cell(c[5],fmt(r['submitted']))
                c[6].markdown(badge(r['status'],REQUEST_COLORS),unsafe_allow_html=True)
                if c[7].button('View',key=f"inrq{r['key']}"):open_page('Request Details',in_sel_req=r['key'])
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No requests found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} of {len(rows)} requests','q','in_pg_q',pages)

    # ================= REQUEST DETAILS =================
    elif route=='Request Details':
        r=next((x for x in D['requests'] if x['key']==S.get('in_sel_req')),None)
        if not r:go('Request Queue')
        c=clients.get(r['ckey'])
        page_head('Request '+r['label'],f"Submitted {fmt(r['submitted'])} by {r['client']}")
        a,b=st.columns([3,2],vertical_alignment='center')
        a.markdown(badge(r['status'],REQUEST_COLORS),unsafe_allow_html=True)
        with b:
            x,y=st.columns(2)
            with x:
                with st.container(key='ingr_inbw_decline'):
                    if st.button('Decline Request',disabled=r['status'] in ('Cancelled','Closed')):
                        if not save_db("UPDATE Request SET RequestStatus='Cancelled' WHERE RequestID=%s",(r['key'],)):st.stop()
                        set_req_status(r,'Cancelled');S.in_saved=f"Request {r['label']} was declined.";go('Request Queue')
            with y:
                with st.container(key='ingr_inbt_sched'):
                    if st.button('Schedule Appointment',icon=':material/calendar_today:',disabled=r['status'] in ('Cancelled','Closed')):open_page('Schedule Appointment',in_sched_req=r['key'])
        st.write('')
        # Row 1: Client Information | Request Details
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='incard_eq_rclient'):
                st.markdown('<div class="cp-sec">Client Information</div>',unsafe_allow_html=True)
                if c:
                    fields_grid([('Name',c['name']),('Date of Birth',fmt(c['dob']) if c['dob'] else '—'),('Gender',c['gender']),('Phone',phone(c)),('Email',c['email']),('Preferred Contact',c['contact'])])
                    addr=', '.join(v for v in [c['street'],c['city'],(c['state']+' '+c['zip']).strip(),c['country']] if v)
                    fields_grid([('Address',addr or '—')],cols=1)
                else:fields_grid([('Name',r['client'])],cols=1)
                end_card()
        with b:
            with st.container(key='incard_eq_rdet'):
                st.markdown('<div class="cp-sec">Request Details</div>',unsafe_allow_html=True)
                fields_grid([('Service Type',r['service']),('Session Format',r['format']),('Therapist Gender',r['tgender'] or 'No Preference'),('Therapist Age Group',r['tage'] or 'No Preference'),
                             ('Reasons',r['reasons']),('Additional Information',r['info'] or 'None provided')])
                end_card()
        # Row 2: Insurance | Preferred Appointment Slots
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='incard_eq_rins'):
                st.markdown('<div class="cp-sec">Insurance</div>',unsafe_allow_html=True)
                il=client_ins(r['ckey'])
                if il:
                    i=il[0]
                    fields_grid([('Provider',i['provider']),('Plan',i['plan']),('Coverage',cov_short(i['start'],i['end'])),('Insurance Coverage',money(i['amount']))])
                    st.markdown(f'<div class="in-inline"><span class="lbl">Eligibility</span>{badge(i["status"],INS_COLORS)}</div>',unsafe_allow_html=True)
                else:st.markdown('<div class="in-txt">No insurance on file for this client.</div>',unsafe_allow_html=True)
                end_card()
        with b:
            with st.container(key='incard_eq_rslots'):
                st.markdown('<div class="cp-sec">Preferred Appointment Slots</div>',unsafe_allow_html=True)
                if r['slots']:fields_grid([(f'Slot {k+1}',dtl(s)) for k,s in enumerate(r['slots'])])
                else:st.markdown('<div class="in-txt">No preferred slots provided.</div>',unsafe_allow_html=True)
                end_card()

    # ================= SCHEDULE APPOINTMENT =================
    elif route=='Schedule Appointment':
        r=next((x for x in D['requests'] if x['key']==S.get('in_sched_req')),None)
        page_head('Schedule Appointment',f"Book an appointment for request {r['label']}." if r else 'Book an appointment for a client.')
        names=sorted(clients.values(),key=lambda c:c['name'])
        tnames=[t[1] for t in D['therapists']]
        opts=time_options()
        with st.container(key='incard_sched'):
            st.markdown('<div class="cp-sec">Appointment Details</div>',unsafe_allow_html=True)
            with st.form('in_sched_form'):
                a,b=st.columns(2,gap='medium')
                if r:
                    a.text_input('Client *',f"{r['client']} — Request {r['label']}",disabled=True)
                    cl=clients.get(r['ckey'])
                else:
                    cl=a.selectbox('Client *',names,index=None,placeholder='Select client',format_func=lambda c:f"{c['name']} · {c['label']}")
                th=b.selectbox('Therapist *',tnames,index=None,placeholder='Select therapist')
                a,b=st.columns(2,gap='medium')
                d=a.date_input('Appointment Date *',value=None,min_value=date.today(),format='MM/DD/YYYY')
                t=b.selectbox('Time *',opts,index=None,placeholder='Select time',format_func=time_label)
                a,b=st.columns(2,gap='medium')
                fmt_default=1 if r and r['format']=='In-Person' else 0
                mode=a.selectbox('Session Format *',['Online','In-Person'],index=fmt_default)
                a.markdown('<div class="in-small" style="font-size:14px;margin-top:-6px">Options: Online, In-Person</div>',unsafe_allow_html=True)
                loc=b.text_input('Meeting Location / Link',placeholder='Room number or video link')
                st.divider()
                if r and r['slots']:
                    st.markdown('<div class="in-slots"><b>Client’s preferred slots</b>'+' &nbsp;|&nbsp; '.join(f'<span>{html.escape(dtl(s))}</span>' for s in r['slots'])+'</div>',unsafe_allow_html=True)
                x,y,z=st.columns([4,.9,1.6],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='inrt_inbw_scancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='inrt_inbt_ssave'):save=st.form_submit_button('Schedule Appointment',use_container_width=True)
            if cancel:
                if r:go('Request Details')
                else:go('Appointments')
            if save:
                if not cl or not th or d is None or t is None:st.error('Please complete all required fields.')
                else:
                    when=datetime.combine(d,t);tkey=next(k for k,n in D['therapists'] if n==th)
                    if any(x['tkey']==tkey and x['dt']==when and x['status']=='Scheduled' for x in D['appts']):st.error('This therapist already has an appointment at that time.')
                    elif any(x['ckey']==cl['key'] and x['dt']==when and x['status']=='Scheduled' for x in D['appts']):st.error('This client already has an appointment at that time.')
                    else:
                        location=loc.strip() or ('Online' if mode=='Online' else 'Center of Hope')
                        by=P['first'][0]+'. '+P['last']
                        if uid:
                            if not isinstance(cl['key'],int) or not isinstance(tkey,int):st.error('This client or therapist is not saved in the database yet.');st.stop()
                            try:
                                with transaction() as cur:
                                    cur.execute("INSERT INTO Appointment (ClientID,TherapistID,AppointmentDateTime,AppointmentType,MeetingLocation,AppointmentStatus,CreatedBy) VALUES (%s,%s,%s,%s,%s,'Scheduled',%s)",(cl['key'],tkey,when,mode,location,uid))
                                    akey=cur.lastrowid
                                    if r:cur.execute("UPDATE Request SET RequestStatus='Scheduled' WHERE RequestID=%s",(r['key'],))
                            except Exception as e:
                                st.error('Could not save the appointment: '+str(e));st.stop()
                            label='#'+str(akey)
                        else:
                            akey=label='#'+str(3000+len(D['appts'])+1)
                        D['appts'].insert(0,dict(key=akey,label=label,ckey=cl['key'],client=cl['name'],tkey=tkey,therapist=th,dt=when,mode=mode,location=location,status='Scheduled',by=by))
                        if not uid:S.ia.insert(0,dict(id=label,client=cl['name'],day=fmt(when),clock=tl(when),therapist=th,mode=mode,location=location,status='Scheduled',by=by,new=True))
                        if r:set_req_status(r,'Scheduled')
                        S.pop('in_sched_req',None);S.in_saved=f"Appointment {label} scheduled for {cl['name']}.";go('Appointments')

    # ================= THERAPISTS =================
    elif route=='Therapists':
        page_head('Therapists','Browse therapist information, specializations, service modes and recorded availability.')
        TL=D.get('tlist',[])
        def trange(s,e):
            a,b=tl(s),tl(e)
            return (a[:-3] if a[-2:]==b[-2:] else a)+'–'+b
        all_specs=sorted({x for t in TL for x in t['specs']})
        a,b,c,d=st.columns([1.3,1.3,1,1],vertical_alignment='center')
        with a:
            with st.container(key='insearch'):q=st.text_input('Search',placeholder='Search by name or license',label_visibility='collapsed',key='in_th_q').lower().strip()
        with b:
            with st.container(key='infilt_spec'):fs=st.selectbox('Specialization',['All specializations']+all_specs,label_visibility='collapsed',key='in_th_spec')
        with c:
            with st.container(key='infilt_mode'):fm=st.selectbox('Service mode',['All service modes','In-Person','Online','Both'],label_visibility='collapsed',key='in_th_mode')
        with d:
            with st.container(key='infilt_stat'):fstat=st.selectbox('Status',['All statuses','Active','Inactive','Suspended'],label_visibility='collapsed',key='in_th_stat')
        rows=[t for t in TL if (not q or q in (t['name']+' '+t['license']).lower()) and (fs=='All specializations' or fs in t['specs'])
              and (fm=='All service modes' or t['mode']==fm) and (fstat=='All statuses' or t['status']==fstat)]
        # Month of recorded windows: this month if it has windows, otherwise the latest month that does
        months=sorted({(w[0].year,w[0].month) for t in TL for w in t['avail']})
        now=(date.today().year,date.today().month)
        default=now if now in months else (max([m for m in months if m<=now],default=months[-1]) if months else now)
        nxt=[(now[0]+(now[1]+k-1)//12,(now[1]+k-1)%12+1) for k in (1,2)]
        months=sorted(set(months)|{now}|set(nxt))
        mlabel=lambda m:date(m[0],m[1],1).strftime('%B %Y')
        st.write('')
        with st.container(key='innote_av'):
            x,y=st.columns([4,1],vertical_alignment='center')
            with y:
                with st.container(key='infilt_month'):sel=st.selectbox('Month',months,index=months.index(default),format_func=mlabel,label_visibility='collapsed',key='in_th_month')
            win=lambda t:[w for w in t['avail'] if (w[0].year,w[0].month)==sel]
            nwin=sum(len(win(t)) for t in TL)
            past=' Windows dated before today are past records, not live booking availability.' if any(w[0]<date.today() for t in TL for w in win(t)) else ''
            x.markdown(f'<div class="in-avnote" style="padding-bottom:24px"><b>Recorded availability · {mlabel(sel)}</b>{len(TL)} therapists and {nwin} recorded windows.{past}</div>',unsafe_allow_html=True)
        st.write('')
        with st.container(key='tbl'):
            widths=[2.2,2.1,1.2,2]
            table_head(widths,['Therapist &amp; contact','Specializations','Service mode',f'Availability · {date(sel[0],sel[1],1).strftime("%b %Y")}'])
            for t in rows:
                c=st.columns(widths,vertical_alignment='top')
                c[0].markdown(f'<div class="in-th"><b>{html.escape(t["name"])}</b><small>#{html.escape(str(t["id"]))} · {html.escape(t["gender"])} · {html.escape(t["status"])}</small>'
                              f'<span>{html.escape(t["license"])}</span><span>{html.escape(t["email"])}</span><span>{html.escape(t["phone"])}</span></div>',unsafe_allow_html=True)
                c[1].markdown('<div class="in-tl">'+''.join(f'<span>{html.escape(x)}</span>' for x in t['specs'])+('' if t['specs'] else '<span>—</span>')+'</div>',unsafe_allow_html=True)
                c[2].markdown(f'<div class="in-tl"><b>{html.escape(t["mode"])}</b>'+('<small>In-Person &amp; Online</small>' if t['mode']=='Both' else '')+'</div>',unsafe_allow_html=True)
                ws=win(t)
                c[3].markdown('<div class="in-tl">'+(''.join(f'<span>{w[0]:%b} {w[0].day} · {trange(w[1],w[2])}</span>' for w in ws) if ws else '<span class="none">No recorded windows this month</span>')+'</div>',unsafe_allow_html=True)
                st.markdown('<div style="border-top:1px solid #cbd5e1;margin:2px 0"></div>',unsafe_allow_html=True)
            if not rows:st.markdown('<div class="cp-tnote">No therapists match these filters.</div>',unsafe_allow_html=True)
            shown_w=sum(len(win(t)) for t in rows)
            text=(f'Showing all {len(rows)} therapists' if len(rows)==len(TL) else f'Showing {len(rows)} of {len(TL)} therapists')+f' · {shown_w} recorded availability windows'
            st.markdown(f'<div class="cp-foot" style="padding:14px 32px 4px">{html.escape(text)}</div>',unsafe_allow_html=True)

    # ================= APPOINTMENTS =================
    elif route=='Appointments':
        page_head('Appointments','All scheduled and completed appointments.')
        a,b=st.columns([3.6,1],vertical_alignment='center')
        with a:
            with st.container(key='pills'):f=filters(['All']+APPT_STATUSES,'in_ap_f')
        with b:
            with st.container(key='inrt_inbt_newappt'):
                if st.button('New Appointment',icon=':material/add:'):S.pop('in_sched_req',None);go('Schedule Appointment')
        th_opts=['Therapist']+sorted({x['therapist'] for x in D['appts']});th=S.get('in_ap_th','Therapist')
        if th not in th_opts:th='Therapist'
        rows=sorted([x for x in D['appts'] if (f=='All' or x['status']==f) and (th=='Therapist' or x['therapist']==th)],key=lambda x:x['dt'],reverse=True)
        shown,pages=page_rows(rows,'in_pg_a',5)
        with st.container(key='tbl'):
            widths=[1.3,1.2,1.3,1,1.7,1.1,1]
            c=st.columns(widths,vertical_alignment='center')
            for j,h in enumerate(['Date &amp; Time','Client','','Type','Location','Status','Created By']):c[j].markdown(f'<div class="cp-h">{h}</div>',unsafe_allow_html=True)
            with c[2]:
                with st.container(key='insel_ther'):st.selectbox('Therapist',th_opts,key='in_ap_th',label_visibility='collapsed')
            st.divider()
            for x in shown:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],fmt(x['dt']),tl(x['dt']),bold=True);cell(c[1],x['client']);cell(c[2],x['therapist']);cell(c[3],x['mode']);cell(c[4],x['location'])
                c[5].markdown(badge(x['status'],APPT_COLORS),unsafe_allow_html=True);cell(c[6],x['by'])
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No appointments found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} of {len(rows)} appointments','a','in_pg_a',pages)

    # ================= CLIENTS =================
    elif route=='Clients':
        page_head('Clients','Browse and manage client records.')
        _,a,b=st.columns([3.4,1.1,.9],vertical_alignment='center')
        with a:
            with st.container(key='insearch'):q=st.text_input('Search',placeholder='Search clients',label_visibility='collapsed',key='in_cl_q').lower().strip()
        with b:
            with st.container(key='inrt_inbt_addclient'):
                if st.button('Add Client',icon=':material/add:'):go('Add Client')
        rows=[c for c in sorted(clients.values(),key=lambda c:c['name']) if not q or q in (c['name']+' '+c['email']+' '+c['label']).lower()]
        shown,pages=page_rows(rows,'in_pg_c',4)
        with st.container(key='tbl'):
            widths=[1.8,1.1,1.4,1.2,1.2,1.2,.6]
            table_head(widths,['Client','Date of Birth','Phone','Preferred Contact','Insurance','Appointments',''])
            for x in shown:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],x['name'],x['email'],bold=True);cell(c[1],fmt(x['dob']) if x['dob'] else '—');cell(c[2],phone(x));cell(c[3],x['contact'])
                il=client_ins(x['key'])
                c[4].markdown(badge(il[0]['status'],INS_COLORS) if il else '<div class="cp-c">—</div>',unsafe_allow_html=True)
                cell(c[5],str(len(client_appts(x['key']))))
                if c[6].button('View',key=f"incl{x['key']}"):S.in_ctab='Overview';open_page('Client Detail',in_sel_client=x['key'])
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No clients found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} of {len(rows)} clients','c','in_pg_c',pages)

    # ================= CLIENT DETAIL =================
    elif route=='Client Detail':
        c=clients.get(S.get('in_sel_client'))
        if not c:go('Clients')
        reqs=client_reqs(c['key']);il=client_ins(c['key']);al=client_appts(c['key'])
        page_head('Client Detail',f"{c['name']} · Client {c['label']}")
        a,b=st.columns([4,1.2],vertical_alignment='center')
        a.markdown(badge(c['status'],ACCT_COLORS),unsafe_allow_html=True)
        with b:
            with st.container(key='inrt_inbw_backcl'):
                if st.button('Back to Clients',icon=':material/arrow_back:'):go('Clients')
        st.write('')
        with st.container(key='intabs'):
            tabs=[f'Overview',f'Requests ({len(reqs)})',f'Insurance ({len(il)})',f'Appointments ({len(al)})']
            tab=st.radio('Tab',tabs,horizontal=True,label_visibility='collapsed',key='in_ctab_'+str(c['key'])).split(' (')[0]
        st.write('')
        if tab=='Overview':
            a,b=st.columns(2,gap='medium')
            with a:
                with st.container(key='incard_eq_acct'):
                    st.markdown('<div class="cp-sec">Account &amp; Contact</div>',unsafe_allow_html=True)
                    fields_grid([('First Name',c['first']),('Last Name',c['last'])])
                    fields_grid([('Email',c['email'])],cols=1)
                    fields_grid([('Date of Birth',fmt(c['dob']) if c['dob'] else '—'),('Gender',c['gender']),('Country Code / Phone',phone(c)),('Preferred Contact',c['contact'])])
                    fields_grid([('Street',c['street'] or '—')],cols=1)
                    fields_grid([('City / State',', '.join(v for v in [c['city'],c['state']] if v) or '—'),('ZIP Code / Country',' · '.join(v for v in [c['zip'],c['country']] if v) or '—')])
                    st.divider()
                    fields_grid([('Account Status',c['status']),('Created At',dtl(c['created']) if c['created'] else '—')])
                    end_card()
            with b:
                with st.container(key='incard_eq_latest'):
                    if reqs:
                        r=reqs[0]
                        st.markdown(f'<div class="cp-sec">Latest Request · {html.escape(r["label"])}</div>',unsafe_allow_html=True)
                        x,y=st.columns([2,1.3],vertical_alignment='center')
                        x.markdown(badge(r['status'],REQUEST_COLORS),unsafe_allow_html=True)
                        with y:
                            with st.container(key='inrt_inlk_viewreq'):
                                if st.button('View Request →'):open_page('Request Details',in_sel_req=r['key'])
                        fields_grid([('Submitted',fmt(r['submitted'])),('Service Type',r['service']),('Session Format',r['format']),('Preferred Therapist',pref_text(r))])
                        fields_grid([('Reasons',r['reasons']),('Additional Information',r['info'] or 'None provided'),('Additional Therapist Preferences',r['tpref'] or 'None provided'),
                                     ('Preferred Slots',' / '.join(f"{s:%b} {s.day} · {tl(s)}" for s in r['slots']) or 'None provided')],cols=1)
                    else:
                        st.markdown('<div class="cp-sec">Latest Request</div><div class="in-txt">This client has not submitted a counseling request.</div>',unsafe_allow_html=True)
                    end_card()
            a,b=st.columns(2,gap='medium')
            with a:
                with st.container(key='incard_eq_cins'):
                    st.markdown('<div class="cp-sec">Insurance</div>',unsafe_allow_html=True)
                    if il:
                        i=il[0]
                        fields_grid([('Provider',i['provider']),('Plan',i['plan']),('Coverage',cov_short(i['start'],i['end'])),('Insurance Coverage',money(i['amount']))])
                        st.write('')
                        x,y=st.columns([2,1.3],vertical_alignment='center')
                        x.markdown(badge(i['status'],INS_COLORS),unsafe_allow_html=True)
                        with y:
                            with st.container(key='inrt_inlk_viewins'):
                                if st.button('View Insurance →'):open_page('Insurance Detail',in_sel_ins=i['key'])
                    else:st.markdown('<div class="in-txt">No insurance on file.</div>',unsafe_allow_html=True)
                    end_card()
            with b:
                with st.container(key='incard_eq_next'):
                    up=sorted([x for x in al if x['status']=='Scheduled'],key=lambda x:x['dt'])
                    nx=up[0] if up else (al[0] if al else None)
                    if nx:
                        st.markdown(f'<div class="cp-sec">{"Next" if up else "Latest"} Appointment · {html.escape(nx["label"])}</div>',unsafe_allow_html=True)
                        fields_grid([('Date & Time',dtl(nx['dt'])),('Therapist',nx['therapist']),('Type',nx['mode']),('Meeting Location',nx['location'])])
                        st.write('')
                        x,y=st.columns([2,1.3],vertical_alignment='center')
                        x.markdown(badge(nx['status'],APPT_COLORS),unsafe_allow_html=True)
                        with y:
                            with st.container(key='inrt_inlk_viewappt'):
                                if st.button('View Appointment →'):go('Appointments')
                    else:st.markdown('<div class="cp-sec">Next Appointment</div><div class="in-txt">No appointments yet.</div>',unsafe_allow_html=True)
                    end_card()
        elif tab=='Requests':
            with st.container(key='tbl'):
                widths=[1,2,1.3,1.3,1.2,.7]
                table_head(widths,['Request','Service Type','Format','Submitted','Status',''])
                for r in reqs:
                    x=st.columns(widths,vertical_alignment='center')
                    cell(x[0],r['label']);cell(x[1],r['service']);cell(x[2],r['format']);cell(x[3],fmt(r['submitted']))
                    x[4].markdown(badge(r['status'],REQUEST_COLORS),unsafe_allow_html=True)
                    if x[5].button('View',key=f"incr{r['key']}"):open_page('Request Details',in_sel_req=r['key'])
                    st.divider()
                if not reqs:st.markdown('<div class="cp-tnote">No requests for this client.</div>',unsafe_allow_html=True)
                S.in_pg_x=1;foot(f'Showing {len(reqs)} requests','x','in_pg_x',1)
        elif tab=='Insurance':
            with st.container(key='tbl'):
                widths=[1.2,1.6,1.3,1.9,1.2,.7]
                table_head(widths,['Insurance ID','Provider / Plan','Coverage','Coverage dates','Eligibility',''])
                for i in il:
                    x=st.columns(widths,vertical_alignment='center')
                    cell(x[0],i['label']);cell(x[1],i['provider'],i['plan']);cell(x[2],money(i['amount']));cell(x[3],cov_long(i['start'],i['end']))
                    x[4].markdown(badge(i['status'],INS_COLORS),unsafe_allow_html=True)
                    if x[5].button('View →',key=f"inci{i['key']}"):open_page('Insurance Detail',in_sel_ins=i['key'])
                    st.divider()
                if not il:st.markdown('<div class="cp-tnote">No insurance records for this client.</div>',unsafe_allow_html=True)
                S.in_pg_x=1;foot(f'Showing {len(il)} insurance records','x','in_pg_x',1)
        else:
            with st.container(key='tbl'):
                widths=[1.3,1.5,1,1.8,1.1]
                table_head(widths,['Date &amp; Time','Therapist','Type','Location','Status'])
                for ap in al:
                    x=st.columns(widths,vertical_alignment='center')
                    cell(x[0],fmt(ap['dt']),tl(ap['dt']),bold=True);cell(x[1],ap['therapist']);cell(x[2],ap['mode']);cell(x[3],ap['location'])
                    x[4].markdown(badge(ap['status'],APPT_COLORS),unsafe_allow_html=True);st.divider()
                if not al:st.markdown('<div class="cp-tnote">No appointments for this client.</div>',unsafe_allow_html=True)
                S.in_pg_x=1;foot(f'Showing {len(al)} appointments','x','in_pg_x',1)

    # ================= ADD CLIENT =================
    elif route=='Add Client':
        page_head('Add Client','Create a client record.')
        with st.container(key='inlk_backcl2'):
            if st.button('← Back to Clients'):go('Clients')
        with st.container(key='incard_addcl'):
            with st.form('in_add_client'):
                st.markdown('<div class="cp-sec">Account Information</div>',unsafe_allow_html=True)
                a,b,c3=st.columns(3)
                first=a.text_input('First Name *');last=b.text_input('Last Name *');email=c3.text_input('Email *')
                st.divider()
                st.markdown('<div class="cp-sec">Personal &amp; Contact Information</div>',unsafe_allow_html=True)
                a,b,c3=st.columns(3)
                dob=a.date_input('Date of Birth *',value=None,min_value=date(1900,1,1),max_value=date.today(),format='MM/DD/YYYY')
                gender=b.selectbox('Gender *',['Female','Male','Non-binary','Prefer not to say'],index=None,placeholder='Select gender')
                contact=c3.selectbox('Preferred Contact',['Email','Phone','Text'])
                a,b,c3=st.columns([1,1,2])
                country=a.selectbox('Country *',COUNTRIES)
                code=b.selectbox('Country Code *',PHONE_CODES)
                ph=c3.text_input('Phone Number *')
                a,b,c3,d3=st.columns([2,1.3,1,1])
                street=a.text_input('Street *');city=b.text_input('City *');state=c3.selectbox('State / Province *',ALL_STATES,index=None,placeholder='Select state');zipc=d3.text_input('ZIP / Postal Code *')
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='inrt_inbw_accancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='inrt_inbt_acsave'):save=st.form_submit_button('Save Client',use_container_width=True)
            if cancel:go('Clients')
            if save:
                n=(first.strip()+' '+last.strip()).strip()
                state=state or ''
                if not all(v.strip() for v in [first,last,email,ph,street,city,state,zipc]) or dob is None or not gender:st.error('Please complete all required fields.')
                elif state_error(country,state):st.error(state_error(country,state))
                elif not postal_ok(country,zipc):st.error('Enter a valid 5-digit ZIP code.' if country=='USA' else 'Enter a valid Canadian postal code, for example K1A 0B1.')
                elif not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email.strip()):st.error('Please enter a valid email address.')
                elif any(x['email'].lower()==email.strip().lower() for x in clients.values()):st.error('A client with this email already exists.')
                elif len(re.sub(r'\D','',ph))<10:st.error('Please enter a valid phone number.')
                else:
                    key=n;label='New';created=datetime.now()
                    if uid:
                        cdata=dict(first=first.strip(),last=last.strip(),email=email.strip().lower(),password='Password123!',dob=dob,gender=gender,street=street.strip(),city=city.strip(),state=state,zip=zipc.strip().upper(),country=country,country_code=code,phone=ph.strip(),contact=contact)
                        try:user,error=register_client(cdata)
                        except Exception as e:user,error=None,str(e)
                        if error:st.error(error);st.stop()
                        key=user['id'];label='#'+str(key)
                    clients[key]=dict(key=key,label=label,first=first.strip(),last=last.strip(),name=n,email=email.strip(),dob=dob,gender=gender,code=code,phone=ph.strip(),contact=contact,
                                      street=street.strip(),city=city.strip(),state=state,zip=zipc.strip().upper(),country=country,status='Active',created=created)
                    S.in_saved=f'Client {n} was added.'+(' Their temporary password is Password123!' if uid else '');go('Clients')

    # ================= INSURANCE VERIFICATION =================
    elif route=='Insurance Verification':
        page_head('Insurance Verification','Confirm coverage details submitted by clients.')
        with st.container(key='pills'):f=filters(INS_STATUSES,'in_iv_f')
        rows=[i for i in D['ins'] if i['status']==f]
        shown,pages=page_rows(rows,'in_pg_v',10)
        with st.container(key='tbl'):
            widths=[1.4,1.4,1.1,1.7,1.1,1.2,1.1]
            table_head(widths,['Client','Provider','Plan','Coverage','Insurance<br>Coverage','Eligibility',''])
            for i in shown:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],i['client']);cell(c[1],i['provider']);cell(c[2],i['plan']);cell(c[3],cov_short(i['start'],i['end']));cell(c[4],money(i['amount']))
                c[5].markdown(badge(i['status'],INS_COLORS),unsafe_allow_html=True)
                with c[6]:
                    if i['status']=='Pending':
                        x,y=st.columns(2)
                        with x:
                            with st.container(key=f"ingl_ver{i['key']}"):
                                if st.button('Verify',key=f"inver{i['key']}") and save_ins_status(i,'Eligible'):set_ins_status(i,'Eligible');S.in_saved=f"{i['client']}'s insurance was marked Eligible.";st.rerun()
                        with y:
                            with st.container(key=f"ingl_inrej{i['key']}"):
                                if st.button('Reject',key=f"inrjb{i['key']}") and save_ins_status(i,'Not Eligible'):set_ins_status(i,'Not Eligible');S.in_saved=f"{i['client']}'s insurance was marked Not Eligible.";st.rerun()
                    elif st.button('View',key=f"inivv{i['key']}"):open_page('Insurance Detail',in_sel_ins=i['key'])
                st.divider()
            if not shown:st.markdown(f'<div class="cp-tnote">No {f.lower()} insurance records.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} insurance records','v','in_pg_v',pages)

    # ================= INSURANCE RECORDS =================
    elif route=='Insurance Records':
        page_head('Insurance Records','Manage client-linked insurance plans, coverage dates, and eligibility.')
        a,_,b=st.columns([2,2.2,1],vertical_alignment='center')
        with a:
            with st.container(key='insearch'):q=st.text_input('Search',placeholder='Search by client, provider, or insurance ID',label_visibility='collapsed',key='in_ir_q').lower().strip()
        with b:
            with st.container(key='inrt_inbt_addins'):
                if st.button('Add Insurance',icon=':material/add:'):S.in_edit_ins=None;go('Edit Insurance')
        counts={s:sum(i['status']==s for i in D['ins']) for s in INS_STATUSES}
        with st.container(key='pills'):
            f=filters([f"All ({len(D['ins'])})"]+[f'{s} ({counts[s]})' for s in INS_STATUSES],'in_ir_f').split(' (')[0]
        rows=[i for i in D['ins'] if (f=='All' or i['status']==f) and (not q or q in (i['client']+' '+i['provider']+' '+i['plan']+' '+i['label']).lower())]
        shown,pages=page_rows(rows,'in_pg_r',10)
        with st.container(key='tbl'):
            widths=[1.6,1.7,1.9,1.1,1.2,.9]
            table_head(widths,['Client / Insurance ID','Provider / Plan','Coverage dates','Insurance<br>Coverage','Eligibility','Action'])
            for i in shown:
                c=st.columns(widths,vertical_alignment='center');cl=clients.get(i['ckey'])
                cell(c[0],i['client'],f"{cl['label'] if cl else '—'} · {i['label']}");cell(c[1],i['provider'],i['plan']);cell(c[2],cov_long(i['start'],i['end']));cell(c[3],money(i['amount']))
                c[4].markdown(badge(i['status'],INS_COLORS),unsafe_allow_html=True)
                if c[5].button('View →',key=f"inirv{i['key']}"):open_page('Insurance Detail',in_sel_ins=i['key'])
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No insurance records found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} insurance records','r','in_pg_r',pages)
        st.write('')
        st.markdown('<div class="cp-note white"><b>Insurance records and eligibility</b>Select an insurance record to view its details and related invoices.</div>',unsafe_allow_html=True)

    # ================= INSURANCE DETAIL =================
    elif route=='Insurance Detail':
        i=insr(S.get('in_sel_ins'))
        if not i:go('Insurance Records')
        cl=clients.get(i['ckey'])
        page_head('Insurance Detail',f"Review insurance {i['label']} for {i['client']}.")
        a,b=st.columns([4,1.2],vertical_alignment='center')
        with a:
            with st.container(key='inlk_backins'):
                if st.button('← Back to Insurance Records'):go('Insurance Records')
        with b:
            with st.container(key='inrt_inbw_editins'):
                if st.button('Edit Insurance'):S.in_edit_ins=i['key'];go('Edit Insurance')
        st.write('')
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='incard_eq_insinfo'):
                st.markdown('<div class="cp-sec">Insurance Information</div>',unsafe_allow_html=True)
                kv_rows([('Insurance ID',i['label']),('Provider Name',i['provider']),('Plan Name',i['plan']),('Insurance Coverage',money(i['amount']))])
                st.divider()
                kv_rows([('Coverage Start Date',fmt(i['start'])),('Coverage End Date',fmt(i['end']))])
                end_card()
        with b:
            with st.container(key='incard_eq_link'):
                st.markdown('<div class="cp-sec">Linked Client</div>',unsafe_allow_html=True)
                kv_rows([('Client ID',cl['label'] if cl else '—'),('Client Name',i['client']),('Email',cl['email'] if cl else '—'),('Phone',phone(cl))])
                st.divider()
                with st.container(key='inlk_viewclient'):
                    if cl and st.button('View Client →'):S.in_ctab='Overview';open_page('Client Detail',in_sel_client=cl['key'])
                st.markdown(f'<div class="in-small">This insurance record is linked to {html.escape(i["client"])}.</div>',unsafe_allow_html=True)
                end_card()
        st.write('')
        covered=[x for x in client_appts(i['ckey']) if i['start']<=x['dt'].date()<=i['end']]
        with st.container(key='incard_elig'):
            st.markdown(f'<div class="in-head"><div class="cp-sec">Eligibility Review</div>{badge(i["status"],INS_COLORS)}</div>',unsafe_allow_html=True)
            ap_txt=f"Coverage dates include appointment {covered[0]['label']}. " if covered else 'No appointments fall within these coverage dates. '
            note={'Pending':'Eligibility is Pending; confirm the provider and plan before marking this record as Eligible.','Eligible':'This record is marked Eligible.','Not Eligible':'This record is marked Not Eligible.'}[i['status']]
            st.markdown(f'<div class="in-txt">{html.escape(ap_txt+note)}</div>',unsafe_allow_html=True)
            x,y,_=st.columns([1,1,4])
            with x:
                with st.container(key='ingl_inbt_verify'):
                    if st.button('Verify Eligibility',disabled=i['status']=='Eligible') and save_ins_status(i,'Eligible'):set_ins_status(i,'Eligible');S.in_saved='Insurance marked Eligible.';st.rerun()
            with y:
                with st.container(key='ingl_inbr_reject'):
                    if st.button('Reject',disabled=i['status']=='Not Eligible') and save_ins_status(i,'Not Eligible'):set_ins_status(i,'Not Eligible');S.in_saved='Insurance marked Not Eligible.';st.rerun()
            end_card()
        st.write('')
        linked=[v for v in D['invs'] if v['ikey']==i['key']] or [v for v in D['invs'] if (appt(v['akey']) or {}).get('ckey')==i['ckey']]
        with st.container(key='tbl'):
            x,y=st.columns([4,1.2],vertical_alignment='center')
            x.markdown('<div class="in-tsec" style="padding-left:0">Appointment-linked Invoice</div>',unsafe_allow_html=True)
            with y:
                with st.container(key='inrt_inlk_viewinv'):
                    if linked and st.button('View Invoice →'):open_page('Invoice Details',in_sel_inv=linked[0]['key'])
            widths=[1.3,2,1,1,1,1]
            table_head(widths,['Invoice / Issued','Client / Appointment','Total Amount','Insurance Coverage','Client Coverage','Status'])
            for v in linked:
                ap=appt(v['akey']);c=st.columns(widths,vertical_alignment='center')
                cell(c[0],v['label'],fmt(v['issued']),bold=True);cell(c[1],f"{ap['client'] if ap else i['client']} · {ap['label'] if ap else '—'}",dtl(ap['dt']) if ap else '',bold=True)
                cell(c[2],money(v['total']));cell(c[3],money(v['insurance']));cell(c[4],money(v['patient']))
                c[5].markdown(badge(v['status'],INV_COLORS),unsafe_allow_html=True);st.divider()
            if not linked:st.markdown('<div class="cp-tnote">No invoices are linked to this insurance record.</div>',unsafe_allow_html=True)
            st.markdown('<div class="cp-tnote" style="padding:16px 32px 0">Insurance coverage is separate from appointment invoice amounts.</div>',unsafe_allow_html=True)

    # ================= EDIT / ADD INSURANCE =================
    elif route=='Edit Insurance':
        i=insr(S.get('in_edit_ins'))
        page_head('Edit Insurance' if i else 'Add Insurance',f"Update the insurance details on file for {i['client']}." if i else 'Add an insurance record for a client.')
        with st.container(key='inlk_backins2'):
            if st.button('← Back to Insurance Records'):go('Insurance Detail' if i else 'Insurance Records')
        names=sorted(clients.values(),key=lambda c:c['name'])
        cur=clients.get(i['ckey']) if i else None
        with st.container(key='incard_editins'):
            st.markdown(f'<div class="in-head"><div class="cp-sec">Client &amp; Insurance</div><div class="in-idr">{"Insurance ID: "+html.escape(i["label"]) if i else "New insurance record"}</div></div>',unsafe_allow_html=True)
            with st.form('in_ins_form'):
                cl=st.selectbox('Client *',names,index=names.index(cur) if cur in names else None,placeholder='Select client',format_func=lambda c:f"{c['name']} · {c['label']}")
                if cur:st.markdown(f'<div class="in-small">{html.escape(cur["email"])} · {html.escape(phone(cur))}</div>',unsafe_allow_html=True)
                a,b=st.columns(2,gap='medium')
                prov=a.text_input('Provider Name *',i['provider'] if i else '')
                plan=b.text_input('Plan Name *',i['plan'] if i else '')
                a,b=st.columns(2,gap='medium')
                amt=a.text_input('Insurance Coverage (USD)',money(i['amount']) if i and i['amount'] is not None else '',placeholder='$0.00 (leave blank until verified)')
                elig=b.selectbox('Eligibility Status *',INS_STATUSES,index=INS_STATUSES.index(i['status']) if i else 0)
                st.divider()
                st.markdown('<div class="cp-sec" style="margin-top:8px">Coverage Dates</div>',unsafe_allow_html=True)
                a,b=st.columns(2,gap='medium')
                sd=a.date_input('Coverage Start Date *',i['start'] if i else None,format='MM/DD/YYYY')
                ed=b.date_input('Coverage End Date *',i['end'] if i else None,format='MM/DD/YYYY')
                cs=i['status'] if i else 'Pending'
                st.markdown(f'<div class="in-box"><div class="t">Current eligibility {badge(cs,INS_COLORS)}</div><div class="d">Confirm the provider, plan, and coverage dates before changing the eligibility status.</div></div>',unsafe_allow_html=True)
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='inrt_inbw_eicancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='inrt_inbt_eisave'):save=st.form_submit_button('Save Changes',use_container_width=True)
            if cancel:go('Insurance Detail' if i else 'Insurance Records')
            if save:
                try:val=float(re.sub(r'[^\d.]','',amt)) if amt.strip() else None
                except ValueError:val=-1
                if not cl or not prov.strip() or not plan.strip() or sd is None or ed is None:st.error('Please complete all required fields.')
                elif val is not None and val<0:st.error('Enter a valid insurance coverage amount.')
                elif ed<sd:st.error('Coverage end date must be on or after the start date.')
                else:
                    vals=dict(ckey=cl['key'],client=cl['name'],provider=prov.strip(),plan=plan.strip(),amount=val,start=sd,end=ed)
                    if uid and not isinstance(cl['key'],int):st.error('This client is not saved in the database yet.');st.stop()
                    if i:
                        if uid and not save_db("UPDATE Insurance SET ClientID=%s,PlanName=%s,ProviderName=%s,Coverage=%s,CoverageStartDate=%s,CoverageEndDate=%s,EligibilityStatus=%s WHERE InsuranceID=%s",(cl['key'],vals['plan'],vals['provider'],val,sd,ed,elig,i['key'])):st.stop()
                        i.update(vals);set_ins_status(i,elig)
                        if i.get('src'):i['src'].update(client=cl['name'],provider=i['provider'],plan=i['plan'],amount=val,start=sd,end=ed)
                        S.in_saved='Insurance changes saved.';S.in_sel_ins=i['key'];go('Insurance Detail')
                    else:
                        if uid:
                            try:nid=execute("INSERT INTO Insurance (ClientID,PlanName,ProviderName,Coverage,CoverageStartDate,CoverageEndDate,EligibilityStatus) VALUES (%s,%s,%s,%s,%s,%s,%s)",(cl['key'],vals['plan'],vals['provider'],val,sd,ed,elig))
                            except Exception as e:st.error('Could not save the insurance: '+str(e));st.stop()
                            key,label=nid,'#INS-'+str(nid)
                        else:key=label='#INS-'+str(2000+len(D['ins'])+1)
                        new=dict(key=key,label=label,status=elig,src=None,**vals);D['ins'].insert(0,new)
                        if not uid:
                            src=dict(id=label,client=cl['name'],provider=new['provider'],plan=new['plan'],start=sd,end=ed,amount=val,status=elig);S.ii.insert(0,src);new['src']=src
                        S.in_saved='Insurance record added.';S.in_sel_ins=key;go('Insurance Detail')

    # ================= INVOICES =================
    elif route=='Invoices':
        page_head('Invoices','Review appointment-linked invoices and their payment status.')
        a,b=st.columns([3.2,1.3],vertical_alignment='center')
        with a:
            with st.container(key='pills'):f=filters(['All']+INV_STATUSES,'in_inv_f')
        with b:
            with st.container(key='insearch'):q=st.text_input('Search',placeholder='Search by invoice or client',label_visibility='collapsed',key='in_inv_q').lower().strip()
        sort_opts=['Invoice / Issued · Newest','Invoice / Issued · Oldest'];order=S.get('in_inv_sort',sort_opts[0])
        def inv_client(v):
            ap=appt(v['akey']);return ap['client'] if ap else '—'
        rows=sorted([v for v in D['invs'] if (f=='All' or v['status']==f) and (not q or q in (v['label']+' '+inv_client(v)).lower())],key=lambda v:v['issued'],reverse=order.endswith('Newest'))
        shown,pages=page_rows(rows,'in_pg_i',5)
        with st.container(key='tbl'):
            widths=[1.3,2.1,1,1,1,1.2,.7]
            c=st.columns(widths,vertical_alignment='center')
            for j,h in enumerate(['','Client / Appointment','Total Amount','Insurance Coverage','Client Coverage','Status','']):c[j].markdown(f'<div class="cp-h">{h}</div>',unsafe_allow_html=True)
            with c[0]:
                with st.container(key='insel_sort'):st.selectbox('Sort',sort_opts,key='in_inv_sort',label_visibility='collapsed')
            st.divider()
            for v in shown:
                ap=appt(v['akey']);c=st.columns(widths,vertical_alignment='center')
                cell(c[0],v['label'],fmt(v['issued']),bold=True);cell(c[1],f"{inv_client(v)} · {ap['label'] if ap else '—'}",dtl(ap['dt']) if ap else '',bold=True)
                cell(c[2],money(v['total']));cell(c[3],money(v['insurance']));cell(c[4],money(v['patient']))
                c[5].markdown(badge(v['status'],INV_COLORS),unsafe_allow_html=True)
                if c[6].button('View →',key=f"ininv{v['key']}"):open_page('Invoice Details',in_sel_inv=v['key'])
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No invoices found.</div>',unsafe_allow_html=True)
            foot(f'Showing {len(shown)} of {len(rows)} invoices','i','in_pg_i',pages)

    # ================= INVOICE DETAILS =================
    elif route=='Invoice Details':
        v=next((x for x in D['invs'] if x['key']==S.get('in_sel_inv')),None)
        if not v:go('Invoices')
        ap=appt(v['akey']);cl=clients.get(ap['ckey']) if ap else None
        i=insr(v['ikey']) if v['ikey'] is not None else None
        page_head('Invoice '+v['label'],f"Issued {fmt(v['issued'])} at {tl(v['issued'])} · All amounts in USD")
        a,b=st.columns([4,1.2],vertical_alignment='center')
        a.markdown(badge(v['status'],INV_COLORS),unsafe_allow_html=True)
        with b:
            with st.container(key='inrt_inbw_backinv'):
                if st.button('Back to Invoices',icon=':material/arrow_back:'):go('Invoices')
        st.write('')
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='incard_eq_vappt'):
                st.markdown('<div class="cp-sec">Appointment &amp; Client</div>',unsafe_allow_html=True)
                if ap:
                    fields_grid([('Appointment ID',ap['label']),('Client',f"{ap['client']} · {cl['label'] if cl else '—'}"),('Date & Time',dtl(ap['dt'])),('Therapist',ap['therapist']),
                                 ('Type',ap['mode']),('Meeting Location',ap['location']),('Appointment Status',ap['status']),('Created By',ap['by'])])
                    st.divider()
                    fields_grid([('Client Email',cl['email'] if cl else '—'),('Client Phone',phone(cl))],cols=1)
                else:st.markdown('<div class="in-txt">Appointment details are not available.</div>',unsafe_allow_html=True)
                end_card()
        with b:
            with st.container(key='incard_eq_vsum'):
                st.markdown('<div class="cp-sec">Invoice Summary</div>',unsafe_allow_html=True)
                fields_grid([('Invoice ID',v['label']),('Issue Date & Time',dtl(v['issued']))])
                st.divider()
                st.markdown(f'<div class="in-total"><span>Total Amount</span><b>{money(v["total"])}</b></div>',unsafe_allow_html=True)
                st.divider()
                kv_rows([('Insurance Portion',money(v['insurance'])),('Patient Portion',money(v['patient']))])
                st.divider()
                st.markdown(f'<div class="cp-row"><span>Payment Status</span>{badge(v["status"],INV_COLORS)}</div>',unsafe_allow_html=True)
                paid_txt='no payment has been recorded in this view.' if v['status'] in ('Unpaid','Overdue') else 'payments are tracked by the billing team.'
                st.markdown(f'<div class="cp-sec" style="font-size:17px;margin-top:16px">Billing record</div><div class="in-txt" style="margin-top:0">This invoice records the appointment charge and its allocation. Payment status is {html.escape(v["status"])}; {paid_txt}</div>',unsafe_allow_html=True)
                end_card()
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='incard_vins'):
                st.markdown('<div class="cp-sec">Insurance on Invoice</div>',unsafe_allow_html=True)
                if i:
                    x,y=st.columns(2)
                    x.markdown(f'<div class="cp-l">Insurance ID</div><div class="cp-v">{html.escape(i["label"])}</div>',unsafe_allow_html=True)
                    y.markdown(f'<div class="cp-l">Eligibility</div><div style="margin-top:4px">{badge(i["status"],INS_COLORS)}</div>',unsafe_allow_html=True)
                    fields_grid([('Provider',i['provider']),('Plan',i['plan'])])
                    fields_grid([('Coverage Period',cov_short(i['start'],i['end']))],cols=1)
                else:st.markdown('<div class="in-txt">No insurance was applied to this invoice.</div>',unsafe_allow_html=True)
                end_card()

    # ================= MY PROFILE =================
    elif route=='My Profile':
        page_head('My Profile','Manage your account and contact details.')
        codes=PHONE_CODES
        with st.container(key='pf_card'):
            with st.form('in_profile_form'):
                st.markdown('<div class="cp-sec">Account Information</div>',unsafe_allow_html=True)
                a,b,c3=st.columns(3)
                first=a.text_input('First Name *',P['first'])
                last=b.text_input('Last Name *',P['last'])
                c3.text_input('Email *',P['email'],disabled=True)
                st.divider()
                st.markdown('<div class="cp-sec">Work Contact</div>',unsafe_allow_html=True)
                a,b=st.columns(2)
                code=a.selectbox('Country Code *',codes,index=codes.index(P['code']) if P.get('code') in codes else 0)
                ph=b.text_input('Work Phone *',P.get('phone',''))
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='pf_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='pf_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
            if cancel:go('Request Queue')
            if save:
                if not first.strip() or not last.strip() or len(re.sub(r'\D','',ph))<10:st.error('Please complete all required fields.')
                else:
                    if uid:
                        try:
                            with transaction() as cur:
                                cur.execute("UPDATE User SET FirstName=%s,LastName=%s WHERE UserID=%s",(first.strip(),last.strip(),uid))
                                cur.execute("UPDATE IntakeStaff SET CountryCode=%s,WorkPhone=%s WHERE IntakeStaffID=%s",(code,ph.strip(),uid))
                            S.db_user['name']=first.strip()+' '+last.strip()
                        except Exception as e:st.error('Could not save your profile: '+str(e));st.stop()
                    P.update(first=first.strip(),last=last.strip(),code=code,phone=ph.strip())
                    if not uid:S.ip.update(P)
                    S.in_saved='Changes saved successfully.';st.rerun()
    else:
        go('Request Queue')
    st.stop()