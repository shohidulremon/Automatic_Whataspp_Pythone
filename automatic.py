import pandas as pd
import pywhatkit as kit
import time

# Load data
data = pd.read_csv('customer.csv')

# Force all phone numbers to string type
data['Phone'] = data['Phone'].astype(str)

message = """🎉 Special Offer from REMON 🎉
Get up to 20% off on our latest MALs!
Visit: https://google.com
"""

for index, row in data.iterrows():
    try:
        name = str(row.get('Name', 'Customer')).strip()
        phone = str(row['Phone']).strip()

        # Skip empty or invalid phones
        if not phone or phone.lower() == 'nan':
            print(f"⚠️ Skipping invalid number for {name}")
            continue

        # Ensure proper country code format
        if not phone.startswith('+'):
            if phone.startswith('0'):
                phone = '+88' + phone[1:]       # 017... → +88017...
            elif phone.startswith('880'):
                phone = '+' + phone              # 8801... → +8801...
            else:
                phone = '+88' + phone            # others → +88...

        # Send WhatsApp message
        kit.sendwhatmsg_instantly(phone_no=phone, message=message, tab_close=True)
        print(f"✅ Message sent to {name} ({phone})")
        time.sleep(5)

    except Exception as e:
        print(f"❌ Failed for {name} ({phone}): {e}")
