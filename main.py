import pywhatkit

# 1. Ensure you are logged into WhatsApp Web in your default browser first!
phone_number = '+2348026668201'
message = 'System check from Mysterious Global Tech'

print("Preparing to send message...")

# sendwhatmsg_instantly(phone_no, message, wait_time, tab_close)
# wait_time=15 gives the browser 15 seconds to load WhatsApp Web before typing
pywhatkit.sendwhatmsg_instantly(phone_number, message, 15, True)

print("Task Submitted.")