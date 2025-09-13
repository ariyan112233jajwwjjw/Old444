import random
import requests
import sys
import time
import datetime
from datetime import datetime, date
import os
from q import ThreadPoolExecutor as ThreadPool
import getpass


akash="""


 ===================================================================
 DECODE BY : ARIU
 FACEBOOK : SAriyan mall
 GITHUB : ELITE_Ariyan Vau
 ===================================================================
"""

print(akash);time.sleep(4)


sys.stdout.write('\x1b]2; 𓆩🀪💚【ARIYAN ᭄】㊝𓆪 🔥 \x07')

def request_storage_permission():
    try:
        open('/sdcard/@MDARIYAN', 'w').write(' ')
    except Exception as e:
        print(e)
        print('\x1b[1;93m Allow Termux Permissions! And Run Again ')
        os.system('termux-setup-storage')

directories = ['/sdcard/ALAMGIR', '/sdcard/Md-ALAMGIR', '/sdcard/ALAMGIR/Md-ALAMGIR']
for folder_path in directories:
    try:
        os.makedirs(folder_path, exist_ok=True)
    except Exception as e:
        print(f'An error occurred while creating {folder_path}: {e}')

try:
    prox = requests.get('https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks4&timeout=100000&country=all&ssl=all&anonymity=all').text
    open('/sdcard/.proxy.txt', 'w').write(prox)
except Exception as e:
    print('')
    prox = open('/sdcard/.proxy.txt', 'r').read().splitlines()

successfull = []
G = '\x1b[1;92m'
W = '\x1b[0;97m'
Y = '\x1b[1;93m'
B = '\x1b[1;90m'
x = f'{G}➤{W}➤'
xy1 = f'{G}•{W}•'
xy = f'{G}━{W}➤'
ALAMGIR = f'{B}[{G}━{W}]'
op1 = f'{W}|{G}1{W}|'
op2 = f'{W}|{G}2{W}|'
op0 = f'{W}|{G}0{W}|'
ch = f'{W}|{G}?{W}|'

def line():
    print(f"{W}───────────────────────────────────────────────")

_month_ = {
    '1': 'January', '2': 'February', '3': 'March', '4': 'April',
    '5': 'May', '6': 'June', '7': 'July', '8': 'August',
    '9': 'September', '10': 'October', '11': 'November', '12': 'December'
}
date = datetime.now().day
month = _month_[str(datetime.now().month)]
year = datetime.now().year
date_and_year = f"{str(date)}\x1b[1;90m-\x1b[1;92m{str(month)}\x1b[1;90m-\x1b[1;92m{str(year)}"

def Banner():
    if 'Linux' in sys.platform.capitalize():
        os.system('clear')
    else:
        os.system('cls')
      ___  ______ _______   _____   _   _  
 / _ \ | ___ \_   _\ \ / / _ \ | \ | | 
/ /_\ \| |_/ / | |  \ V / /_\ \|  \| | 
|  _  ||    /  | |   \ /|  _  || . ` | 
| | | || |\ \ _| |_  | || | | || |\  | 
\_| |_/\_| \_|\___/  \_/\_| |_/\_| \_/ 
                                       
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n   \x1b[1;91m[\x1b[1;35m≋\x1b[1;91m] \x1b[1;92mDEVELOPER \x1b[1;91m :   \x1b[1;92mCYBER-SAMEER\n   \x1b[1;91m[\x1b[1;35m≋\x1b[1;91m] \x1b[1;92mFACEBOOK \x1b[1;91m  :   \x1b[1;92mSAMEER\n   \x1b[1;91m[\x1b[1;35m≋\x1b[1;91m] \x1b[1;92mTOOL TYPE \x1b[1;91m :   \x1b[1;92mFREE\n   \x1b[1;91m[\x1b[1;35m≋\x1b[1;91m] \x1b[1;92mVERSION \x1b[1;91m   :   \x1b[1;92m12.8\n   \x1b[38;5;46m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n'        

attemps = 0
while attemps < 12345677901:
    username = input(' \x1b[0;92mEnter Username: ')
    password = input(' \x1b[0;93mEnter Password: ')
    if username == 'SAMEER' and password == 'KING':
        print(' \x1b[0;92mYou Have Successfully Logged in.')
        break
    else:
        print(' Incorrect Pass Please Trying ')
        attemps += 1
os.system('clear')

def creationyear(uid):
    if len(uid) == 15:
        if uid[:10] in ('1000000000',): Md_dgk = '2009'
        elif uid[:9] in ('100000000',): Md_dgk = '2009'
        elif uid[:8] in ('10000000',): Md_dgk = '2009'
        elif uid[:7] in ('1000000', '1000001', '1000002', '1000003', '1000004', '1000005'): Md_dgk = '2009'
        elif uid[:7] in ('1000006', '1000007', '1000008', '1000009'): Md_dgk = '2010'
        elif uid[:6] in ('100001',): Md_dgk = '2010'
        elif uid[:6] in ('100002', '100003'): Md_dgk = '2011'
        elif uid[:6] in ('100004',): Md_dgk = '2012'
        elif uid[:6] in ('100005', '100006'): Md_dgk = '2013'
        elif uid[:6] in ('100007', '100008'): Md_dgk = '2014'
        elif uid[:6] in ('100009',): Md_dgk = '2015'
        elif uid[:5] in ('10001',): Md_dgk = '2016'
        elif uid[:5] in ('10002',): Md_dgk = '2017'
        elif uid[:5] in ('10003',): Md_dgk = '2018'
        elif uid[:5] in ('10004',): Md_dgk = '2019'
        elif uid[:5] in ('10005',): Md_dgk = '2020'
        elif uid[:5] in ('10006',): Md_dgk = '2021'
        elif uid[:5] in ('10009',): Md_dgk = '2023'
        elif uid[:5] in ('10007', '10008'): Md_dgk = '2022'
        else: Md_dgk = ''
    elif len(uid) in (9, 10): Md_dgk = '2008'
    elif len(uid) == 8: Md_dgk = '2007'
    elif len(uid) == 7: Md_dgk = '2006'
    elif len(uid) == 14 and uid[:2] in ('61',): Md_dgk = '2024'
    else: Md_dgk = ''
    return Md_dgk

import random

# Latest Chrome Windows
def ua_windows():
    rr = random.randint
    return f"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{rr(120, 127)}.0.{rr(6000, 7200)}.{rr(40, 150)} Safari/537.36"

# Latest Ch
