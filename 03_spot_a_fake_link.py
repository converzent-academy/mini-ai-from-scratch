# 03 - Spot a fake link
#
# What it shows: how to read a web address the way a defender does.
# The real site is the END of the host name, not the start.
# All names here are made up (.example and .test are reserved endings).
#
# Expected output:
#   OK     sunrisetravel.example
#   OK     mail.sunrisetravel.example
#   CHECK  sunrisetravel.example.pay-secure.test
#   CHECK  sunrisetrave1.example
#   CHECK  203.0.113.9
#
# Try this: add a link of your own that is built to fool the check.
#
# Explained step by step in:
# https://converzent.com/academy/blog/how-to-spot-a-phishing-email/

from urllib.parse import urlparse

trusted = "sunrisetravel.example"

links = [
    "https://sunrisetravel.example/invoice",
    "https://mail.sunrisetravel.example/inbox",
    "https://sunrisetravel.example.pay-secure.test/login",
    "https://sunrisetrave1.example/login",
    "http://203.0.113.9/sunrisetravel",
]

for link in links:
    host = urlparse(link).hostname
    if host == trusted or host.endswith("." + trusted):
        print("OK    ", host)
    else:
        print("CHECK ", host)
