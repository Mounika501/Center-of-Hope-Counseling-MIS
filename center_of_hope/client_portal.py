# Client pages: My Requests, Request Counseling (4 steps), My Appointments, My Insurances, My Referrals, My Profile
# Layout and styling follow "Group 5 UI - Full Set" (client screens).
from common import *
from datetime import datetime,timedelta
from referral_portal import init_referrals

STATES={'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY','Outside the United States':'OT'}
STATES.update({'Alberta':'AB','British Columbia':'BC','Manitoba':'MB','New Brunswick':'NB','Newfoundland and Labrador':'NL','Nova Scotia':'NS','Northwest Territories':'NT','Nunavut':'NU','Ontario':'ON','Prince Edward Island':'PE','Quebec':'QC','Saskatchewan':'SK','Yukon':'YT'})
STATE_NAMES={v:k for k,v in STATES.items()}

# ---------- Status badge colors (from the design) ----------
GREY=('#eef2f7','#334155');BLUE=('#e0f2fe','#075985');GREEN=('#dcfce7','#166534');RED=('#fee2e2','#991b1b');YELLOW=('#fef3c7','#92400e')
REQUEST_COLORS={'Submitted':GREY,'In Review':BLUE,'Scheduled':GREEN,'Closed':GREY,'Cancelled':RED}
APPT_COLORS={'Scheduled':BLUE,'Completed':GREEN,'Cancelled':RED,'No-Show':YELLOW,'Rescheduled':GREY}
INS_COLORS={'Eligible':GREEN,'Not Eligible':RED,'Pending':YELLOW}
REF_COLORS={'Pending':YELLOW,'Sent':GREY,'Accepted':BLUE,'Completed':GREEN,'Declined':RED}
def badge(v,colors):
    bg,fg=colors.get(v,GREY);return f'<span class="cp-badge" style="background:{bg};color:{fg}">{html.escape(v)}</span>'

