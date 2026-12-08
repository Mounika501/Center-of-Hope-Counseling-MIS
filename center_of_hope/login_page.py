# Login and Create Account pages (connected to MySQL through auth.py)
from common import *

def show_login():
        st.markdown('<style>[data-testid=stSidebar], [data-testid=stSidebarCollapsedControl]{display:none}</style>',unsafe_allow_html=True)
        if S.route=='Register':
            # ---------- Create Account page design (matches the Figma design) ----------
            STATES={'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY','Outside the United States':'OT'}
            CODES=sorted(v for v in STATES.values() if v!='OT')
            st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
.block-container{max-width:1320px!important;padding-top:1.6rem!important}
:is(.rg-brand,.rg-title,.rg-section,.rg-req), .st-key-reg_card :is(p,label,input), .st-key-login_link p{font-family:'Inter',sans-serif!important}
.rg-brand{display:flex;align-items:center;gap:12px;color:#0f766e;font-size:16px;font-weight:600}
.rg-logo{background:#0f766e;color:#fff;width:40px;height:40px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:22px}
.st-key-login_link{align-items:flex-end}
.st-key-login_link button{background:transparent!important;border:none!important;box-shadow:none!important}
.st-key-login_link button p{font-size:15px!important;color:#64748b}
.st-key-login_link button strong{color:#0f766e;font-weight:600}
.rg-title{color:#0f766e;font-size:34px;font-weight:700;margin:10px 0 18px}
.st-key-reg_card{background:#fff;border-radius:16px;padding:26px 32px 22px;box-shadow:0 6px 24px rgba(15,23,42,0.06)}
.rg-section{color:#0f766e;font-size:19px;font-weight:600;margin:4px 0 2px}
.st-key-reg_card [data-testid=stWidgetLabel] p{font-size:15px;color:#334155;font-weight:500}
.st-key-reg_card [data-baseweb=input],.st-key-reg_card [data-baseweb=select] > div{min-height:50px;border:1px solid #cbd5e1!important;border-radius:8px!important;background:#fff!important}
.st-key-reg_card [data-baseweb=input] > div{background:#fff!important}
.st-key-reg_card input{font-size:15px!important;color:#334155!important}
.st-key-reg_card hr{margin:8px 0;border-color:#e2e8f0}
.rg-req{color:#64748b;font-size:15px}
.rg-err{color:#dc2626;font-size:14px;font-weight:500;margin:-10px 0 4px;font-family:'Inter',sans-serif}
.st-key-reg_btn{align-items:flex-end}
.st-key-reg_btn button{height:50px;padding:0 24px;border-radius:10px!important;background:#0f766e!important;border:none!important}
.st-key-reg_btn button p{font-size:17px!important;font-weight:600;color:#fff}
</style>''',unsafe_allow_html=True)
            a,b=st.columns([3,2],vertical_alignment='center')
            a.markdown('<div class="rg-brand"><div class="rg-logo">♡</div>Center of Hope Counseling</div>',unsafe_allow_html=True)
            with b:
                with st.container(key='login_link'):
                    if st.button('Already have an account? **Log In**'):S.pop('reg_tried',None);go('Login')
            st.markdown('<div class="rg-title">Create Your Account</div>',unsafe_allow_html=True)
            # ---------- Live checks: each field is checked as soon as you finish typing in it ----------
            # Format errors show right away; "required" errors show after you click Create Account.
            tried=S.get('reg_tried',False);E={}
            NAME=r"[A-Za-z]+([ '\-][A-Za-z]+)*"
            def show(col,k,msg):
                if msg:E[k]=msg;col.markdown(f'<div class="rg-err">{html.escape(msg)}</div>',unsafe_allow_html=True)
            def need(v,msg):return msg if tried and not v else None
            with st.container(key='reg_card'):
                st.markdown('<div class="rg-section">Account Information</div>',unsafe_allow_html=True)
                x,y,z=st.columns(3)
                first=x.text_input('First Name *',placeholder='Enter first name',key='rg_first').strip()
                show(x,'first','First name can only contain letters.' if first and not re.fullmatch(NAME,first) else need(first,'First name is required.'))
                last=y.text_input('Last Name *',placeholder='Enter last name',key='rg_last').strip()
                show(y,'last','Last name can only contain letters.' if last and not re.fullmatch(NAME,last) else need(last,'Last name is required.'))
                email=z.text_input('Email *',placeholder='name@example.com',key='rg_email').strip().lower()
                email_err=S.get('rg_email_taken') if S.get('rg_email_taken_for')==email else None
                show(z,'email','Enter a valid email address (for example name@example.com).' if email and not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email) else email_err or need(email,'Email is required.'))
                x,y=st.columns(2)
                pw=x.text_input('Password *',type='password',placeholder='Create a password',key='rg_pw')
                show(x,'pw','Password must be at least 8 characters.' if pw and len(pw)<8 else need(pw,'Password is required.'))
                confirm=y.text_input('Confirm Password *',type='password',placeholder='Re-enter password',key='rg_confirm')
                show(y,'confirm','Passwords do not match.' if confirm and pw and confirm!=pw else need(confirm,'Please re-enter your password.'))
                st.divider()
                st.markdown('<div class="rg-section">Personal Information</div>',unsafe_allow_html=True)
                x,y=st.columns(2)
                dob=x.date_input('Date of Birth *',value=None,min_value=date(1900,1,1),max_value=date.today(),format='MM/DD/YYYY',key='rg_dob')
                show(x,'dob',need(dob,'Date of birth is required.'))
                gender=y.selectbox('Gender *',['Female','Male','Non-binary','Prefer not to say'],index=None,placeholder='Select gender',key='rg_gender')
                show(y,'gender',need(gender,'Gender is required.'))
                address=st.text_input('Street Address *',placeholder='Street address, apartment or unit',key='rg_address').strip()
                show(st,'address',need(address,'Street address is required.'))
                x,y,z=st.columns(3)
                city=x.text_input('City *',placeholder='Enter city',key='rg_city').strip()
                show(x,'city','City can only contain letters.' if city and not re.fullmatch(NAME,city) else need(city,'City is required.'))
                cty=S.get('rg_country','USA')
                state=y.selectbox('State / Province *',ALL_STATES,index=None,placeholder='Select state',key='rg_state')
                show(y,'state',state_error(cty,state) if state else need(state,'State / Province is required.'))
                zipc=z.text_input('ZIP / Postal Code *',placeholder='00000' if cty=='USA' else 'A1A 1A1',max_chars=10,key='rg_zip').strip()
                other='Canada' if cty=='USA' else 'USA'
                show(z,'zip',(f'This is a {other} code. Change Country to {other} below.' if postal_ok(other,zipc) else 'Enter a valid 5-digit ZIP code.' if cty=='USA' else 'Enter a valid postal code, for example K1A 0B1.') if zipc and not postal_ok(cty,zipc) else need(zipc,'ZIP / Postal code is required.'))
                x,y,z=st.columns(3)
                country=x.selectbox('Country *',COUNTRIES,index=0,key='rg_country')
                phone=y.text_input('Phone Number *',placeholder='(555) 000-0000',max_chars=14,key='rg_phone').strip()
                show(y,'phone','Enter a 10-digit phone number (for example 989-555-0142).' if phone and (not re.fullmatch(r'[\d\s()\-.]+',phone) or len(re.sub(r'\D','',phone))!=10) else need(phone,'Phone number is required.'))
                contact=z.selectbox('Preferred Contact Method',['Email','Phone','Text'],key='rg_contact')
                st.divider()
                x,y=st.columns([3,1.4],vertical_alignment='center')
                x.markdown('<div class="rg-req">* Required fields</div>',unsafe_allow_html=True)
                with y:
                    with st.container(key='reg_btn'):
                        submit=st.button('Create Account & Continue →',type='primary')
            # Red border on every field that has an error
            if E:st.markdown('<style>'+''.join(f'.st-key-rg_{k} :is([data-baseweb=input],[data-baseweb=select] > div){{border-color:#dc2626!important}}' for k in E)+'</style>',unsafe_allow_html=True)
            if submit:
                missing=not all([first,last,email,pw,confirm,dob,gender,address,city,state,zipc,phone])
                if E or missing:
                    S.reg_tried=True;st.rerun()
                # Save the new client to the MySQL User and Client tables (auth.py)
                c=dict(first=first,last=last,email=email,password=pw,dob=dob,gender=gender,street=address,city=city,state=state,zip=zipc.upper(),country=country,country_code='+1',phone=phone,contact=contact)
                user,error=register_client(c)
                if error:
                    if 'email' in error.lower():S.rg_email_taken=error;S.rg_email_taken_for=email;st.rerun()
                    st.error(error)
                else:
                    S.pop('reg_tried',None)
                    for k in list(S.keys()):
                        if str(k).startswith('rg_'):del S[k]
                    S.registered=True;go('Login')
        else:
            # ---------- Login page design (matches the Figma design) ----------
            st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
.block-container{max-width:1120px!important;padding-top:3.5rem!important}
.st-key-login_card{background:#ffffff;border-radius:18px;padding:48px 50px 40px;box-shadow:0 6px 28px rgba(15,23,42,0.07)}
.st-key-login_card :is(p,label,input,.lg-brand,.lg-title,.lg-sub,.lg-forgot){font-family:'Inter',sans-serif!important}
.lg-brand{display:flex;align-items:center;justify-content:center;gap:14px;color:#0f766e;font-size:18px;font-weight:600}
.lg-logo{background:#0f766e;color:#fff;width:50px;height:50px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:28px}
.lg-title{text-align:center;color:#0f766e;font-size:30px;font-weight:700;margin:26px 0 14px}
.lg-sub{text-align:center;color:#64748b;font-size:17px;margin-bottom:22px}
.st-key-login_card [data-testid=stForm]{border:none;padding:0;background:transparent}
.st-key-login_card [data-testid=stWidgetLabel] p{font-size:17px;color:#334155;font-weight:500}
.st-key-login_card [data-baseweb=input]{min-height:60px;border:1px solid #cbd5e1!important;border-radius:9px!important;background:#fff!important}
.st-key-login_card [data-baseweb=input] > div{background:#fff!important}
.st-key-login_card input{font-size:17px!important;color:#334155!important;padding-left:8px!important}
.st-key-login_card [data-testid=stCheckbox] p{font-size:17px;color:#334155}
.lg-forgot{text-align:right;color:#0f766e;font-size:17px;font-weight:600;cursor:pointer}
.st-key-login_btn button{height:60px;border-radius:12px!important;background:#0f766e!important;border:none!important}
.st-key-login_btn button p{font-size:19px!important;font-weight:600;color:#fff}
.st-key-register_link{align-items:center}
.st-key-register_link button{background:transparent!important;border:none!important;box-shadow:none!important}
.st-key-register_link button p{font-size:17px!important;color:#64748b}
.st-key-register_link button strong{color:#0f766e;font-weight:600}
</style>''',unsafe_allow_html=True)
            with st.container(key='login_card'):
                st.markdown('<div class="lg-brand"><div class="lg-logo">♡</div>Center of Hope Counseling</div>'
                            '<div class="lg-title">Sign in to Center of Hope Counseling</div>'
                            '<div class="lg-sub">Enter your email and password to access your account.</div>',unsafe_allow_html=True)
                if S.pop('registered',False):st.success('Account created. Please log in.')
                with st.form('login'):
                    email=st.text_input('Email',placeholder='name@example.com')
                    pw=st.text_input('Password',type='password',placeholder='Enter your password')
                    a,b=st.columns(2,vertical_alignment='center')
                    a.checkbox('Remember me')
                    b.markdown('<div class="lg-forgot" title="Password reset is not configured in this prototype.">Forgot password?</div>',unsafe_allow_html=True)
                    with st.container(key='login_btn'):
                        submit=st.form_submit_button('Log In',type='primary',use_container_width=True)
                if submit:
                    # Check the email and password against the MySQL User table (auth.py)
                    user,error=db_login(email,pw)
                    if error:st.error(error)
                    else:
                        e=email.strip().lower();role=user['roles'][0]
                        S.user=e;S.role=role;S.db_user=user
                        if role=='Client':
                            S.accounts[e]=load_client_account(user['id']);S.draft={};S.step=0;go('My Requests')
                        elif role=='Administrator':go('User Management')
                        elif role=='Intake Staff':go('Request Queue')
                        elif role=='Referral Coordinator':go('Referrals')
                        else:go('My Appointments')
                with st.container(key='register_link'):
                    if st.button('New client? **Create an Account**'):S.pop('reg_tried',None);go('Register')
        st.stop()