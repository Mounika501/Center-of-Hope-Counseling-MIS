# Referral Coordinator pages: Referrals, Referral Details, Referral Providers, My Profile
# Layout and styling follow "Group 5 UI - Full Set" (referral coordinator screens). Uses the shared styles from client_portal.py.
from common import *

PER_PAGE=6
RC_STATUSES=['Pending','Sent','Accepted','Completed','Declined']

# ---------- Sample data (used by the Administrator portal and the demo client) ----------
def init_referrals():
    if 'rc_profile' not in S:S.rc_profile=dict(first='Nina',last='Brooks',email='nina.brooks@centerofhope.example',code='+1',phone='(555) 010-2210')
    if 'rc_providers' not in S:S.rc_providers={1:dict(name='Lakeside Psychiatric Associates',email='intake@lakeside.example',code='+1',phone='(555) 010-2231',street='120 Example Drive',city='Mount Pleasant',state='Michigan'),2:dict(name='Riverbend Support Group',email='hello@riverbend.example',code='+1',phone='(555) 010-4410',street='',city='Midland',state='Michigan'),3:dict(name='Harbor Community Services',email='care@harbor.example',code='+1',phone='(555) 010-7782',street='',city='Saginaw',state='Michigan')}
    if 'rc_records' not in S:S.rc_records=[dict(id=i,client=c,cid=cid,provider=p,type=t,created=date.fromisoformat(d),follow=date.fromisoformat(f) if f else None,status=s) for i,c,cid,p,t,d,f,s in [(3042,'Sam Patel',1008,1,'Psychiatry','2026-10-22','2026-11-19','Pending'),(3041,'Jordan Miller',1012,3,'Community Support','2026-10-30','2026-11-02','Pending'),(3039,'Avery Brooks',1011,2,'Group Therapy','2026-10-26','2026-10-30','Accepted'),(3028,'Sam Patel',1008,2,'Group Therapy','2026-10-08','2026-11-05','Accepted'),(3009,'Sam Patel',1008,3,'Community Support','2026-09-15',None,'Completed'),(3006,'Riley Chen',1006,1,'Psychiatry','2026-09-10',None,'Declined')]]

