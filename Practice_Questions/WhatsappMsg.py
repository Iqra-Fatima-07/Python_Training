import pywhatkit as kit 
phone_no = input("Enter the phone number with country code: ")
message = input("Enter the message you want to send: ")
kit.sendwhatmsg(phone_no, message, 0, 0)