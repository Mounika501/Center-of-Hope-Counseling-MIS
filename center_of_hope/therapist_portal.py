# Therapist pages: My Appointments, Appointment Details, My Availability, My Profile
# Layout and styling follow "Group 5 UI - Full Set" (therapist screens). Uses the shared styles from client_portal.py.
from common import *
from client_portal import CLIENT_CSS,page_head,table_head,cell,badge,APPT_COLORS,time_options,time_label
from datetime import datetime,timedelta

SPECIALIZATIONS=['Anxiety or Stress','Depression or Low Mood','Relationship or Family Issues','Grief or Loss','Trauma-Related Concerns','Life Transitions or Adjustment','Self-Esteem or Personal Growth']
PER_PAGE=6

THERAPIST_CSS='''<style>
[class*="st-key-tcard"]{background:#fff;border-radius:16px;box-shadow:0 8px 28px rgba(15,23,42,0.06);padding:26px 30px 24px}
.st-key-tsearch [data-baseweb=input]{border:1px solid #cbd5e1!important;border-radius:10px!important;background:#fff!important;min-height:50px}
.st-key-tsearch [data-baseweb=input] > div,.st-key-tsearch input{background:#fff!important;font-size:16px!important}
:is(.st-key-t_back,.st-key-wk_next,.st-key-av_add,.st-key-tp_save){align-items:flex-end}
:is(.st-key-t_back,.st-key-wk_prev,.st-key-wk_next,.st-key-av_cancel,.st-key-tp_cancel) button{background:#fff!important;border:1px solid #cbd5e1!important;border-radius:10px!important;min-height:46px;padding:0 20px!important}
:is(.st-key-t_back,.st-key-wk_prev,.st-key-wk_next,.st-key-av_cancel,.st-key-tp_cancel) button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
:is(.st-key-av_add,.st-key-tp_save) button{background:#0f766e!important;border:none!important;border-radius:10px!important;min-height:46px;padding:0 20px!important}
:is(.st-key-av_add,.st-key-tp_save) button :is(p,span){color:#fff!important;font-size:16px!important;font-weight:600}
:is(.st-key-pg_prev,.st-key-pg_next) .stButton button{background:#fff!important;border:1px solid #e2e8f0!important;border-radius:8px!important;width:36px!important;height:36px!important;min-height:36px!important;padding:0!important;box-shadow:none!important}
:is(.st-key-pg_prev,.st-key-pg_next) .stButton button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:500}
:is(.st-key-pg_prev,.st-key-pg_next) .stButton button:disabled{background:#fff!important;opacity:1}
:is(.st-key-pg_prev,.st-key-pg_next) .stButton button:disabled :is(p,span){color:#cbd5e1!important}
.cp-pgtxt{color:#64748b;font-size:15px;line-height:36px;height:36px;margin:0;text-align:center;font-family:'Inter',sans-serif;white-space:nowrap}
.st-key-tbl{padding-bottom:26px!important}
/* small groups (pager, Previous/Next, Edit · Remove): keep items together and vertically centred */
[data-testid=stHorizontalBlock]:has(.cp-pgtxt):not(:has([data-testid=stHorizontalBlock])),
[data-testid=stHorizontalBlock]:has(.st-key-wk_prev):not(:has([data-testid=stHorizontalBlock])),
[data-testid=stHorizontalBlock]:has(.cp-dot):not(:has([data-testid=stHorizontalBlock])){padding:0!important;justify-content:flex-end;align-items:center!important;flex-wrap:nowrap;gap:12px}
[data-testid=stHorizontalBlock]:has(.cp-dot):not(:has([data-testid=stHorizontalBlock])){justify-content:flex-start;gap:6px}
[data-testid=stHorizontalBlock]:has(.cp-pgtxt):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn],
[data-testid=stHorizontalBlock]:has(.st-key-wk_prev):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn],
[data-testid=stHorizontalBlock]:has(.cp-dot):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn]{flex:0 0 auto!important;width:auto!important;min-width:0!important}
[data-testid=stColumn]:has(> div :is(.cp-pgtxt,.cp-dot)) :is([data-testid=stElementContainer],.element-container,[data-testid=stMarkdown],[data-testid=stMarkdownContainer]){margin:0!important;padding:0!important}
:is(.st-key-wk_prev,.st-key-wk_next) .stButton button{min-height:42px!important;padding:0 18px!important}
.cp-dot{color:#0f766e;font-weight:700;font-size:16px;line-height:24px;text-align:center;font-family:'Inter',sans-serif;padding:0!important}

[data-testid=stHorizontalBlock]:has([class*="st-key-avbtn_"]):not(:has([data-testid=stHorizontalBlock])){padding:0!important;justify-content:flex-start;align-items:center!important;flex-wrap:nowrap;gap:10px}
[data-testid=stHorizontalBlock]:has([class*="st-key-avbtn_"]):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn]{flex:0 0 auto!important;width:auto!important;min-width:0!important}
.st-key-tbl [class*="st-key-avbtn_"] .stButton button{background:#fff!important;border:1px solid #cbd5e1!important;border-radius:10px!important;min-height:42px!important;padding:0 18px!important;box-shadow:none!important}
.st-key-tbl [class*="st-key-avbtn_"] .stButton button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
.cp-week{display:inline-flex;align-items:center;gap:10px;border:1px solid #cbd5e1;border-radius:10px;padding:11px 20px;background:#fff;color:#0f766e;font-weight:600;font-size:16px;font-family:'Inter',sans-serif}
.cp-fhint{font-size:14px;color:#64748b;margin-top:-8px;font-family:'Inter',sans-serif}
.st-key-specs [data-testid=stCheckbox] p{font-size:16px!important;color:#334155}
</style>'''
CAL_ICON='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0f766e" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></svg>'