RC_CSS='''<style>
[class*="st-key-rccard"]{background:#fff;border-radius:16px;box-shadow:0 8px 28px rgba(15,23,42,0.06);padding:26px 30px 24px}
.st-key-fpills [role=radiogroup]{gap:10px;flex-wrap:wrap}
.st-key-fpills [role=radiogroup] label{border:1px solid #cbd5e1;border-radius:10px;padding:9px 20px;background:#fff;margin:0!important}
.st-key-fpills [role=radiogroup] label > div:first-child,.st-key-fpills [role=radiogroup] label > div:not(:has(p)){display:none!important}
.st-key-fpills [role=radiogroup] label p{font-size:16px!important;color:#0f766e;font-weight:600}
.st-key-fpills [role=radiogroup] label:has(input:checked){background:#e6f9f5;border-color:#0f766e}
:is(.st-key-rsearch,.st-key-psearch) [data-baseweb=input]{border:1px solid #cbd5e1!important;border-radius:10px!important;background:#fff!important;min-height:50px}
:is(.st-key-rsearch,.st-key-psearch) :is([data-baseweb=input] > div,input){background-color:#fff!important;font-size:16px!important}
:is(.st-key-rsearch,.st-key-psearch) input{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%2364748b' stroke-width='2' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='M20 20l-3.5-3.5'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 14px center!important;background-size:20px 20px!important;padding-right:44px!important}
:is(.st-key-rc_back,.st-key-rc_save,.st-key-rp_save,.st-key-rf_save,.st-key-rc_add){align-items:flex-end}
:is(.st-key-rc_back,.st-key-rc_viewprov,.st-key-rc_cancel,.st-key-rp_cancel,.st-key-rf_cancel) button{background:#fff!important;border:1px solid #cbd5e1!important;border-radius:10px!important;min-height:46px;padding:0 20px!important}
:is(.st-key-rc_back,.st-key-rc_viewprov,.st-key-rc_cancel,.st-key-rp_cancel,.st-key-rf_cancel) button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:600}
:is(.st-key-rc_save,.st-key-rp_save,.st-key-rf_save,.st-key-rc_add) button{background:#0f766e!important;border:none!important;border-radius:10px!important;min-height:46px;padding:0 20px!important}
:is(.st-key-rc_save,.st-key-rp_save,.st-key-rf_save,.st-key-rc_add) button :is(p,span){color:#fff!important;font-size:16px!important;font-weight:600}
:is(.st-key-rpg_prev,.st-key-rpg_next) .stButton button{background:#fff!important;border:1px solid #e2e8f0!important;border-radius:8px!important;width:36px!important;height:36px!important;min-height:36px!important;padding:0!important;box-shadow:none!important}
:is(.st-key-rpg_prev,.st-key-rpg_next) .stButton button :is(p,span){color:#0f766e!important;font-size:16px!important;font-weight:500}
:is(.st-key-rpg_prev,.st-key-rpg_next) .stButton button:disabled{background:#fff!important;opacity:1}
:is(.st-key-rpg_prev,.st-key-rpg_next) .stButton button:disabled :is(p,span){color:#cbd5e1!important}
.cp-pgtxt{color:#64748b;font-size:15px;line-height:36px;height:36px;margin:0;text-align:center;font-family:'Inter',sans-serif;white-space:nowrap}
[data-testid=stHorizontalBlock]:has(.cp-pgtxt):not(:has([data-testid=stHorizontalBlock])){padding:0!important;justify-content:flex-end;align-items:center!important;flex-wrap:nowrap;gap:12px}
[data-testid=stHorizontalBlock]:has(.cp-pgtxt):not(:has([data-testid=stHorizontalBlock])) > [data-testid=stColumn]{flex:0 0 auto!important;width:auto!important;min-width:0!important}
[data-testid=stColumn]:has(> div .cp-pgtxt) :is([data-testid=stElementContainer],.element-container,[data-testid=stMarkdown],[data-testid=stMarkdownContainer]){margin:0!important;padding:0!important}
.st-key-tbl{padding-bottom:26px!important}
.st-key-rccard_det,.st-key-rccard_prov{min-height:360px}
.st-key-rccard_client,.st-key-rccard_upd{min-height:380px}
.st-key-rccard_det,.st-key-rccard_client{justify-content:space-between}
:is(.st-key-rccard_upd,.st-key-rccard_prov_form,.st-key-pf_card) [data-testid=stForm]{border:none;padding:0;background:transparent}
:is(.st-key-rccard_upd,.st-key-rccard_prov_form) [data-testid=stWidgetLabel] p{font-size:15px!important;color:#334155;font-weight:500}
:is(.st-key-rccard_upd,.st-key-rccard_prov_form) :is([data-baseweb=input],[data-baseweb=select] > div){border:1px solid #cbd5e1!important;border-radius:8px!important;background:#fff!important;min-height:48px}
:is(.st-key-rccard_upd,.st-key-rccard_prov_form) :is([data-baseweb=input] > div,input){background:#fff!important;font-size:15px!important}
:is(.st-key-rccard_upd,.st-key-rccard_prov_form) hr{margin:12px 0!important;border-color:#e2e8f0}
</style>'''

def fields_grid(items,cols=2):
    for k in range(0,len(items),cols):
        cs=st.columns(cols)
        for c,(label,value) in zip(cs,items[k:k+cols]):
            c.markdown(f'<div class="cp-l">{html.escape(label)}</div><div class="cp-v">{html.escape(str(value if value not in (None,"") else "—"))}</div>',unsafe_allow_html=True)

def load_coordinator(uid,STATES):
    # Load this coordinator's profile, all referrals and all providers from MySQL once per login
    u=query("SELECT u.FirstName,u.LastName,u.Email,r.CountryCode,r.WorkPhone FROM User u JOIN ReferralCoordinator r ON r.ReferralCoordinatorID=u.UserID WHERE u.UserID=%s",(uid,))[0]
    prof=dict(first=u['FirstName'],last=u['LastName'],email=u['Email'],code=u['CountryCode'],phone=u['WorkPhone'])
    providers={p['ProviderID']:dict(name=p['ReferralProviderName'],email=p['Email'],code=p['CountryCode'],phone=p['PhoneNumber'],street=p['Street'],city=p['City'],state=p['State']) for p in query("SELECT * FROM ReferralProvider ORDER BY ReferralProviderName",())}
    records=[]
    for r in query("SELECT r.*,cu.FirstName AS CFirst,cu.LastName AS CLast,cu.Email AS CEmail,c.CountryCode AS CCode,c.PhoneNumber AS CPhone,c.PreferredContactMethod AS CContact,bu.FirstName AS BFirst,bu.LastName AS BLast FROM Referral r JOIN User cu ON cu.UserID=r.ClientID JOIN Client c ON c.ClientID=r.ClientID JOIN User bu ON bu.UserID=r.CreatedBy ORDER BY r.ReferralDate DESC,r.ReferralID DESC",()):
        records.append(dict(id=r['ReferralID'],client=r['CFirst']+' '+r['CLast'],cid=r['ClientID'],provider=r['ProviderID'],type=r['ReferralType'],created=r['ReferralDate'],follow=r['FollowUpDate'],status=r['ReferralStatus'],
                            by=r['BFirst']+' '+r['BLast'],created_at=fmt(r['CreatedAt'])+' · '+r['CreatedAt'].strftime('%I:%M %p').lstrip('0'),email=r['CEmail'],phone=r['CCode']+' '+r['CPhone'],contact=r['CContact'] or '—'))
    return prof,providers,records