CLIENT_CSS='''<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
.stApp{background:#f8fafc}
.stApp :is(p,label,input,textarea,button,.cp-lbl,.cp-hint,.cp-title,.cp-sub,.cp-brand,.cp-user,.cp-h,.cp-c,.cp-sec,.cp-req,.cp-step,.cp-note,.cp-l,.cp-v,.cp-foot,.cp-rt,.cp-badge){font-family:'Inter',sans-serif!important}
.block-container{max-width:1600px!important;padding:2.6rem 3rem 3rem!important}
/* ---------- Sidebar ---------- */
section[data-testid=stSidebar]{background:#fff;border-right:1px solid #e2e8f0;min-width:300px!important;max-width:300px!important}
section[data-testid=stSidebar] [data-testid=stVerticalBlock]:has(.st-key-sb_bottom){min-height:calc(100vh - 90px)}
section[data-testid=stSidebar] [data-testid=stVerticalBlock] > div:has(.st-key-sb_bottom){margin-top:auto}
.cp-brand{display:flex;align-items:center;gap:14px;color:#0f766e;font-size:18px;font-weight:600;line-height:1.3;margin-bottom:26px}
.cp-logo{background:#0f766e;color:#fff;min-width:50px;height:50px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:26px}
.cp-user{background:#f0faf7;border-radius:10px;padding:16px 16px;margin-bottom:26px;color:#134e4a;font-weight:600;font-size:16px}
.cp-user span{display:block;color:#134e4a;font-weight:500;font-size:14px;margin-top:8px}
section[data-testid=stSidebar] .stButton button{justify-content:flex-start!important;background:transparent!important;border:none!important;box-shadow:none!important;padding:10px 14px!important;border-radius:10px!important;min-height:48px}
section[data-testid=stSidebar] .stButton button > div{justify-content:flex-start!important}
section[data-testid=stSidebar] .stButton button :is(p,span){color:#475569!important;font-size:16px!important}
section[data-testid=stSidebar] .stButton button:hover{background:#f0fdfa!important}
section[data-testid=stSidebar] .stButton :is(button[kind=primary],button[data-testid=stBaseButton-primary]){background:#e6f9f5!important}
section[data-testid=stSidebar] .stButton :is(button[kind=primary],button[data-testid=stBaseButton-primary]) :is(p,span){color:#0f766e!important;font-weight:600}
.st-key-sb_bottom hr{margin:0 0 10px!important;border-color:#e2e8f0}
section[data-testid=stSidebar] .st-key-sb_bottom .stButton button :is(p,span){color:#dc2626!important}
/* ---------- Page header ---------- */
.cp-title{color:#0f766e;font-size:38px;font-weight:700;line-height:1.15}
.cp-sub{color:#64748b;font-size:18px;margin:8px 0 22px}
/* ---------- Filter pills ---------- */
.st-key-pills [role=radiogroup]{gap:10px;flex-wrap:wrap}
.st-key-pills [role=radiogroup] label{border:1px solid #e2e8f0;border-radius:10px;padding:9px 20px;background:#fff;margin:0!important}
.st-key-pills [role=radiogroup] label > div:first-child,.st-key-pills [role=radiogroup] label > div:not(:has(p)){display:none!important}
.st-key-pills [role=radiogroup] label p{font-size:16px!important;color:#475569}
.st-key-pills [role=radiogroup] label:has(input:checked){background:#e6f9f5;border-color:#e6f9f5}
.st-key-pills [role=radiogroup] label:has(input:checked) p{color:#0f766e;font-weight:600}
/* ---------- Teal action buttons (New Request, Add Insurance, Next, Save) ---------- */
:is(.st-key-btn_new,.st-key-btn_next,.st-key-pf_save,.st-key-ins_save){align-items:flex-end}
:is(.st-key-btn_new,.st-key-btn_next,.st-key-pf_save,.st-key-ins_save) button{background:#0f766e!important;border:none!important;border-radius:10px!important;min-height:48px;padding:0 22px!important}
:is(.st-key-btn_new,.st-key-btn_next,.st-key-pf_save,.st-key-ins_save) button :is(p,span){color:#fff!important;font-size:16px!important;font-weight:600}
/* ---------- White outlined buttons (Back, Cancel, Edit, Add Another) ---------- */
:is(.st-key-btn_back,.st-key-pf_cancel,.st-key-ins_cancel){align-items:flex-end}
:is(.st-key-btn_back,.st-key-pf_cancel,.st-key-ins_cancel,.st-key-add_slot,[class*="st-key-ins_edit"]) button{background:#fff!important;border:1px solid #cbd5e1!important;border-radius:10px!important;min-height:48px;padding:0 22px!important}
:is(.st-key-btn_back,.st-key-pf_cancel,.st-key-ins_cancel,.st-key-add_slot,[class*="st-key-ins_edit"]) button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
[class*="st-key-ins_edit"] button,.st-key-add_slot button{min-height:42px;padding:0 18px!important}
/* ---------- Cards ---------- */
:is(.st-key-tbl,.st-key-form_card,.st-key-pf_card,.st-key-detail,.st-key-ins_form,[class*="st-key-ins_card"]){background:#fff;border-radius:16px;box-shadow:0 8px 28px rgba(15,23,42,0.06)}
.st-key-tbl{padding:4px 0 22px}
:is(.st-key-form_card,.st-key-pf_card,.st-key-detail,.st-key-ins_form){padding:26px 34px 22px}
[class*="st-key-ins_card"]{padding:26px 26px 22px}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) [data-testid=stForm]{border:none;padding:0;background:transparent}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form,.st-key-detail,[class*="st-key-ins_card"]) hr{margin:12px 0!important;border-color:#e2e8f0}
/* ---------- Tables ---------- */
.st-key-tbl [data-testid=stHorizontalBlock]{padding:0 32px}
.st-key-tbl hr{margin:0!important;border-color:#eef2f6}
.cp-h{color:#64748b;font-size:15px;font-weight:500;padding:16px 0 10px}
.cp-c{color:#334155;font-size:16px;padding:14px 0}
.cp-c b{font-weight:600;color:#1e293b}
.cp-c small{display:block;color:#64748b;font-size:14px;margin-top:2px}
.cp-badge{display:inline-block;border-radius:999px;padding:6px 16px;font-size:15px;font-weight:600;white-space:nowrap}
.st-key-tbl .stButton button{background:transparent!important;border:none!important;box-shadow:none!important;padding:0!important;min-height:0}
.st-key-tbl .stButton button p{color:#0f766e!important;font-weight:600;font-size:16px!important}
.cp-foot{display:flex;justify-content:space-between;align-items:center;color:#64748b;font-size:15px;padding:18px 32px 6px}
.cp-pg span{display:inline-block;border:1px solid #e2e8f0;border-radius:8px;width:36px;height:36px;line-height:34px;text-align:center;color:#cbd5e1;margin:0 10px}
.cp-tnote{color:#64748b;font-size:15px;padding:14px 26px 0}
/* ---------- Form fields ---------- */
.cp-sec{color:#0f766e;font-size:21px;font-weight:600;margin:0 0 8px}
.cp-lbl{font-size:15px;font-weight:500;color:#334155;margin:0 0 6px;font-family:'Inter',sans-serif;line-height:1.6}
.cp-hint{font-size:14px;color:#64748b;margin:-2px 0 10px}
.cp-req{color:#64748b;font-size:15px}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) [data-testid=stWidgetLabel] p{font-size:15px!important;color:#334155;font-weight:500}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) :is([data-baseweb=input],[data-baseweb=select] > div,[data-baseweb=textarea]){border:1px solid #cbd5e1!important;border-radius:8px!important;background:#fff!important}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) :is([data-baseweb=input],[data-baseweb=select] > div){min-height:48px}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) :is([data-baseweb=input] > div,textarea,input){background:#fff!important;font-size:15px!important}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) :is([data-baseweb=select] div,[data-baseweb=select] input,[data-baseweb=select] span){font-size:15px!important}
:is(.st-key-form_card,.st-key-pf_card,.st-key-ins_form) [data-testid=stDateInput] :not([data-testid=stWidgetLabel],[data-testid=stWidgetLabel] *){font-size:15px!important}
.cp-ferr{color:#dc2626;font-size:14px;font-weight:500;margin:-10px 0 4px;font-family:'Inter',sans-serif}
/* ---------- Step tracker ---------- */
.cp-steps{display:flex;gap:16px;margin:0 0 24px}
.cp-step{flex:1;border:1px solid #e2e8f0;border-radius:12px;padding:14px 18px;display:flex;align-items:center;gap:12px;background:#fff;color:#475569;font-size:16px}
.cp-step b{min-width:28px;height:28px;border-radius:50%;border:1px solid #cbd5e1;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;color:#475569}
.cp-step.on{background:#e6f9f5;border-color:#e6f9f5;color:#0f766e;font-weight:600}
.cp-step.on b{background:#0f766e;border-color:#0f766e;color:#fff}
/* ---------- Step 1: bordered checkboxes and radio options ---------- */
.st-key-reasons{gap:10px}
.st-key-reasons [data-testid=stCheckbox]{width:100%;border:1px solid #cbd5e1;border-radius:8px;padding:11px 16px;background:#fff}
.st-key-reasons [data-testid=stCheckbox] label{width:100%}
.st-key-reasons [data-testid=stCheckbox] p{font-size:16px!important;color:#334155}
.st-key-reasons [data-testid=stCheckbox]:has(input:checked){background:#ecfdf8;border-color:#0f766e}
.st-key-reasons [data-testid=stCheckbox]:has(input:checked) p{color:#0f766e;font-weight:600}
.st-key-service [data-testid=stWidgetLabel] p{font-size:15px!important;color:#334155;font-weight:500}
.st-key-service [role=radiogroup]{gap:10px;width:100%}
.st-key-service [role=radiogroup] label{width:100%;border:1px solid #cbd5e1;border-radius:8px;padding:11px 16px;margin:0!important;background:#fff}
.st-key-service [role=radiogroup] label p{font-size:16px!important;color:#334155}
.st-key-service [role=radiogroup] label:has(input:checked){background:#ecfdf8;border-color:#0f766e}
.st-key-service [role=radiogroup] label:has(input:checked) p{color:#0f766e;font-weight:600}
/* ---------- Step 2: slot trash buttons ---------- */
.st-key-slots .stButton button{background:transparent!important;border:none!important;box-shadow:none!important;padding:0!important}
.st-key-slots .stButton button :is(p,span){color:#475569!important;font-size:22px!important}
/* ---------- Notes ---------- */
.cp-note{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:16px 20px;color:#475569;font-size:15px;margin:6px 0 2px}
.cp-note.white{background:#fff}
.cp-note b{display:block;color:#0f766e;font-weight:600;margin-bottom:6px}
/* ---------- Step 4: review cards ---------- */
[class*="st-key-rcard"]{background:#fbfcfd;border:1px solid #e2e8f0;border-radius:12px;padding:18px 22px 30px}[class*="st-key-rcard"] .cp-v:last-child{margin-bottom:8px}
[class*="st-key-redit"]{align-items:flex-end}
[class*="st-key-redit"] button{background:transparent!important;border:none!important;box-shadow:none!important;padding:0!important;min-height:0}
[class*="st-key-redit"] button p{color:#0f766e!important;font-weight:600;font-size:15px!important}
[class*="st-key-redit_back"]{align-items:flex-start!important;margin-bottom:4px}
[class*="st-key-redit_back"] button p{font-size:16px!important}
.cp-head2{display:flex;justify-content:space-between;align-items:center;gap:16px}
.cp-head2 .cp-sec{margin:0}
.cp-rt{color:#0f766e;font-size:18px;font-weight:600;margin-top:-8px;line-height:1.2}
.cp-l{color:#64748b;font-size:14px;margin-top:12px}
.cp-v{color:#1e293b;font-size:16px;margin-top:2px}
.cp-disc{color:#64748b;font-size:15px;margin:14px 0 0;font-family:'Inter',sans-serif}
/* ---------- Insurance cards ---------- */
.cp-ins-head{display:flex;justify-content:space-between;align-items:flex-start}
.cp-ins-name{color:#0f766e;font-size:20px;font-weight:600;font-family:'Inter',sans-serif}
.cp-ins-plan{color:#64748b;font-size:16px;margin-top:4px;font-family:'Inter',sans-serif}
.cp-row{display:flex;justify-content:space-between;font-size:16px;padding:7px 0;font-family:'Inter',sans-serif}
.cp-row span{color:#64748b}
.cp-row b{color:#1e293b;font-weight:500}
</style>'''

