import pandas as pd
import pywhatkit as kit
import time
import random

# CONFIGURATION

CONTACT_FILE = "customer.csv"
BASE_MESSAGE = """ 🎉 হ্যালো {name} 🎉
আপনার জন্য থাকছে বিশেষ উপহার! 😍
পরবর্তী অর্ডারে পাচ্ছেন ২০% ডিসকাউন্ট! 💥

Maevan-এর প্রিমিয়াম ব্রেসলেট ও পেনডেন্ট কালেকশন দিয়ে আপনার স্টাইলকে দিন একদম নতুন লুক ✨

🛍️ এখনই দেখে নিন 👉 https://www.facebook.com/meavenofficial
                  👉 https://www.instagram.com/meavenofficial

🔥 অফার সীমিত সময়ের জন্য, মিস করবেন না!
"""



# LOAD CUSTOMER DATA

if CONTACT_FILE.endswith('.csv'):

    data = pd.read_csv(CONTACT_FILE)
else:
    data = pd.read_excel(CONTACT_FILE)

data['Phone'] = data['Phone'].astype(str).str.strip()
if 'Name' not in data.columns:
    data['Name'] = 'Customer'


# SEND MESSAGES

print("\n🚀 Sending personalized messages using pywhatkit...\n")

for _, row in data.iterrows():
    name = str(row.get('Name', 'Customer')).strip()
    phone = str(row['Phone']).strip()

    if not phone or phone.lower() == 'nan':
        print(f"⚠️ Skipping invalid number for {name}")
        continue

    # Format phone
    if not phone.startswith('+'):
        if phone.startswith('0'):
            phone = '+88' + phone[1:]
        elif phone.startswith('880'):
            phone = '+' + phone
        else:
            phone = '+88' + phone

    personalized_message = BASE_MESSAGE.format(name=name if name else "there")

    try:
        # Send instantly (requires WhatsApp Web logged in)
        kit.sendwhatmsg_instantly(phone, personalized_message, wait_time=10, tab_close=True)
        print(f"✅ Message sent to {name} ({phone})")
        time.sleep(random.uniform(5, 8))

    except Exception as e:
        print(f"❌ Failed for {name} ({phone}): {e}")
        continue

print("\n🎯 All messages attempted!")