def to_time(v):
    # MySQL TIME columns come back as timedelta
    if isinstance(v,timedelta):return (datetime.min+v).time()
    return v

def fields_grid(items,cols=2):
    for k in range(0,len(items),cols):
        cs=st.columns(cols)
        for c,(label,value) in zip(cs,items[k:k+cols]):
            c.markdown(f'<div class="cp-l">{html.escape(label)}</div><div class="cp-v">{html.escape(str(value if value not in (None,"") else "—"))}</div>',unsafe_allow_html=True)

def load_therapist(uid):
    # Load this therapist's profile and availability from MySQL once per login
    u=query("SELECT u.FirstName,u.LastName,u.Email,t.* FROM User u JOIN Therapist t ON t.TherapistID=u.UserID WHERE u.UserID=%s",(uid,))[0]
    specs=[r['SpecializationName'] for r in query("SELECT s.SpecializationName FROM TherapistSpecialization ts JOIN Specialization s ON s.SpecializationID=ts.SpecializationID WHERE ts.TherapistID=%s",(uid,))]
    avail=[(r['AvailableDate'],to_time(r['StartTime']),to_time(r['EndTime'])) for r in query("SELECT AvailableDate,StartTime,EndTime FROM TherapistAvailability WHERE TherapistID=%s ORDER BY AvailableDate,StartTime",(uid,))]
    prof=dict(first=u['FirstName'],last=u['LastName'],email=u['Email'],gender=u['Gender'],dob=u['DateOfBirth'],code=u['CountryCode'],phone=u['PhoneNumber'],license=u['LicenseNumber'],mode=u['ServiceMode'],special=specs)
    return prof,avail