def page_head(title,sub):
    st.markdown(f'<div class="cp-title">{html.escape(title)}</div><div class="cp-sub">{html.escape(sub)}</div>',unsafe_allow_html=True)

def table_head(widths,headers):
    for c,h in zip(st.columns(widths),headers):c.markdown(f'<div class="cp-h">{h}</div>',unsafe_allow_html=True)
    st.divider()

def cell(col,main,sub=None,bold=False):
    m=f'<b>{html.escape(main)}</b>' if bold else html.escape(main)
    s=f'<small>{html.escape(sub)}</small>' if sub else ''
    col.markdown(f'<div class="cp-c">{m}{s}</div>',unsafe_allow_html=True)

def table_foot(shown,total,noun):
    st.markdown(f'<div class="cp-foot"><div>Showing {shown} of {total} {noun}</div><div class="cp-pg"><span>‹</span>Page 1 of 1<span>›</span></div></div>',unsafe_allow_html=True)

def time_options():
    return [time(h,m) for h in range(7,21) for m in (0,15,30,45)]+[time(21,0)]
def time_label(t):return t.strftime('%I:%M %p').lstrip('0')

def load_appointments(U,P):
    # Real appointments from MySQL for database users; sample rows for the demo account
    rows=[]
    if U.get('db_id'):
        try:
            for a in query("SELECT a.AppointmentDateTime,a.AppointmentType,a.MeetingLocation,a.AppointmentStatus,u.FirstName,u.LastName,i.TotalAmount,i.PaymentStatus FROM Appointment a JOIN User u ON u.UserID=a.TherapistID LEFT JOIN Invoice i ON i.AppointmentID=a.AppointmentID WHERE a.ClientID=%s ORDER BY a.AppointmentDateTime DESC",(U['db_id'],)):
                loc=a['MeetingLocation'] or '—'
                if loc.startswith('http'):loc='Online — link sent by email'
                if a['TotalAmount'] is not None:
                    amount=f"${a['TotalAmount']:.2f}";sub={'Unpaid':'Payment pending','Paid':'Paid','Partially Paid':'Partially paid','Overdue':'Overdue','Waived':'Waived'}.get(a['PaymentStatus'],a['PaymentStatus'])
                else:
                    amount='—';sub='No charge' if a['AppointmentStatus'] in ('Cancelled','No-Show') else 'Not yet issued'
                rows.append([fmt(a['AppointmentDateTime']),time_label(a['AppointmentDateTime']),'Dr. '+a['FirstName']+' '+a['LastName'],a['AppointmentType'],loc,a['AppointmentStatus'],amount,sub])
        except Exception as e:
            st.error('Could not load appointments from the database: '+str(e))
    elif U.get('demo'):
        rows=[['Nov 5, 2026','10:00 AM','Dr. Emily Carter','Online','Online — link sent by email','Scheduled','$120.00','Payment pending'],
              ['Nov 12, 2026','2:30 PM','Dr. Emily Carter','Online','Online — link sent by email','Scheduled','—','Not yet issued'],
              ['Oct 22, 2026','11:00 AM','Dr. Marcus Reed','In-Person','Center of Hope, Room 2','Completed','$90.00','Paid'],
              ['Oct 8, 2026','4:00 PM','Dr. Marcus Reed','In-Person','Center of Hope, Room 2','Completed','$90.00','Paid'],
              ['Sep 24, 2026','9:30 AM','Dr. Marcus Reed','In-Person','Center of Hope, Room 2','Cancelled','—','No charge']]
    rows+=[[x['day'],x['clock'],x['therapist'],x['mode'],x['location'],x['status'],'—','Not yet issued'] for x in S.get('ia',[]) if x.get('new') and x['client']==P['first']+' '+P['last']]
    return rows

def load_referrals(U):
    # Real referrals from MySQL for database users; sample rows for the demo account
    rows=[]
    if U.get('db_id'):
        try:
            for r in query("SELECT r.ReferralType,r.ReferralStatus,r.ReferralDate,r.FollowUpDate,p.ReferralProviderName,p.Email,p.PhoneNumber,p.City,p.State FROM Referral r JOIN ReferralProvider p ON p.ProviderID=r.ProviderID WHERE r.ClientID=%s ORDER BY r.ReferralDate DESC",(U['db_id'],)):
                rows.append([r['ReferralProviderName'],r['City']+', '+r['State'],r['ReferralType'],r['PhoneNumber'],r['Email'],fmt(r['ReferralDate']),fmt(r['FollowUpDate']) if r['FollowUpDate'] else '—',r['ReferralStatus']])
        except Exception as e:
            st.error('Could not load referrals from the database: '+str(e))
    elif U.get('demo'):
        init_referrals()
        for r in S.rc_records:
            if r['cid']==1012:
                p=S.rc_providers[r['provider']]
                rows.append([p['name'],p['city']+', '+('MI' if p['state']=='Michigan' else p['state']),r['type'],p['phone'],p['email'],fmt(r['created']),fmt(r['follow']) if r['follow'] else '—',r['status']])
    return rows


