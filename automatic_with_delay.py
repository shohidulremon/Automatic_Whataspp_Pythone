import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from tqdm import tqdm
import time
import random
from webdriver_manager.chrome import ChromeDriverManager
import os

# ===============================
# CONFIGURATION
# ===============================
CONTACT_FILE = "customer.csv"  # or 'customer.xlsx'
BASE_MESSAGE = """🎉 Hi {name}! 🎉
We’re excited to offer you up to 20% off on our latest gadgets at ON TREND SHOP!
🛍️ Visit now: https://meaven.com 
🔥 Hurry, offer valid for a limited time!
"""

# ===============================
# LOAD CUSTOMER DATA
# ===============================
if CONTACT_FILE.endswith('.csv'):
    data = pd.read_csv(CONTACT_FILE)
else:
    data = pd.read_excel(CONTACT_FILE)

data['Phone'] = data['Phone'].astype(str).str.strip()
if 'Name' not in data.columns:
    data['Name'] = 'Customer'

# ===============================
# SETUP CHROME
# ===============================
profile_path = os.path.join(os.getcwd(), "User_Data2")
options = Options()
options.add_argument("--start-maximized")
options.add_argument(f"--user-data-dir={profile_path}")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--disable-extensions")
options.add_experimental_option("detach", True)

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://web.whatsapp.com")

print("\n📱 Please scan the QR code if not logged in...")
WebDriverWait(driver, 60).until(
    EC.presence_of_element_located((By.XPATH, "//div[@title='Search input textbox']"))
)
print("✅ WhatsApp logged in!")

# ===============================
# SEND MESSAGES
# ===============================
print("\n🚀 Sending personalized messages...\n")

for _, row in tqdm(data.iterrows(), total=len(data), desc="Progress", ncols=80):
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

    # Personalized message
    personalized_message = BASE_MESSAGE.format(name=name if name else "there")

    try:
        # Open chat using phone number
        driver.get(f"https://web.whatsapp.com/send?phone={phone}")
        # Wait for chat input box
        msg_box = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[@contenteditable='true' and @data-tab='10']")
            )
        )

        # Clear box, type message, send Enter
        for line in personalized_message.split("\n"):
            msg_box.send_keys(line)
            msg_box.send_keys(Keys.SHIFT + Keys.ENTER)
        msg_box.send_keys(Keys.ENTER)

        print(f"✅ Message sent to {name} ({phone})")
        time.sleep(random.uniform(5, 10))

    except Exception as e:
        print(f"❌ Failed for {name} ({phone}): {e}")
        continue

print("\n🎯 All personalized messages attempted!")
driver.quit()