def load_appointments(uid,name):
    rows=[]
    if uid:
        try:
            for a in query("SELECT a.AppointmentID,a.AppointmentDateTime,a.AppointmentType,a.MeetingLocation,a.AppointmentStatus,a.CreatedAt,a.ClientID,cu.FirstName AS CFirst,cu.LastName AS CLast,iu.FirstName AS IFirst,iu.LastName AS ILast FROM Appointment a JOIN User cu ON cu.UserID=a.ClientID JOIN User iu ON iu.UserID=a.CreatedBy WHERE a.TherapistID=%s ORDER BY a.AppointmentDateTime DESC",(uid,)):
                loc=a['MeetingLocation'] or '—'
                if loc.startswith('http'):loc='Online'
                rows.append(dict(id=str(a['AppointmentID']),day=fmt(a['AppointmentDateTime']),clock=time_label(a['AppointmentDateTime']),client=a['CFirst']+' '+a['CLast'],cid=a['ClientID'],mode=a['AppointmentType'],location=loc,status=a['AppointmentStatus'],
                                 by=a['IFirst'][0]+'. '+a['ILast']+' · Intake Staff',created=fmt(a['CreatedAt'])+' · '+time_label(a['CreatedAt'])))
        except Exception as e:
            st.error('Could not load appointments from the database: '+str(e))
    else:
        for i,d,t,c,m,l,s in [('2036','Nov 5, 2026','10:00 AM','Sam Patel','Online','Online','Scheduled'),('','Nov 6, 2026','2:30 PM','Avery Brooks','Online','Online','Scheduled'),('','Nov 9, 2026','5:00 PM','Jordan Miller','In-Person','Center of Hope, Room 1','Scheduled'),('','Oct 29, 2026','3:00 PM','Jamie Wilson','Online','Online','Completed'),('','Oct 27, 2026','11:00 AM','Casey Rivera','In-Person','Center of Hope, Room 1','Completed'),('','Sep 24, 2026','9:30 AM','Taylor Nguyen','Online','Online','Cancelled')]:
            rows.append(dict(id=i,day=d,clock=t,client=c,cid=None,mode=m,location=l,status=s,by='A. Lopez · Intake Staff' if i else 'Not provided',created='Nov 2, 2026 · 9:15 AM' if i else 'Not provided'))
    rows+=[dict(id=x['id'].lstrip('#'),day=x['day'],clock=x['clock'],client=x['client'],cid=None,mode=x['mode'],location=x['location'],status=x['status'],by='A. Lopez · Intake Staff',created='—') for x in S.get('ia',[]) if x.get('new') and x['therapist']==name]
    return rows

def client_details(r):
    # Client information and their latest counseling request for the Appointment Details page
    if r['cid']:
        try:
            c=query("SELECT u.FirstName,u.LastName,u.Email,c.* FROM User u JOIN Client c ON c.ClientID=u.UserID WHERE u.UserID=%s",(r['cid'],))[0]
            info=[('Name',c['FirstName']+' '+c['LastName']),('Date of Birth',fmt(c['DateOfBirth'])),('Gender',c['Gender']),('Phone',c['CountryCode']+' '+c['PhoneNumber']),('Email',c['Email']),('Preferred Contact',c['PreferredContactMethod'] or '—')]
            address=f"{c['Street']}, {c['City']}, {c['State']} {c['ZipCode']}, {c['Country']}"
            req=query("SELECT * FROM Request WHERE ClientID=%s ORDER BY SubmittedAt DESC LIMIT 1",(r['cid'],))
            if req:
                q=req[0];reasons=query("SELECT rs.ReasonName,rr.OtherDescription FROM RequestReason rr JOIN Reason rs ON rs.ReasonID=rr.ReasonID WHERE rr.RequestID=%s",(q['RequestID'],))
                rtext=', '.join(x['ReasonName']+(f" ({x['OtherDescription']})" if x['OtherDescription'] else '') for x in reasons) or '—'
                request=('Counseling Request #'+str(q['RequestID']),[('Service Type',q['ServiceType']),('Format',q['PreferredSessionFormat'])],[('Reasons',rtext),('Additional Information',q['AdditionalInformation'] or 'No additional information provided.'),('Additional Therapist Preferences',q['AdditionalTherapistPreferences'] or 'No additional preferences provided.')])
            else:request=('Counseling Request',[],[('Request','No counseling request on file.')])
            return info,address,request
        except Exception as e:
            st.error('Could not load client details from the database: '+str(e))
    if r['id']=='2036':
        return ([('Name','Sam Patel'),('Date of Birth','Mar 3, 1991'),('Gender','Male'),('Phone','+1 (555) 010-3340'),('Email','sam.patel@example.com'),('Preferred Contact','Email')],'88 Example Ave, Mount Pleasant, MI 48858, US',
                ('Counseling Request #1048',[('Service Type','Individual Counseling'),('Format','Online')],[('Reasons','Anxiety or Stress'),('Additional Information','Prefers evening sessions.'),('Additional Therapist Preferences','No additional preferences provided.')]))
    return [('Name',r['client'])],'—',('Counseling Request',[],[('Request','Request details not supplied.')])


