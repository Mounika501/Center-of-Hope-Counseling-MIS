import os, sys
from streamlit.web import cli as stcli

base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, base)

if __name__ == '__main__':
    app = os.path.join(base, 'center_of_hope', 'app.py')
    sys.argv = ['streamlit', 'run', app, '--global.developmentMode=false']
    sys.exit(stcli.main())