def load_demo(STATES):
    init_referrals()
    prof=dict(S.rc_profile)
    providers={i:dict(p,state=STATES.get(p['state'],p['state'])) for i,p in S.rc_providers.items()}
    records=[]
    for r in S.rc_records:
        x=dict(r);x.update(by='Nina Brooks' if r['id']==3042 else 'Not provided',created_at='Oct 22, 2026 · 1:20 PM' if r['id']==3042 else 'Not provided',
                           email='sam.patel@example.com' if r['cid']==1008 else DEFAULT['email'] if r['cid']==1012 else 'Not provided',
                           phone='+1 (555) 010-3340' if r['cid']==1008 else DEFAULT['phone'] if r['cid']==1012 else 'Not provided',
                           contact='Email' if r['cid'] in (1008,1012) else 'Not provided')
        records.append(x)
    return prof,providers,records

def pager(page_key,pages):
    y,z,w=st.columns(3,vertical_alignment='center')
    with y:
        with st.container(key='rpg_prev'):
            if st.button('‹',disabled=S[page_key]<=1):S[page_key]-=1;st.rerun()
    z.markdown(f'<div class="cp-pgtxt">Page {S[page_key]} of {pages}</div>',unsafe_allow_html=True)
    with w:
        with st.container(key='rpg_next'):
            if st.button('›',disabled=S[page_key]>=pages):S[page_key]+=1;st.rerun()