def therapist_portal():
    db=S.get('db_user');uid=db['id'] if db and 'Therapist' in db.get('roles',[]) else None
    # ---------- Load profile and availability once per login ----------
    if S.get('t_uid','none')!=uid:
        if uid:
            try:prof,avail=load_therapist(uid)
            except Exception as e:
                st.error('Could not load your therapist profile from the database: '+str(e));st.stop()
        else:
            prof=dict(first='Emily',last='Carter',email='emily.carter@centerofhope.example',gender='Female',dob=date(1984,6,18),code='+1',phone='(555) 010-1182',license='MI-LPC-6401012846',mode='Both',special=['Anxiety or Stress','Life Transitions or Adjustment'])
            avail=[(date(2026,11,3),time(10),time(11)),(date(2026,11,4),time(14),time(16)),(date(2026,11,5),time(14,30),time(16,30)),(date(2026,11,6),time(9),time(12))]
        S.t_uid=uid;S.t_prof=prof;S.t_avail=avail;S.t_page=1;S.pop('ta_edit',None)
        first_day=min((d for d,_,_ in avail if d>=date.today()),default=date.today())
        S.t_week=first_day-timedelta(days=first_day.weekday())
    P=S.t_prof;name='Dr. '+P['first']+' '+P['last']
    st.markdown((CLIENT_CSS+THERAPIST_CSS).replace('\n',' '),unsafe_allow_html=True)

    # ================= SIDEBAR =================
    with st.sidebar:
        st.markdown(f'<div class="cp-brand"><div class="cp-logo">♡</div><div>Center of Hope<br>Counseling</div></div>'
                    f'<div class="cp-user">{html.escape(name)}<span>Therapist</span></div>',unsafe_allow_html=True)
        for label,ic in [('My Appointments',':material/calendar_today:'),('My Availability',':material/schedule:'),('My Profile',':material/person:')]:
            active=S.route==label or (label=='My Appointments' and S.route=='Appointment Details') or (label=='My Availability' and S.route=='Edit Availability')
            if st.button(label,icon=ic,key='tn'+label,use_container_width=True,type='primary' if active else 'secondary'):go(label)
        with st.container(key='sb_bottom'):
            st.divider()
            if st.button('Log Out',icon=':material/logout:',key='tlout'):
                S.user=None;S.role='Client';S.pop('t_uid',None);go('Login')

    def avail_form(j):
        # Add form (j=-1) on My Availability, or Edit form (j>=0) on the Edit Availability page
        wk=S.t_week
        d0,s0,e0=S.t_avail[j] if j>=0 else (wk+timedelta(days=7),time(17),time(19))
        opts=time_options()
        with st.container(key='form_card'):
            st.markdown(f'<div class="cp-sec">{"Edit Availability" if j>=0 else "Add Availability"}</div><div class="cp-hint" style="font-size:16px">Choose a date and a start and end time. The end time must be after the start time.</div>',unsafe_allow_html=True)
            with st.form('ta'+str(j)):
                a,b,c=st.columns(3)
                d=a.date_input('Available Date *',d0,min_value=min(date.today(),d0),format='MM/DD/YYYY')
                s=b.selectbox('Start Time *',opts,index=opts.index(s0) if s0 in opts else 0,format_func=time_label)
                e=c.selectbox('End Time *',opts,index=opts.index(e0) if e0 in opts else 0,format_func=time_label)
                st.divider()
                x,y,z=st.columns([4,.9,1.4],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='av_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='av_add'):save=st.form_submit_button('Save Changes' if j>=0 else 'Add Availability',use_container_width=True)
            if cancel:S.pop('ta_edit',None);go('My Availability')
            if save:
                if d is None:st.error('Please choose a date.')
                elif d<date.today():st.error('Please choose today or a future date.')
                elif e<=s:st.error('End time must be after start time.')
                elif any(k!=j and dt==d and s<end and e>start for k,(dt,start,end) in enumerate(S.t_avail)):st.error('This slot overlaps an existing slot.')
                else:
                    if uid:
                        try:
                            if j>=0:execute("UPDATE TherapistAvailability SET AvailableDate=%s,StartTime=%s,EndTime=%s WHERE TherapistID=%s AND AvailableDate=%s AND StartTime=%s",(d,s,e,uid,d0,s0))
                            else:execute("INSERT INTO TherapistAvailability (TherapistID,AvailableDate,StartTime,EndTime) VALUES (%s,%s,%s,%s)",(uid,d,s,e))
                        except Exception as ex:st.error('Could not save availability: '+str(ex));st.stop()
                    if j>=0:S.t_avail[j]=(d,s,e)
                    else:S.t_avail.append((d,s,e))
                    S.pop('ta_edit',None);S.t_week=d-timedelta(days=d.weekday());S.t_saved=True;go('My Availability')


    rows=load_appointments(uid,name)
    if S.pop('t_saved',False):st.success('Changes saved successfully.')

    # ================= MY APPOINTMENTS =================
    if S.route=='My Appointments':
        page_head('My Appointments','View your scheduled and completed appointments.')
        a,b=st.columns([3.2,1.3],vertical_alignment='center')
        with a:
            with st.container(key='pills'):f=filters(['All','Scheduled','Completed','Cancelled','No-Show','Rescheduled'],'taf')
        with b:
            with st.container(key='tsearch'):q=st.text_input('Search',placeholder='Search by client or appointment',label_visibility='collapsed').lower().strip()
        rr=[r for r in rows if (f=='All' or r['status']==f) and (not q or q in (r['client']+' '+r['id']+' '+r['day']).lower())]
        pages=max(1,-(-len(rr)//PER_PAGE));S.t_page=min(max(S.get('t_page',1),1),pages)
        shown=rr[(S.t_page-1)*PER_PAGE:S.t_page*PER_PAGE]
        with st.container(key='tbl'):
            widths=[1.4,1.4,1.5,2,1.5,.9]
            table_head(widths,['Date &amp; Time','Client','Type','Location','Status',''])
            for k,r in enumerate(shown):
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],r['day'],r['clock'],bold=True);cell(c[1],r['client']);cell(c[2],r['mode']);cell(c[3],r['location'])
                c[4].markdown(badge(r['status'],APPT_COLORS),unsafe_allow_html=True)
                if c[5].button('View →',key=f'tv{S.t_page}_{k}'):S.therapist_selected=r;go('Appointment Details')
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No appointments found.</div>',unsafe_allow_html=True)
            x,pg=st.columns([6,2.1],vertical_alignment='center')
            x.markdown(f'<div class="cp-foot" style="padding:6px 0">Showing {len(shown)} of {len(rr)} appointments</div>',unsafe_allow_html=True)
            with pg:
                y,z,w=st.columns(3,vertical_alignment='center')
                with y:
                    with st.container(key='pg_prev'):
                        if st.button('‹',disabled=S.t_page<=1):S.t_page-=1;st.rerun()
                z.markdown(f'<div class="cp-pgtxt">Page {S.t_page} of {pages}</div>',unsafe_allow_html=True)
                with w:
                    with st.container(key='pg_next'):
                        if st.button('›',disabled=S.t_page>=pages):S.t_page+=1;st.rerun()
        st.write('')
        st.markdown('<div class="cp-note white"><b>Appointment scheduling</b>Appointments are scheduled by the intake team. Keep My Availability up to date so staff can offer your open times to clients.</div>',unsafe_allow_html=True)

    # ================= APPOINTMENT DETAILS =================
    elif S.route=='Appointment Details':
        r=S.get('therapist_selected')
        if not r:go('My Appointments')
        page_head('Appointment #'+r['id'] if r['id'] else 'Appointment Details','')
        a,b=st.columns([4,1.3],vertical_alignment='center')
        a.markdown(badge(r['status'],APPT_COLORS),unsafe_allow_html=True)
        with b:
            with st.container(key='t_back'):
                if st.button('Back to Appointments',icon=':material/arrow_back:'):go('My Appointments')
        st.write('')
        info,address,(rtitle,rpairs,rrows)=client_details(r)
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='tcard_appt'):
                st.markdown('<div class="cp-sec">Appointment Details</div>',unsafe_allow_html=True)
                fields_grid([('Date',r['day']),('Time',r['clock']),('Type',r['mode']),('Meeting Location',r['location']),('Therapist',name),('Status',r['status']),('Created By',r['by']),('Created At',r['created'])])
                st.markdown('<div style="height:18px"></div>',unsafe_allow_html=True)
            st.write('')
            st.markdown('<div class="cp-note white"><b>Scheduling changes</b>Contact the intake team to request a date, time or location change for this appointment.</div>',unsafe_allow_html=True)
        with b:
            with st.container(key='tcard_client'):
                st.markdown('<div class="cp-sec">Client Information</div>',unsafe_allow_html=True)
                fields_grid(info)
                if address!='—':fields_grid([('Address',address)],cols=1)
                st.markdown('<div style="height:18px"></div>',unsafe_allow_html=True)
            st.write('')
            with st.container(key='tcard_req'):
                st.markdown(f'<div class="cp-sec">{html.escape(rtitle)}</div>',unsafe_allow_html=True)
                if rpairs:fields_grid(rpairs)
                fields_grid(rrows,cols=1)
                st.markdown('<div style="height:18px"></div>',unsafe_allow_html=True)

    # ================= MY AVAILABILITY =================
    elif S.route=='My Availability':
        page_head('My Availability','Manage the date and time slots the intake team can use for scheduling.')
        wk=S.t_week
        a,wb=st.columns([4,1.6],vertical_alignment='center')
        a.markdown(f'<div class="cp-week">{CAL_ICON}{wk.strftime("%b")} {wk.day} – {fmt(wk+timedelta(days=6))}</div>',unsafe_allow_html=True)
        with wb:
            b,c=st.columns(2,vertical_alignment='center')
            with b:
                with st.container(key='wk_prev'):
                    if st.button('Previous',disabled=wk<=date.today()-timedelta(days=date.today().weekday())):S.t_week-=timedelta(days=7);st.rerun()
            with c:
                with st.container(key='wk_next'):
                    if st.button('Next'):S.t_week+=timedelta(days=7);st.rerun()
        st.write('')
        week_rows=[(j,s) for j,s in sorted(enumerate(S.t_avail),key=lambda x:(x[1][0],x[1][1])) if wk<=s[0]<wk+timedelta(days=7)]
        with st.container(key='tbl'):
            widths=[2.4,1.7,1.7,1.8]
            table_head(widths,['Available Date','Start Time','End Time',''])
            for n,(j,(d,s,e)) in enumerate(week_rows):
                c=st.columns(widths,vertical_alignment='center')
                label=d.strftime('%A')+', '+fmt(d)
                if n==0:cell(c[0],label,'Eastern time',bold=True)
                else:cell(c[0],label)
                cell(c[1],time_label(s));cell(c[2],time_label(e))
                with c[3]:
                    x,z=st.columns(2,vertical_alignment='center',gap='small')
                    with x:
                        with st.container(key=f'avbtn_e{j}'):
                            ed=st.button('Edit',key=f'tae{j}')
                    if ed:S.ta_edit=j;go('Edit Availability')
                    with z:
                        with st.container(key=f'avbtn_r{j}'):
                            rm=st.button('Remove',key=f'tar{j}')
                    if rm:
                        if uid:
                            try:execute("DELETE FROM TherapistAvailability WHERE TherapistID=%s AND AvailableDate=%s AND StartTime=%s",(uid,d,s))
                            except Exception as ex:st.error('Could not remove the slot: '+str(ex));st.stop()
                        S.t_avail.pop(j);S.pop('ta_edit',None);st.rerun()
                st.divider()
            if not week_rows:st.markdown('<div class="cp-tnote">No availability slots this week.</div>',unsafe_allow_html=True)
            st.markdown(f'<div class="cp-tnote" style="padding-bottom:6px">{len(week_rows)} availability slots</div>',unsafe_allow_html=True)
        st.write('')
        S.pop('ta_edit',None)
        avail_form(-1)

    # ================= EDIT AVAILABILITY (separate page) =================
    elif S.route=='Edit Availability':
        j=S.get('ta_edit',-1)
        if j<0 or j>=len(S.t_avail):go('My Availability')
        page_head('Edit Availability','Update the date and time of this availability slot.')
        with st.container(key='redit_back_av'):
            if st.button('← Back to My Availability'):S.pop('ta_edit',None);go('My Availability')
        avail_form(j)

    # ================= MY PROFILE =================
    elif S.route=='My Profile':
        page_head('My Profile','Manage your account, contact details and professional information.')
        genders=['Female','Male','Non-binary','Prefer not to say'];codes=PHONE_CODES;modes=['In-Person','Online','Both']
        with st.container(key='pf_card'):
            with st.form('therapist_profile_form'):
                st.markdown('<div class="cp-sec">Account Information</div>',unsafe_allow_html=True)
                a,b,c=st.columns(3)
                first=a.text_input('First Name *',P['first'])
                last=b.text_input('Last Name *',P['last'])
                c.text_input('Email *',P['email'],disabled=True)
                st.divider()
                st.markdown('<div class="cp-sec">Personal &amp; Contact Information</div>',unsafe_allow_html=True)
                a,b=st.columns(2)
                gender=a.selectbox('Gender *',genders,index=genders.index(P['gender']) if P.get('gender') in genders else 0)
                dob=b.date_input('Date of Birth *',P.get('dob'),min_value=date(1900,1,1),max_value=date.today(),format='MM/DD/YYYY')
                a,b=st.columns(2)
                code=a.selectbox('Country Code *',codes,index=codes.index(P['code']) if P.get('code') in codes else 0)
                phone=b.text_input('Phone Number *',P.get('phone',''))
                st.divider()
                st.markdown('<div class="cp-sec">Professional Information</div>',unsafe_allow_html=True)
                a,b=st.columns(2)
                license=a.text_input('License Number *',P.get('license',''))
                mode=b.selectbox('Service Mode *',modes,index=modes.index(P['mode']) if P.get('mode') in modes else 2)
                b.markdown('<div class="cp-fhint">Options: In-Person, Online, Both</div>',unsafe_allow_html=True)
                st.markdown('<div class="cp-sec" style="margin-top:14px">Professional Specializations</div><div class="cp-hint" style="font-size:16px">Select all areas that apply to your practice.</div>',unsafe_allow_html=True)
                special=[]
                with st.container(key='specs'):
                    cols=st.columns(2)
                    for k,v in enumerate(SPECIALIZATIONS):
                        if cols[k%2].checkbox(v,value=v in P.get('special',[]),key='tspec_'+v):special.append(v)
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='tp_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='tp_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
            if cancel:go('My Appointments')
            if save:
                if not first.strip() or not last.strip() or not license.strip() or len(re.sub(r'\D','',phone))<10 or dob is None:st.error('Please complete all required fields.')
                else:
                    if uid:
                        # Save to User, Therapist and TherapistSpecialization
                        try:
                            with transaction() as cur:
                                cur.execute("UPDATE User SET FirstName=%s,LastName=%s WHERE UserID=%s",(first.strip(),last.strip(),uid))
                                cur.execute("UPDATE Therapist SET Gender=%s,DateOfBirth=%s,CountryCode=%s,PhoneNumber=%s,LicenseNumber=%s,ServiceMode=%s WHERE TherapistID=%s",(gender,dob,code,phone.strip(),license.strip(),mode,uid))
                                cur.execute("DELETE FROM TherapistSpecialization WHERE TherapistID=%s",(uid,))
                                for v in special:
                                    cur.execute("INSERT INTO TherapistSpecialization (TherapistID,SpecializationID) SELECT %s,SpecializationID FROM Specialization WHERE SpecializationName=%s",(uid,v))
                            S.db_user['name']=first.strip()+' '+last.strip()
                        except Exception as ex:st.error('Could not save your profile: '+str(ex));st.stop()
                    P.update(first=first.strip(),last=last.strip(),gender=gender,dob=dob,code=code,phone=phone.strip(),license=license.strip(),mode=mode,special=special);st.success('Changes saved.')
    st.stop()