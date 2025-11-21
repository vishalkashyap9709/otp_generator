import random 

def generate_otp(len=6):
    if len <=0:
        raise ValueError("otp length must be positive")
    otp =''.join([str(random.randint(0,9))for _ in range(len)])
    return otp

otp = generate_otp()
print(otp,"is OTP for Aadhar (XX8126)(valid for 10 mins)at DIT Bihar. Use Aadhar Lock/Unlock service to secure Aadhar Auth. visit uidai.gov.in -UIDAI")