def referral_portal():
    from client_portal import CLIENT_CSS,page_head,table_head,cell,badge,REF_COLORS,STATES,STATE_NAMES
    db=S.get('db_user');uid=db['id'] if db and 'Referral Coordinator' in db.get('roles',[]) else None
    # ---------- Load data once per login ----------
    if S.get('rf_uid','none')!=uid:
        try:prof,providers,records=load_coordinator(uid,STATES) if uid else load_demo(STATES)
        except Exception as e:
            st.error('Could not load referral data from the database: '+str(e));st.stop()
        S.rf_uid=uid;S.rf_prof=prof;S.rf_providers=providers;S.rf_records=records;S.rf_page=1;S.pop('rc_edit',None)
    P=S.rf_prof;providers=S.rf_providers;records=S.rf_records
    def city(p):return p['city']+', '+p['state']
    st.markdown((CLIENT_CSS+RC_CSS).replace('\n',' '),unsafe_allow_html=True)

    # ================= SIDEBAR =================
    with st.sidebar:
        st.markdown(f'<div class="cp-brand"><div class="cp-logo">♡</div><div>Center of Hope<br>Counseling</div></div>'
                    f'<div class="cp-user">{html.escape(P["first"]+" "+P["last"])}<span>Referral Coordinator</span></div>',unsafe_allow_html=True)
        for label,ic in [('Referrals',':material/folder:'),('Referral Providers',':material/domain:'),('My Profile',':material/person:')]:
            active=S.route==label or (label=='Referrals' and S.route=='Referral Details') or (label=='Referral Providers' and S.route=='Edit Provider' and S.get('rc_from')!='Referral Details') or (label=='Referrals' and S.route=='Edit Provider' and S.get('rc_from')=='Referral Details')
            if st.button(label,icon=ic,key='rcnav'+label,use_container_width=True,type='primary' if active else 'secondary'):go(label)
        with st.container(key='sb_bottom'):
            st.divider()
            if st.button('Log Out',icon=':material/logout:',key='rclogout'):
                S.user=None;S.role='Client';S.pop('rf_uid',None);go('Login')
    if S.pop('rc_saved',False):st.success('Changes saved successfully.')
    today=date.today()

    # ================= REFERRALS =================
    if S.route=='Referrals':
        page_head('Referrals','Manage outside-provider referrals and follow-up dates.')
        with st.container(key='pills'):status=filters(['All']+RC_STATUSES,'rc_status')
        a,b=st.columns([3.2,1.3],vertical_alignment='center')
        with a:
            with st.container(key='fpills'):follow=st.radio('Follow-Up',['Follow-Up: All dates','Due Today','Overdue'],horizontal=True,label_visibility='collapsed',key='rc_follow')
        with b:
            with st.container(key='rsearch'):q=st.text_input('Search',placeholder='Search by client or referral ID',label_visibility='collapsed').lower().strip()
        def open_item(r):return r['follow'] and r['status'] not in ('Completed','Declined')
        rows=[r for r in records if (status=='All' or r['status']==status) and (not q or q in (r['client']+' #'+str(r['id'])).lower())
              and (follow=='Follow-Up: All dates' or (open_item(r) and (r['follow']==today if follow=='Due Today' else r['follow']<today)))]
        pages=max(1,-(-len(rows)//PER_PAGE));S.rf_page=min(max(S.get('rf_page',1),1),pages)
        shown=rows[(S.rf_page-1)*PER_PAGE:S.rf_page*PER_PAGE]
        with st.container(key='tbl'):
            widths=[1.7,2.3,1.5,1.3,1.3,1.2,.8]
            table_head(widths,['Referral / Client','Provider','Type','Referral Date','Follow-Up','Status',''])
            for r in shown:
                p=providers.get(r['provider'],dict(name='—',city='—',state=''))
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],f"#{r['id']} · {r['client']}",f"Client #{r['cid']}",bold=True);cell(c[1],p['name'],city(p),bold=True);cell(c[2],r['type']);cell(c[3],fmt(r['created']))
                if r['follow'] and open_item(r) and r['follow']<=today:cell(c[4],fmt(r['follow']),'Due today' if r['follow']==today else 'Overdue',bold=True)
                else:cell(c[4],fmt(r['follow']) if r['follow'] else '—')
                c[5].markdown(badge(r['status'],REF_COLORS),unsafe_allow_html=True)
                if c[6].button('View →',key=f"rfv{r['id']}"):S.rc_selected=r['id'];go('Referral Details')
                st.divider()
            if not shown:st.markdown('<div class="cp-tnote">No referrals found.</div>',unsafe_allow_html=True)
            x,y=st.columns([6,2.1],vertical_alignment='center')
            x.markdown(f'<div class="cp-foot" style="padding:6px 0">Showing {len(shown)} of {len(rows)} referrals</div>',unsafe_allow_html=True)
            with y:pager('rf_page',pages)

    # ================= REFERRAL DETAILS =================
    elif S.route=='Referral Details':
        r=next((x for x in records if x['id']==S.get('rc_selected')),None)
        if not r:go('Referrals')
        p=providers.get(r['provider'],dict(name='—',email='—',code='',phone='—',street='',city='—',state=''))
        page_head(f"Referral #{r['id']}",f"Created {fmt(r['created'])} for {r['client']}")
        a,b=st.columns([4,1.2],vertical_alignment='center')
        a.markdown(badge(r['status'],REF_COLORS),unsafe_allow_html=True)
        with b:
            with st.container(key='rc_back'):
                if st.button('Back to Referrals',icon=':material/arrow_back:'):go('Referrals')
        st.write('')
        # Row 1: Referral Details | Referral Provider
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='rccard_det'):
                st.markdown('<div class="cp-sec">Referral Details</div>',unsafe_allow_html=True)
                fields_grid([('Referral ID','#'+str(r['id'])),('Type',r['type']),('Referral Date',fmt(r['created'])),('Follow-Up Date',fmt(r['follow']) if r['follow'] else '—'),('Created By',r['by']),('Created At',r['created_at'])])
                st.markdown('<div style="height:18px"></div>',unsafe_allow_html=True)
        with b:
            with st.container(key='rccard_prov'):
                st.markdown('<div class="cp-sec">Referral Provider</div>',unsafe_allow_html=True)
                fields_grid([('Provider',p['name'])],cols=1)
                fields_grid([('Email',p['email']),('Phone',(p['code']+' '+p['phone']).strip())])
                fields_grid([('Address',', '.join(filter(None,[p['street'],city(p)])))],cols=1)
                st.write('')
                with st.container(key='rc_viewprov'):
                    if st.button('View Provider'):S.rc_edit=r['provider'];S.rc_from='Referral Details';go('Edit Provider')
                st.markdown('<div style="height:8px"></div>',unsafe_allow_html=True)
        # Row 2: Client Information | Update Referral
        a,b=st.columns(2,gap='medium')
        with a:
            with st.container(key='rccard_client'):
                st.markdown('<div class="cp-sec">Client Information</div>',unsafe_allow_html=True)
                fields_grid([('Name',r['client']),('Client ID','#'+str(r['cid']))])
                fields_grid([('Email',r['email'])],cols=1)
                fields_grid([('Phone',r['phone']),('Preferred Contact',r['contact'])])
                st.markdown('<div style="height:18px"></div>',unsafe_allow_html=True)
        with b:
            with st.container(key='rccard_upd'):
                st.markdown('<div class="cp-sec">Update Referral</div>',unsafe_allow_html=True)
                with st.form('rc_update'+str(r['id'])):
                    new_status=st.selectbox('Status *',RC_STATUSES,index=RC_STATUSES.index(r['status']) if r['status'] in RC_STATUSES else 0)
                    new_follow=st.date_input('Follow-Up Date',r['follow'],format='MM/DD/YYYY')
                    st.divider()
                    x,y,z=st.columns([2.2,1,1.6],vertical_alignment='center')
                    x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                    with y:
                        with st.container(key='rc_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                    with z:
                        with st.container(key='rc_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
                if cancel:go('Referrals')
                if save:
                    if new_follow and new_follow<r['created']:st.error('Follow-up date cannot be before the referral date.')
                    else:
                        if uid:
                            try:execute("UPDATE Referral SET ReferralStatus=%s,FollowUpDate=%s WHERE ReferralID=%s",(new_status,new_follow,r['id']))
                            except Exception as ex:st.error('Could not save the referral: '+str(ex));st.stop()
                        r.update(status=new_status,follow=new_follow);S.rc_saved=True;st.rerun()
                st.markdown('<div style="height:8px"></div>',unsafe_allow_html=True)

    # ================= REFERRAL PROVIDERS =================
    elif S.route=='Referral Providers':
        page_head('Referral Providers','Maintain contact and address information for outside providers.')
        a,_,b=st.columns([1.6,3,1.1],vertical_alignment='center')
        with a:
            with st.container(key='psearch'):q=st.text_input('Search providers',placeholder='Search providers',label_visibility='collapsed').lower().strip()
        with b:
            with st.container(key='rc_add'):
                if st.button('Add Provider',icon=':material/add:'):S.rc_edit=0;go('Edit Provider')
        hits=[(i,p) for i,p in providers.items() if q in ' '.join(str(v) for v in p.values()).lower()]
        S.pop('rc_edit',None);S.pop('rc_from',None)
        with st.container(key='tbl'):
            widths=[2.6,2.2,1.6,1.8,.8]
            table_head(widths,['Provider','Email','Phone','City / State',''])
            for i,p in hits:
                c=st.columns(widths,vertical_alignment='center')
                cell(c[0],p['name']);cell(c[1],p['email']);cell(c[2],(p['code']+' '+p['phone']).strip());cell(c[3],city(p))
                if c[4].button('Edit',key=f'rpe{i}'):S.rc_edit=i;go('Edit Provider')
                st.divider()
            if not hits:st.markdown('<div class="cp-tnote">No providers found.</div>',unsafe_allow_html=True)
            note=''
            x,y=st.columns([6,2.1],vertical_alignment='center')
            x.markdown(f'<div class="cp-foot" style="padding:6px 0">Showing {len(hits)} of {len(providers)} referral providers{html.escape(note)}</div>',unsafe_allow_html=True)
            S.rp_page=1
            with y:pager('rp_page',1)

    # ================= ADD / EDIT PROVIDER (separate page) =================
    elif S.route=='Edit Provider':
        if 'rc_edit' not in S:go('Referral Providers')
        back=S.get('rc_from','Referral Providers')
        i=S.rc_edit;p=providers.get(i,dict(name='',email='',code='+1',phone='',street='',city='',state='MI'))
        page_head('Edit Provider' if i else 'Add Provider','Update this provider’s contact and address information.' if i else 'Add an outside provider that clients can be referred to.')
        with st.container(key='redit_back_prov'):
            if st.button('← Back to '+back):S.pop('rc_edit',None);S.pop('rc_from',None);go(back)
        with st.container(key='rccard_prov_form'):
            st.markdown(f'<div class="cp-sec">{"Edit Provider · "+html.escape(p["name"]) if i else "Add Provider"}</div>',unsafe_allow_html=True)
            with st.form('rc_provider'+str(i)):
                codes=PHONE_CODES;state_names=ALL_STATES;sname=p['state'] if p['state'] in ALL_STATES else STATES.get(p['state'])
                a,b=st.columns(2)
                name=a.text_input('Provider Name *',p['name'])
                email=b.text_input('Email *',p['email'])
                a,b=st.columns(2)
                code=a.selectbox('Country Code *',codes,index=codes.index(p['code']) if p['code'] in codes else 0)
                phone=b.text_input('Phone Number *',p['phone'])
                a,b,c=st.columns(3)
                street=a.text_input('Street *',p['street'])
                cityval=b.text_input('City *',p['city'])
                state_name=c.selectbox('State / Province *',state_names,index=state_names.index(sname) if sname in state_names else None,placeholder='Select state')
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='rp_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='rp_save'):save=st.form_submit_button('Save Provider',use_container_width=True)
            if cancel:S.pop('rc_edit',None);S.pop('rc_from',None);go(back)
            if save:
                if not all(v.strip() for v in [name,email,phone,street,cityval]) or not state_name or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email.strip()) or len(re.sub(r'\D','',phone))<10:
                    st.error('Complete all required fields with valid contact information.')
                else:
                    key=i or max(providers,default=0)+1
                    if uid:
                        vals=(name.strip(),email.strip(),code,phone.strip(),street.strip(),cityval.strip(),state_name)
                        try:
                            if i:execute("UPDATE ReferralProvider SET ReferralProviderName=%s,Email=%s,CountryCode=%s,PhoneNumber=%s,Street=%s,City=%s,State=%s WHERE ProviderID=%s",vals+(i,))
                            else:key=execute("INSERT INTO ReferralProvider (ReferralProviderName,Email,CountryCode,PhoneNumber,Street,City,State) VALUES (%s,%s,%s,%s,%s,%s,%s)",vals)
                        except Exception as ex:st.error('Could not save the provider: '+str(ex));st.stop()
                    providers[key]=dict(name=name.strip(),email=email.strip(),code=code,phone=phone.strip(),street=street.strip(),city=cityval.strip(),state=state_name)
                    S.pop('rc_edit',None);S.pop('rc_from',None);S.rc_saved=True;go(back)

    # ================= MY PROFILE =================
    elif S.route=='My Profile':
        page_head('My Profile','Manage your account and contact details.')
        codes=PHONE_CODES
        with st.container(key='pf_card'):
            with st.form('rc_profile_form'):
                st.markdown('<div class="cp-sec">Account Information</div>',unsafe_allow_html=True)
                a,b,c=st.columns(3)
                first=a.text_input('First Name *',P['first'])
                last=b.text_input('Last Name *',P['last'])
                c.text_input('Email *',P['email'],disabled=True)
                st.divider()
                st.markdown('<div class="cp-sec">Work Contact</div>',unsafe_allow_html=True)
                a,b=st.columns(2)
                code=a.selectbox('Country Code *',codes,index=codes.index(P['code']) if P.get('code') in codes else 0)
                phone=b.text_input('Work Phone *',P.get('phone',''))
                st.divider()
                x,y,z=st.columns([4,.9,1.3],vertical_alignment='center')
                x.markdown('<div class="cp-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='rf_cancel'):cancel=st.form_submit_button('Cancel',use_container_width=True)
                with z:
                    with st.container(key='rf_save'):save=st.form_submit_button('Save Changes',use_container_width=True)
            if cancel:go('Referrals')
            if save:
                if not first.strip() or not last.strip() or len(re.sub(r'\D','',phone))<10:st.error('Complete all required fields.')
                else:
                    if uid:
                        try:
                            with transaction() as cur:
                                cur.execute("UPDATE User SET FirstName=%s,LastName=%s WHERE UserID=%s",(first.strip(),last.strip(),uid))
                                cur.execute("UPDATE ReferralCoordinator SET CountryCode=%s,WorkPhone=%s WHERE ReferralCoordinatorID=%s",(code,phone.strip(),uid))
                            S.db_user['name']=first.strip()+' '+last.strip()
                        except Exception as ex:st.error('Could not save your profile: '+str(ex));st.stop()
                    P.update(first=first.strip(),last=last.strip(),code=code,phone=phone.strip());S.rc_saved=True;st.rerun()
    st.stop()