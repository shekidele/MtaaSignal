import re
RULES={"guaranteed_returns":r"guaranteed|risk[- ]?free|100% profit|no loss","urgency_pressure":r"act now|limited time|last chance|send today","credential_or_payment_pressure":r"share.*(password|otp|seed phrase)|pay.*unlock|withdrawal fee","unverifiable_authority":r"insider tip|secret strategy|official agent"}
def scan_claim(claim:str)->dict:
    flags=[k for k,p in RULES.items() if re.search(p,claim.lower())]
    return {"agent":"Fraud Sentinel","risk_level":"review" if flags else "no_pattern_detected","flags":flags,"message":"Warning patterns found; independently verify and never share passwords or OTPs." if flags else "No listed wording pattern detected. This does not prove legitimacy."}