def save_request_db(client_id,D):
    # One transaction: Request + RequestReason + RequestPreferredSlot + Insurance
    none=lambda v:None if v in (None,'','No Preference') else v
    with transaction() as cur:
        cur.execute("INSERT INTO Request (ClientID,ServiceType,AdditionalInformation,PreferredTherapistGender,PreferredTherapistAgeGroup,PreferredSessionFormat,AdditionalTherapistPreferences,RequestStatus) VALUES (%s,%s,%s,%s,%s,%s,%s,'Submitted')",
                    (client_id,D['service'],D.get('additional') or None,none(D.get('gender')),none(D.get('age')),D['mode'],D.get('pref') or None))
        rid=cur.lastrowid
        for name in D.get('reasons',[]):
            cur.execute("SELECT ReasonID FROM Reason WHERE ReasonName=%s",(name,));row=cur.fetchone()
            if row:cur.execute("INSERT INTO RequestReason (RequestID,ReasonID,OtherDescription) VALUES (%s,%s,%s)",(rid,row['ReasonID'],D.get('other') if name=='Other' else None))
        for d,t in D.get('slots',[]):
            if d:cur.execute("INSERT INTO RequestPreferredSlot (RequestID,PreferredDate,PreferredTime) VALUES (%s,%s,%s)",(rid,d,t))
        # Insurance is optional: only save it when the client filled it in
        if not (D.get('provider') or '').strip():return rid
        cur.execute("SELECT InsuranceID FROM Insurance WHERE ClientID=%s AND ProviderName=%s AND PlanName=%s AND CoverageStartDate=%s",(client_id,D['provider'].strip(),D['plan'].strip(),D['start']))
        if not cur.fetchall():
            cur.execute("INSERT INTO Insurance (ClientID,PlanName,ProviderName,Coverage,CoverageStartDate,CoverageEndDate,EligibilityStatus) VALUES (%s,%s,%s,NULL,%s,%s,'Pending')",(client_id,D['plan'].strip(),D['provider'].strip(),D['start'],D['end']))
    return rid

def load_request_detail(client_id,request_id):
    # Extra details for the Request Details page: reasons, notes and preferred slots
    q=query("SELECT * FROM Request WHERE RequestID=%s AND ClientID=%s",(request_id,client_id))
    if not q:return {}
    q=q[0]
    reasons=[r['ReasonName']+(f" ({r['OtherDescription']})" if r['OtherDescription'] else '') for r in query("SELECT rs.ReasonName,rr.OtherDescription FROM RequestReason rr JOIN Reason rs ON rs.ReasonID=rr.ReasonID WHERE rr.RequestID=%s",(request_id,))]
    slots=[]
    for s in query("SELECT PreferredDate,PreferredTime FROM RequestPreferredSlot WHERE RequestID=%s ORDER BY SlotID",(request_id,)):
        t=s['PreferredTime']
        if isinstance(t,timedelta):t=(datetime.min+t).time()
        if s['PreferredDate']:slots.append(fmt(s['PreferredDate'])+(' · '+time_label(t) if t else ''))
    return dict(reasons=', '.join(reasons),info=q['AdditionalInformation'] or '',tpref=q['AdditionalTherapistPreferences'] or '',slots='; '.join(slots))

def client_portal():
    U=S.accounts[S.user];P=U['profile']
    st.markdown(CLIENT_CSS,unsafe_allow_html=True)

    # ================= SIDEBAR =================
    with st.sidebar:
        st.markdown(f'<div class="cp-brand"><div class="cp-logo">♡</div><div>Center of Hope<br>Counseling</div></div>'
                    f'<div class="cp-user">{html.escape(P["first"]+" "+P["last"])}<span>Client</span></div>',unsafe_allow_html=True)
        icons=[':material/description:',':material/description:',':material/calendar_today:',':material/shield:',':material/folder:',':material/person:']
        parent={'Request Details':'My Requests','Edit Insurance':'My Insurances'}
        for name,ic in zip(PAGES,icons):
            active=S.route==name or parent.get(S.route)==name
            if st.button(name,icon=ic,key='nav'+name,use_container_width=True,type='primary' if active else 'secondary'):go(name)
        with st.container(key='sb_bottom'):
            st.divider()
            if st.button('Log Out',icon=':material/logout:',key='client_logout'):S.user=None;S.draft={};S.step=0;go('Login')

    # ================= MY REQUESTS =================
    if S.route in ('My Requests','My Insurances') and U.get('db_id'):
        # Refresh from MySQL so status changes made by intake staff show up
        try:U.update(load_client_account(U['db_id']))
        except Exception:pass
    if S.route=='My Requests':
        page_head('My Requests','Track the status of your counseling requests.')
        a,b=st.columns([5,1.2],vertical_alignment='center')
        with a:
            with st.container(key='pills'):f=filters(['All','Submitted','In Review','Scheduled','Closed','Cancelled'],'rf')
        with b:
            with st.container(key='btn_new'):
                if st.button('New Request',icon=':material/add:'):S.draft={};S.step=0;go('Request Counseling')
        rr=[r for r in U['requests'] if f=='All' or r[6]==f]
        with st.container(key='tbl'):
            widths=[1,1.9,1.4,1.9,1.4,1.4,.8]
            table_head(widths,['Request','Service Type','Session Format','Preferred Therapist','Submitted','Status',''])
            for r in rr:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],r[0]);cell(c[1],r[1]);cell(c[2],r[2]);cell(c[3],r[3],r[4],bold=True);cell(c[4],r[5])
                c[5].markdown(badge(r[6],REQUEST_COLORS),unsafe_allow_html=True)
                if c[6].button('View',key='rview'+r[0]):S.view_req=r[0];go('Request Details')
                st.divider()
            if not rr:st.markdown('<div class="cp-tnote">No requests found.</div>',unsafe_allow_html=True)
            table_foot(len(rr),len(U['requests']),'requests')

    # ================= REQUEST DETAILS (separate page) =================
    elif S.route=='Request Details':
        sel=next((r for r in U['requests'] if r[0]==S.get('view_req')),None)
        if not sel:go('My Requests')
        X={}
        if U.get('db_id'):
            try:X=load_request_detail(U['db_id'],int(sel[0].lstrip('#')))
            except Exception as e:st.error('Could not load request details: '+str(e))
        page_head('Request '+sel[0],f'Submitted {sel[5]}')
        with st.container(key='redit_back_req'):
            if st.button('← Back to My Requests'):go('My Requests')
        with st.container(key='detail'):
            st.markdown(f'<div class="cp-head2"><div class="cp-sec">Request Details</div>{badge(sel[6],REQUEST_COLORS)}</div>',unsafe_allow_html=True)
            items=[('Request ID',sel[0]),('Service Type',sel[1]),('Session Format',sel[2]),('Preferred Therapist Gender',sel[3]),('Preferred Therapist Age Group',sel[4]),('Submitted',sel[5])]
            cols=st.columns(3)
            for k,(label,value) in enumerate(items):
                cols[k%3].markdown(f'<div class="cp-l">{label}</div><div class="cp-v">{html.escape(str(value or "—"))}</div>',unsafe_allow_html=True)
            st.divider()
            st.markdown('<div class="cp-sec">Counseling Needs</div>',unsafe_allow_html=True)
            items=[('Reasons',X.get('reasons') or '—'),('Additional Information',X.get('info') or 'None provided'),('Additional Therapist Preferences',X.get('tpref') or 'None provided'),('Preferred Appointment Dates & Times',X.get('slots') or 'None provided')]
            cols=st.columns(2)
            for k,(label,value) in enumerate(items):
                cols[k%2].markdown(f'<div class="cp-l">{html.escape(label)}</div><div class="cp-v">{html.escape(str(value))}</div>',unsafe_allow_html=True)
            st.markdown('<div style="height:14px"></div>',unsafe_allow_html=True)

    # ================= REQUEST COUNSELING (4 steps) =================
    elif S.route=='Request Counseling':
        D=S.draft;steps=['Counseling Needs','Therapist Preferences','Insurance Information','Review & Submit'];i=S.step;err='Please complete all required fields correctly.'
        page_head('Request Counseling',['Tell us about the support you’re looking for so our team can help match you with an appropriate therapist.','Tell us your therapist preferences so we can find the best possible match for you.','Share your insurance details so our team can verify your coverage.','Please review your information before submitting your counseling request.'][i])
        st.markdown('<div class="cp-steps">'+''.join(f'<div class="cp-step{" on" if j==i else ""}"><b>{j+1}</b>{s}</div>' for j,s in enumerate(steps))+'</div>',unsafe_allow_html=True)
        with st.container(key='form_card'):
            st.markdown(f'<div class="cp-sec">{steps[i]}</div>',unsafe_allow_html=True)
            a,b=st.columns(2,gap='large')
            if i==0:
                with a:
                    st.markdown('<div class="cp-lbl">Reason for Seeking Counseling *</div>',unsafe_allow_html=True)
                    with st.container(key='reasons'):
                        names=S.reason_names
                        if U.get('db_id'):
                            try:
                                names=[r['ReasonName'] for r in query("SELECT ReasonName FROM Reason ORDER BY ReasonID",())]
                                names=[n for n in names if n!='Other']+(['Other'] if 'Other' in names else [])
                            except Exception:pass
                        reasons=[r for r in names if st.checkbox(r,value=r in D.get('reasons',[]),key='reason_'+r)]
                    other=st.text_area('Other Description *',D.get('other',''),placeholder='Please describe your reason for seeking counseling',height=110) if 'Other' in reasons else ''
                with b:
                    services=['Individual Counseling','Couples Counseling','Family Counseling','Group Counseling']
                    with st.container(key='service'):
                        service=st.radio('Counseling Service Type *',services,index=services.index(D.get('service','Individual Counseling')))
                    st.write('')
                    additional=st.text_area('Additional Information (Optional)',D.get('additional',''),placeholder='Is there anything else you would like our team to know?',height=150)
                D.update(reasons=reasons,other=other,service=service,additional=additional);ok=bool(reasons) and ('Other' not in reasons or bool(other.strip()))
            elif i==1:
                with a:
                    genders=['No Preference','Female','Male','Non-binary'];ages=['No Preference','25–35','35–45','45+'];formats=['Online','In-Person','Either']
                    gender=st.selectbox('Preferred Therapist Gender (Optional)',genders,index=genders.index(D.get('gender','No Preference')))
                    age=st.selectbox('Preferred Therapist Age Group (Optional)',ages,index=ages.index(D.get('age','No Preference')))
                    mode=st.selectbox('Preferred Session Format *',formats,index=formats.index(D['mode']) if D.get('mode') in formats else None,placeholder='Select session format')
                    pref=st.text_area('Additional Therapist Preferences (Optional)',D.get('pref',''),placeholder='Anything else we should know about your preferred therapist?',height=100)
                with b:
                    st.markdown('<div class="cp-lbl">Preferred Appointment Dates &amp; Times (Optional)</div><div class="cp-hint">Add dates and times in order of preference. Your first choice is your top priority, and our team will try it first.</div>',unsafe_allow_html=True)
                    slots=[(d if d and d>=date.today() else None,t) for d,t in D.setdefault('slots',[(None,time(12))])];new=[];remove=None;opts=time_options()
                    with st.container(key='slots'):
                        for k,(dt,tm) in enumerate(slots):
                            if dt is not None:x,y,z=st.columns([5,5,1],vertical_alignment='center')
                            else:x,y=st.columns(2,vertical_alignment='center');z=None
                            dt=x.date_input('Date',dt,min_value=date.today(),key=f'dt{k}',label_visibility='collapsed',format='MM/DD/YYYY')
                            tm=y.selectbox('Time',opts,index=opts.index(tm) if tm in opts else opts.index(time(12)),format_func=time_label,key=f'tm{k}',label_visibility='collapsed')
                            new.append((dt,tm))
                            if z is not None and z.button(':material/delete:',key=f'del{k}'):remove=k
                    D['slots']=new
                    if remove is not None:D['slots'].pop(remove);st.rerun()
                    with st.container(key='add_slot'):
                        if st.button('Add Another Date & Time',icon=':material/add:'):D['slots'].append((None,time(12)));st.rerun()
                    st.markdown('<div class="cp-hint" style="margin-top:6px">Counseling sessions typically last between 45 and 90 minutes.</div>',unsafe_allow_html=True)
                D.update(gender=gender,age=age,mode=mode,pref=pref);ok=mode is not None
            elif i==2:
                tried=S.get('ins_try',False)
                def ferr(col,msg):
                    if msg:col.markdown(f'<div class="cp-ferr">{html.escape(msg)}</div>',unsafe_allow_html=True)
                provider=a.text_input('Provider Name (Optional)',D.get('provider',''),placeholder='Enter insurance provider')
                p_slot=a.empty()
                start=b.date_input('Coverage Start Date (Optional)',D.get('start'),format='MM/DD/YYYY')
                s_slot=b.empty()
                plan=a.text_input('Plan Name (Optional)',D.get('plan',''),placeholder='Enter plan name')
                pl_slot=a.empty()
                end=b.date_input('Coverage End Date (Optional)',D.get('end'),format='MM/DD/YYYY')
                e_slot=b.empty()
                D.update(provider=provider,plan=plan,start=start,end=end)
                filled=[bool(provider.strip()),bool(plan.strip()),start is not None,end is not None]
                if any(filled) and not all(filled):ok=False;err='You started adding insurance, so all four insurance fields are required. If you do not have insurance, leave all four fields blank.'
                elif all(filled) and start>end:ok=False;err='Coverage end date must be on or after the coverage start date.'
                else:ok=True
                if tried and any(filled):
                    # Red message under each insurance field that still needs to be filled in
                    for slot,val,name in [(p_slot,filled[0],'Provider name'),(s_slot,filled[2],'Coverage start date'),(pl_slot,filled[1],'Plan name'),(e_slot,filled[3],'Coverage end date')]:
                        if not val:
                            with slot:ferr(st,name+' is required when adding insurance.')
                    if all(filled) and start>end:
                        with e_slot:ferr(st,'Coverage end date must be on or after the start date.')
                st.markdown('<div class="cp-note"><b>Verification note</b>Insurance is optional. If you do not have insurance, leave all four fields blank and continue. If you add insurance, all four fields are required. Our intake team verifies your details and eligibility after you submit your request, and you can see the result under My Insurances.</div>',unsafe_allow_html=True)
            else:
                cards=[(a,'Counseling Needs',[('Selected reasons',', '.join(D['reasons'])),('Other Description',D['other']),('Service Type',D['service'])],0),
                       (b,'Therapist Preferences',[('Preferred Therapist Gender',D['gender']),('Session Format',D['mode']),('Preferred Appointment Dates & Times','; '.join(fmt(d)+' · '+time_label(t) for d,t in D['slots'] if d))],1),
                       (a,'Insurance Information',[('Provider Name',D['provider']),('Plan Name',D['plan']),('Coverage',fmt(D['start'])+' – '+fmt(D['end']))] if (D.get('provider') or '').strip() else [('Insurance','No insurance provided')],2),
                       (b,'Contact Information',[('Client’s name',P['first']+' '+P['last']),('Email',P['email']),('Preferred Contact Method',P['contact'])],3)]
                for col,title,items,j in cards:
                    with col:
                        with st.container(key=f'rcard{j}'):
                            x,y=st.columns([4,1],vertical_alignment='center')
                            x.markdown(f'<div class="cp-rt">{title}</div>',unsafe_allow_html=True)
                            with y:
                                with st.container(key=f'redit{j}'):
                                    if st.button('Edit',key='edit'+str(j)):
                                        if j==3:go('My Profile')
                                        S.step=j;st.rerun()
                            st.markdown('<div style="padding-bottom:22px">'+''.join(f'<div class="cp-l">{html.escape(label)}</div><div class="cp-v">{html.escape(str(value or "—"))}</div>' for label,value in items)+'</div>',unsafe_allow_html=True)
                st.markdown('<div class="cp-disc">Submitting this request does not confirm an appointment. Our intake team will review your information.</div>',unsafe_allow_html=True);ok=True
            st.divider()
            x,y,z=st.columns([3,1.5,1.5],vertical_alignment='center')
            x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
            if i>0:
                with y:
                    with st.container(key='btn_back'):
                        if st.button('Back: '+steps[i-1],use_container_width=True):S.pop('ins_try',None);S.step-=1;st.rerun()
            with z:
                with st.container(key='btn_next'):
                    nxt=st.button('Next: '+steps[i+1]+' →' if i<3 else 'Submit Request →',use_container_width=True)
            if nxt:
                if not ok and i==2:S.ins_try=True;st.rerun()
                elif not ok:st.error(err)
                elif i<3:S.pop('ins_try',None);S.step+=1;st.rerun()
                else:
                    if U.get('db_id'):
                        # Save the request, its reasons, preferred slots and the insurance to MySQL
                        try:
                            save_request_db(U['db_id'],D);U.update(load_client_account(U['db_id']))
                        except Exception as e:
                            st.error('Could not save your request: '+str(e));st.stop()
                    else:
                        n=max([int(r[0][1:]) for r in U['requests']]+[1052])+1;U['requests'].insert(0,[f'#{n}',D['service'],D['mode'],D['gender'],D['age'],fmt(date.today()),'Submitted'])
                        if (D.get('provider') or '').strip():U['insurances'].append(dict(provider=D['provider'],plan=D['plan'],start=D['start'],end=D['end'],amount='Not yet verified',status='Pending'))
                    S.draft={};S.step=0;go('My Requests')
            if i==2 and S.get('ins_try') and not ok:st.error(err)

    # ================= MY APPOINTMENTS =================
    elif S.route=='My Appointments':
        page_head('My Appointments','View your appointments and their current statuses')
        with st.container(key='pills'):f=filters(['All','Scheduled','Completed','Cancelled','No-Show','Rescheduled'],'af')
        rows=load_appointments(U,P);rr=[r for r in rows if f=='All' or r[5]==f]
        with st.container(key='tbl'):
            widths=[1.5,1.5,1.2,2,1.2,1.4]
            table_head(widths,['Date &amp; Time','Therapist','Type','Location','Status','Invoice'])
            for r in rr:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],r[0],r[1],bold=True);cell(c[1],r[2]);cell(c[2],r[3]);cell(c[3],r[4])
                c[4].markdown(badge(r[5],APPT_COLORS),unsafe_allow_html=True)
                subcolor={'Payment pending':'#c2410c','Paid':'#15803d','Overdue':'#b91c1c','Partially paid':'#c2410c'}.get(r[7],'#64748b')
                c[5].markdown(f'<div class="cp-c"><b>{html.escape(r[6])}</b><small style="color:{subcolor}">{html.escape(r[7])}</small></div>',unsafe_allow_html=True)
                st.divider()
            if not rr:st.markdown('<div class="cp-tnote">No appointments found.</div>',unsafe_allow_html=True)
            table_foot(len(rr),len(rows),'appointments')

    # ================= MY INSURANCES =================
    elif S.route=='My Insurances':
        S.pop('ins_edit',None)
        page_head('My Insurances','Manage the insurance plans on file for your account.')
        st.markdown('<style>'+'''[class*="st-key-ins_delbtn"] button{background:#fff!important;border:1px solid #fecaca!important;border-radius:10px!important;min-height:42px;padding:0 18px!important} [class*="st-key-ins_delbtn"] button :is(p,span){color:#dc2626!important;font-size:16px!important;font-weight:600} [class*="st-key-ins_delyes"] button{background:#dc2626!important;border:none!important;border-radius:10px!important;min-height:42px;padding:0 18px!important;white-space:nowrap} [class*="st-key-ins_delyes"] button :is(p,span){color:#fff!important;font-size:16px!important;font-weight:600} .cp-del{background:#fef2f2;border:1px solid #fecaca;border-radius:10px;padding:12px 16px;color:#991b1b;font-size:15px;margin:8px 0 4px;font-family:'Inter',sans-serif}'''+'</style>',unsafe_allow_html=True)
        m=S.pop('ins_msg',None)
        if m:(st.success if m[0]=='ok' else st.error)(m[1])
        _,b=st.columns([5,1.2])
        with b:
            with st.container(key='btn_new'):
                if st.button('Add Insurance',icon=':material/add:'):S.ins_edit=-1;go('Edit Insurance')
        if not U['insurances']:st.markdown('<div class="cp-note white">You have no insurance on file. Click Add Insurance to add a plan.</div>',unsafe_allow_html=True)
        cols=st.columns(2,gap='medium')
        for j,p in enumerate(U['insurances']):
            with cols[j%2]:
                with st.container(key=f'ins_card{j}'):
                    st.markdown(f'<div class="cp-ins-head"><div><div class="cp-ins-name">{html.escape(p["provider"])}</div><div class="cp-ins-plan">{html.escape(p["plan"])}</div></div>{badge(p["status"],INS_COLORS)}</div>',unsafe_allow_html=True)
                    st.divider()
                    st.markdown(''.join(f'<div class="cp-row"><span>{label}</span><b>{html.escape(str(value))}</b></div>' for label,value in [('Insurance Coverage',p['amount']),('Coverage Start Date',fmt(p['start'])),('Coverage End Date',fmt(p['end'])),('Eligibility Status',p['status'])]),unsafe_allow_html=True)
                    if S.get('ins_del')==j:
                        # Ask before deleting
                        st.markdown(f'<div class="cp-del">Delete {html.escape(p["provider"])} · {html.escape(p["plan"])}? This cannot be undone.</div>',unsafe_allow_html=True)
                        x,y,_=st.columns([1.3,1,2])
                        with x:
                            with st.container(key=f'ins_delyes{j}'):
                                if st.button('Yes, Delete',key='idy'+str(j)):
                                    S.ins_msg=('ok','Insurance deleted.')
                                    if U.get('db_id'):
                                        # Insurance used on an invoice must stay on file
                                        try:
                                            if query("SELECT InvoiceID FROM Invoice WHERE InsuranceID=%s LIMIT 1",(p.get('id'),)):
                                                S.ins_msg=('error','This insurance is linked to an invoice, so it cannot be deleted. Please contact our staff.')
                                            else:execute("DELETE FROM Insurance WHERE InsuranceID=%s AND ClientID=%s",(p.get('id'),U['db_id']))
                                        except Exception as e:S.ins_msg=('error','Could not delete the insurance: '+str(e))
                                    else:U['insurances'].pop(j)
                                    S.pop('ins_del',None);st.rerun()
                        with y:
                            with st.container(key=f'ins_edit_no{j}'):
                                if st.button('Cancel',key='idn'+str(j)):S.pop('ins_del',None);st.rerun()
                    else:
                        x,y,_=st.columns([1,1.2,3])
                        with x:
                            with st.container(key=f'ins_edit{j}'):
                                if st.button('Edit',key='ie'+str(j)):S.ins_edit=j;go('Edit Insurance')
                        with y:
                            with st.container(key=f'ins_delbtn{j}'):
                                if st.button('Delete',key='idel'+str(j)):S.ins_del=j;st.rerun()
        st.write('')
        st.markdown('<div class="cp-note white"><b>About eligibility</b>Our intake staff verify insurance details and eligibility. Check the eligibility status here after your plan is reviewed.</div>',unsafe_allow_html=True)

    # ================= EDIT / ADD INSURANCE (separate page) =================
    elif S.route=='Edit Insurance':
        j=S.get('ins_edit')
        if j is None or j>=len(U['insurances']):go('My Insurances')
        p=U['insurances'][j] if j>=0 else {}
        page_head('Edit Insurance' if j>=0 else 'Add Insurance','Update the insurance plan on file. Changes are sent to our intake team for verification.' if j>=0 else 'Add an insurance plan to your account. Our intake team will verify it.')
        with st.container(key='redit_back_ins'):
            if st.button('← Back to My Insurances'):go('My Insurances')
        with st.container(key='ins_form'):
            st.markdown('<div class="cp-sec">Insurance Information</div>',unsafe_allow_html=True)
            with st.form('insurance_edit'):
                a,b=st.columns(2,gap='large')
                provider=a.text_input('Provider Name *',p.get('provider',''),placeholder='Enter insurance provider')
                start=b.date_input('Coverage Start Date *',p.get('start'),format='MM/DD/YYYY')
                plan=a.text_input('Plan Name *',p.get('plan',''),placeholder='Enter plan name')
                end=b.date_input('Coverage End Date *',p.get('end'),format='MM/DD/YYYY')
                st.divider()
                x,y,z=st.columns([4,1,1],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='ins_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='ins_save'):save=st.form_submit_button('Save',use_container_width=True)
            if cancel:go('My Insurances')
            if save:
                if not(provider.strip() and plan.strip() and start and end):st.error('Please fill in all required fields.')
                elif start>end:st.error('Coverage end date must be on or after the start date.')
                else:
                    if U.get('db_id'):
                        try:
                            if j<0:execute("INSERT INTO Insurance (ClientID,PlanName,ProviderName,Coverage,CoverageStartDate,CoverageEndDate,EligibilityStatus) VALUES (%s,%s,%s,NULL,%s,%s,'Pending')",(U['db_id'],plan.strip(),provider.strip(),start,end))
                            else:execute("UPDATE Insurance SET PlanName=%s,ProviderName=%s,CoverageStartDate=%s,CoverageEndDate=%s,EligibilityStatus='Pending' WHERE InsuranceID=%s AND ClientID=%s",(plan.strip(),provider.strip(),start,end,p.get('id'),U['db_id']))
                        except Exception as e:
                            st.error('Could not save the insurance: '+str(e));st.stop()
                    else:
                        rec=dict(provider=provider,plan=plan,start=start,end=end,amount=p.get('amount','Not yet verified'),status='Pending')
                        if j<0:U['insurances'].append(rec)
                        else:U['insurances'][j]=rec
                    go('My Insurances')

    # ================= MY REFERRALS =================
    elif S.route=='My Referrals':
        page_head('My Referrals','View your referrals to external providers.')
        rows=load_referrals(U)
        with st.container(key='tbl'):
            widths=[2.1,1.4,1.9,1.1,1.1,1.1]
            table_head(widths,['Provider','Type','Contact','Referral Date','Follow-Up','Status'])
            for r in rows:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],r[0],r[1],bold=True);cell(c[1],r[2]);cell(c[2],r[3],r[4],bold=True);cell(c[3],r[5]);cell(c[4],r[6])
                c[5].markdown(badge(r[7],REF_COLORS),unsafe_allow_html=True)
                st.divider()
            if not rows:st.markdown('<div class="cp-tnote">No referrals found.</div>',unsafe_allow_html=True)
            st.markdown('<div class="cp-tnote">For questions about your referrals, please contact our staff.</div>',unsafe_allow_html=True)
            table_foot(len(rows),len(rows),'referrals')

    # ================= MY PROFILE =================
    elif S.route=='My Profile':
        page_head('My Profile','Manage your account and personal information.')
        genders=['Female','Male','Non-binary','Prefer not to say'];countries=COUNTRIES;contacts=['Email','Phone','Text']
        CODES=ALL_STATES;state_now=P.get('state') if P.get('state') in CODES else STATES.get(P.get('state'))
        with st.container(key='pf_card'):
            with st.form('profile'):
                st.markdown('<div class="cp-sec">Account Information</div>',unsafe_allow_html=True)
                a,b,c=st.columns(3)
                first=a.text_input('First Name *',P.get('first',''))
                last=b.text_input('Last Name *',P.get('last',''))
                email=c.text_input('Email *',P.get('email',''))
                st.divider()
                st.markdown('<div class="cp-sec">Personal Information</div>',unsafe_allow_html=True)
                a,b=st.columns(2)
                dob=a.date_input('Date of Birth *',P.get('dob'),min_value=date(1900,1,1),max_value=date.today(),format='MM/DD/YYYY')
                gender=b.selectbox('Gender *',genders,index=genders.index(P['gender']) if P.get('gender') in genders else None,placeholder='Select gender')
                address=st.text_input('Street Address *',P.get('address',''),placeholder='Street address, apartment or unit')
                a,b,c=st.columns(3)
                city=a.text_input('City *',P.get('city',''))
                state_code=b.selectbox('State / Province *',CODES,index=CODES.index(state_now) if state_now in CODES else None,placeholder='Select state')
                zipc=c.text_input('ZIP / Postal Code *',P.get('zip',''))
                a,b,c=st.columns(3)
                country=a.selectbox('Country *',countries,index=countries.index(P['country']) if P.get('country') in countries else None,placeholder='Select country')
                phone=b.text_input('Phone Number *',P.get('phone',''),placeholder='+1  (555) 000-0000')
                contact=c.selectbox('Preferred Contact Method',contacts,index=contacts.index(P['contact']) if P.get('contact') in contacts else 0)
                st.divider()
                x,y,z=st.columns([4,1,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='pf_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='pf_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
            if cancel:go('My Requests')
            if save:
                p=dict(first=first.strip(),last=last.strip(),email=email.strip().lower(),dob=dob,gender=gender,address=address.strip(),city=city.strip(),state=state_code or '',zip=zipc.strip().upper(),country=country,phone=phone.strip(),contact=contact)
                if not all(p.values()):st.error('Please complete all required fields.')
                elif state_error(p['country'],p['state']):st.error(state_error(p['country'],p['state']))
                elif not postal_ok(p['country'],p['zip']):st.error('Enter a valid 5-digit ZIP code.' if p['country']=='USA' else 'Enter a valid Canadian postal code, for example K1A 0B1.')
                elif not valid(p):st.error('Please enter valid required information.')
                elif p['email']!=S.user and p['email'] in S.accounts:st.error('Email already registered.')
                elif U.get('db_id') and query("SELECT UserID FROM User WHERE Email=%s AND UserID<>%s",(p['email'],U['db_id'])):st.error('Email already registered.')
                else:
                    if U.get('db_id'):
                        # Save the profile to the User and Client tables
                        try:
                            with transaction() as cur:
                                cur.execute("UPDATE User SET FirstName=%s,LastName=%s,Email=%s WHERE UserID=%s",(p['first'],p['last'],p['email'],U['db_id']))
                                cur.execute("UPDATE Client SET DateOfBirth=%s,Gender=%s,Street=%s,City=%s,State=%s,ZipCode=%s,Country=%s,PhoneNumber=%s,PreferredContactMethod=%s WHERE ClientID=%s",
                                            (p['dob'],p['gender'],p['address'],p['city'],p['state'],p['zip'],p['country'],p['phone'],p['contact'],U['db_id']))
                            if S.get('db_user'):S.db_user['name']=p['first']+' '+p['last']
                        except Exception as e:
                            st.error('Could not save your profile: '+str(e));st.stop()
                    old=S.user;U['profile']=p;S.accounts[p['email']]=U;S.user=p['email']
                    if old!=S.user:del S.accounts[old]
                    st.success('Changes saved.')