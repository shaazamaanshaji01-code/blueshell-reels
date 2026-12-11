"""The three topics the account runs, each as if it were its own account (own banks, stock, keywords, captions).
co  = company registration   (bank/*.py,      since 1 Nov 2026)
gst = GST registration       (bank/gst/*.py,  from 20 Nov 2026)
inv = investor agreements    (bank/inv/*.py,  from 20 Nov 2026; clients are founders raising money AND people investing)
The worker (worker/src/index.js TOPICS) holds the posting stages; keep the keyword lists here and there in step.
sui = Startup India (DPIIT) recognition (bank/sui/*.py, from 20 Nov 2026)
sk  = Kerala Startup Mission Unique ID / KSUM schemes (bank/sk/*.py, from 20 Nov 2026)
Ids must be unique across all topics: gst ids start with "g", inv "v", sui "u", sk "m" (e.g. gd001, vc001, uk001, mt001).

STORIES FROM REAL ENQUIRIES: bank/STORY_THEMES.md holds anonymised situations distilled from the team's CRM (no names,
companies, places, numbers or anything that could identify a person). Build scripts on those situations, always with
invented names and changed details. Never put CRM details in the repo."""

NEW7 = ["tm", "roc", "fssai", "iec", "nda", "cfa", "fp", "val", "pg", "web", "acc", "kl", "nri", "pay", "dr", "idea", "dpr", "deck", "cap", "esop", "contract", "inc", "clause", "sweat", "staff", "raise", "fundfit", "gtm", "lean", "price", "b2b", "hire", "intern", "team", "jobsafe", "hacks"]   # jobsafe = small test niche (1 Dec night)   # hire / intern / team added 1 Dec   # price + b2b added 30 Nov   # gtm + lean added 29 Nov evening   # dr = investor data room (28 Nov)   # acc kl nri pay added 27 Nov night   # pg + web added 27 Nov   # added 19 Nov evening (val = company valuation, 19:14)
DIRS = {"co": "bank", "gst": "bank/gst", "inv": "bank/inv", "sui": "bank/sui", "sk": "bank/sk", "ud": "bank/ud", **{t: f"bank/{t}" for t in NEW7}}
# share of each stock target (reels, carousels, stories, posters) kept for each topic; together <= 1 keeps the
# GitHub Pages site under its 1 GB limit. Company registration posts the most reels a day, so it keeps the biggest backup.
SHARE = {"co": 0.0488, "gst": 0.0276, "inv": 0.0198, "sui": 0.0212, "sk": 0.0236, "ud": 0.0198, "tm": 0.0212, "roc": 0.0221, "fssai": 0.0348, "iec": 0.0221, "nda": 0.0198, "cfa": 0.0212, "fp": 0.0134, "val": 0.0228, "pg": 0.0198, "web": 0.0198, "acc": 0.0252, "kl": 0.0102, "nri": 0.0198, "pay": 0.0159, "dr": 0.0182, "idea": 0.0206, "dpr": 0.0244, "deck": 0.0244, "cap": 0.0244, "esop": 0.0244, "contract": 0.0244, "inc": 0.0266, "clause": 0.0266, "sweat": 0.0266, "staff": 0.0266, "raise": 0.0228, "fundfit": 0.0228, "gtm": 0.0243, "lean": 0.0243, "price": 0.0258, "b2b": 0.0258, "hire": 0.0263, "intern": 0.0263, "team": 0.0263, "jobsafe": 0.0192, "hacks": 0.04}   # 29 Nov weekly review: tm -0.3 pt, sui -0.2 pt; val +0.3 pt, sk +0.2 pt. 27 Nov weekly review: gst, tm -0.3 pt; val, cfa +0.3 pt. 27 Nov night: data room added, everyone scaled by 0.96; = REEL_SHARE in the worker   # same as the worker's REEL_SHARE (27 Nov: 16 topics)   # same as the worker's REEL_SHARE (26 Nov review)

# general keywords (the worker's KW_TOPIC). Each post also gets its own unique keyword from build.KW_POOL.
BASES = {"co": ["START", "NAME", "AFTER", "CHECKLIST"], "gst": ["GST", "LIMIT", "PENALTY"], "inv": ["INVEST", "TERMSHEET", "FUNDING"],
         "sui": ["DPIIT", "BENEFITS"], "sk": ["KSUM", "GRANT"], "ud": ["UDYAM", "MSME"],
         "dr": ["DATAROOM", "DILIGENCE"], "idea": ["VALIDATE", "IDEA"], "hacks": ["TIPS", "HACK"], "raise": ["PRESEED", "RAISE"], "jobsafe": ["OFFERCHECK", "PFCHECK"], "hire": ["HIRING", "INTERVIEW"], "intern": ["INTERNSHIP", "APPRENTICE"], "team": ["POSH", "EXIT"], "price": ["PRICING", "MARGIN"], "b2b": ["DEAL", "MOU"], "gtm": ["GTM", "FIRSTSALE"], "lean": ["LEAN", "PIVOT"], "fundfit": ["FUNDFIT", "WORKINGCAP"], "inc": ["INCUBATION", "SCHEME"], "clause": ["CLAUSE", "REDFLAG"], "sweat": ["SWEAT", "DEVSHARE"], "staff": ["STAFF", "OFFERLETTER"], "dpr": ["PROJECTREPORT", "DPR"], "deck": ["PITCHDECK", "DECK"], "cap": ["CAPTABLE", "SHARES"], "esop": ["ESOP", "OPTIONS"], "contract": ["CONTRACT", "VENDOR"], "tm": ["TRADEMARK", "BRAND"], "roc": ["ROC", "FILING"], "fssai": ["FSSAI", "FOOD"], "iec": ["IEC", "EXPORT"], "nda": ["NDA", "SECRET"], "cfa": ["COFOUNDER", "VESTING"], "fp": ["PROJECTION", "FORECAST"], "val": ["VALUATION", "WORTH"], "acc": ["ITR", "ACCOUNTS"], "kl": ["SHOPS", "KSMART"], "nri": ["PRAVASI", "NORKA"], "pay": ["ESIC", "PAYROLL"], "pg": ["GATEWAY", "PAYMENT"], "web": ["WEBSITE", "WEBPLAN"]}
ALL_BASES = {k for v in BASES.values() for k in v}

# CTAs: (pill text, promise). The first word of the pill is the keyword.
CTA_GST = ("GST എന്ന് കമന്റ് ചെയ്യൂ", "GST എപ്പോൾ വേണം എന്ന\nഗൈഡ് അയച്ചുതരാം")
CTA_LIMIT = ("LIMIT എന്ന് കമന്റ് ചെയ്യൂ", "ടേൺഓവർ ലിമിറ്റുകളുടെ\nലിസ്റ്റ് അയച്ചുതരാം")
CTA_PENALTY = ("PENALTY എന്ന് കമന്റ് ചെയ്യൂ", "ഒഴിവാക്കേണ്ട പിഴകളുടെ\nലിസ്റ്റ് അയച്ചുതരാം")
CTA_INVEST = ("INVEST എന്ന് കമന്റ് ചെയ്യൂ", "പൈസ വരും മുമ്പ് ഒപ്പിടേണ്ട\nഎഗ്രിമെന്റുകൾ അയച്ചുതരാം")
CTA_TERMSHEET = ("TERMSHEET എന്ന് കമന്റ് ചെയ്യൂ", "ടേം ഷീറ്റിൽ എന്ത് ബൈൻഡിംഗ്\nഎന്ന് അയച്ചുതരാം")
CTA_FUNDING = ("FUNDING എന്ന് കമന്റ് ചെയ്യൂ", "ഇൻവെസ്റ്റർ യെസ് പറഞ്ഞാൽ\nഅടുത്ത സ്റ്റെപ്പുകൾ അയച്ചുതരാം")
CTA_DPIIT = ("DPIIT എന്ന് കമന്റ് ചെയ്യൂ", "നിങ്ങൾക്ക് കിട്ടുമോ എന്ന\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_BENEFITS = ("BENEFITS എന്ന് കമന്റ് ചെയ്യൂ", "റെക്കഗ്നിഷൻ കൊണ്ടുള്ള\nഗുണങ്ങൾ അയച്ചുതരാം")
CTA_KSUM = ("KSUM എന്ന് കമന്റ് ചെയ്യൂ", "യുണീക്ക് ഐഡി ഗൈഡ്\nഅയച്ചുതരാം")
CTA_GRANT = ("GRANT എന്ന് കമന്റ് ചെയ്യൂ", "ഗ്രാന്റിന് മുമ്പുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_UDYAM = ("UDYAM എന്ന് കമന്റ് ചെയ്യൂ", "ഉദ്യം കൊണ്ടുള്ള\nഗുണങ്ങൾ അയച്ചുതരാം")
CTA_MSME = ("MSME എന്ന് കമന്റ് ചെയ്യൂ", "മൈക്രോയോ സ്മോളോ എന്ന്\nനോക്കാനുള്ള ലിസ്റ്റ് അയച്ചുതരാം")
_c = lambda kw, promise: (f"{kw} എന്ന് കമന്റ് ചെയ്യൂ", promise)
CTA_TRADEMARK, CTA_BRAND = _c("TRADEMARK", "ബ്രാൻഡ് സുരക്ഷിതമാക്കാനുള്ള\nഗൈഡ് അയച്ചുതരാം"), _c("BRAND", "പേര് ആരും കോപ്പി\nചെയ്യാതിരിക്കാൻ ചെക്ക്ലിസ്റ്റ്")
CTA_ROC, CTA_FILING = _c("ROC", "വർഷത്തെ ഫയലിംഗ്\nകലണ്ടർ അയച്ചുതരാം"), _c("FILING", "ബിസിനസ് ഇല്ലെങ്കിലും വേണ്ട\nഫയലിംഗുകൾ അയച്ചുതരാം")
CTA_FSSAI, CTA_FOOD = _c("FSSAI", "ഏത് FSSAI വേണം എന്ന\nഗൈഡ് അയച്ചുതരാം"), _c("FOOD", "ഫുഡ് നിയമപരമായി വിൽക്കാൻ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_IEC, CTA_EXPORT = _c("IEC", "IEC ഗൈഡ്\nഅയച്ചുതരാം"), _c("EXPORT", "ആദ്യ എക്സ്പോർട്ടിന് മുമ്പുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_NDA, CTA_SECRET = _c("NDA", "നല്ല NDA-യിൽ വേണ്ടത്\nഅയച്ചുതരാം"), _c("SECRET", "ഐഡിയ പങ്കുവെക്കും മുമ്പ്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_COFOUNDER, CTA_VESTING = _c("COFOUNDER", "കോ-ഫൗണ്ടർ എഗ്രിമെന്റിന്റെ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("VESTING", "വെസ്റ്റിംഗ് എങ്ങനെ എന്ന്\nഅയച്ചുതരാം")
CTA_PROJECTION, CTA_FORECAST = _c("PROJECTION", "ഇൻവെസ്റ്റർ നോക്കുന്നത് എന്ത്\nഎന്ന് അയച്ചുതരാം"), _c("FORECAST", "3 വർഷ ഫോർകാസ്റ്റ്\nഎങ്ങനെ എന്ന് അയച്ചുതരാം")
CTA_VALUATION, CTA_WORTH = _c("VALUATION", "എപ്പോൾ, ഏത് രീതി എന്ന\nഗൈഡ് അയച്ചുതരാം"), _c("WORTH", "കമ്പനിയുടെ മൂല്യം എങ്ങനെ\nകണക്കാക്കുന്നു എന്ന് അയച്ചുതരാം")
CTA_GATEWAY, CTA_PAYMENT = _c("GATEWAY", "റിജക്ട് ആകാതിരിക്കാനുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("PAYMENT", "ഓൺലൈൻ പേയ്മെന്റിന് മുമ്പ്\nവേണ്ടത് അയച്ചുതരാം")
CTA_WEBSITE, CTA_WEBPLAN = _c("WEBSITE", "നല്ല വെബ്സൈറ്റിന്റെ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("WEBPLAN", "വെബ്സൈറ്റോ ആപ്പോ മാസ തവണയായി:\nഎങ്ങനെ എന്ന് അയച്ചുതരാം")
CTA_ITR, CTA_ACCOUNTS = _c("ITR", "GST, ITR ഫയലിംഗ് മുടങ്ങാതിരിക്കാൻ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("ACCOUNTS", "മാസക്കണക്കിൽ വേണ്ടത്\nഅയച്ചുതരാം")
CTA_SHOPS, CTA_KSMART = _c("SHOPS", "കടയ്ക്ക് വേണ്ട ലൈസൻസുകളുടെ\nലിസ്റ്റ് അയച്ചുതരാം"), _c("KSMART", "K-SMART ലൈസൻസ്\nഗൈഡ് അയച്ചുതരാം")
CTA_PRAVASI, CTA_NORKA = _c("PRAVASI", "പ്രവാസി ബിസിനസ് ലോൺ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("NORKA", "ബാങ്ക് നോക്കുന്ന പ്രോജക്റ്റ്\nറിപ്പോർട്ട് ഗൈഡ് അയച്ചുതരാം")
CTA_ESIC, CTA_PAYROLL = _c("ESIC", "PF, ESI എപ്പോൾ വേണം എന്ന\nലിസ്റ്റ് അയച്ചുതരാം"), _c("PAYROLL", "മാസ ശമ്പള ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം")
CTA_DATAROOM, CTA_DILIGENCE = _c("DATAROOM", "ഡാറ്റ റൂമിൽ വേണ്ടതിന്റെ\nലിസ്റ്റ് അയച്ചുതരാം"), _c("DILIGENCE", "ഇൻവെസ്റ്റർ കണ്ടെത്തുന്ന\nറെഡ് ഫ്ലാഗുകൾ അയച്ചുതരാം")
CTA_PROJECTREPORT, CTA_DPR = _c("PROJECTREPORT", "ബാങ്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("DPR", "പ്രോജക്ട് റിപ്പോർട്ടിലെ\nതെറ്റുകൾ അയച്ചുതരാം")
CTA_PITCHDECK, CTA_DECK = _c("PITCHDECK", "ഇൻവെസ്റ്റർ പിച്ച് ഡെക്ക്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("DECK", "ഏത് പിച്ച് ഡെക്ക് വേണം എന്ന\nഗൈഡ് അയച്ചുതരാം")
CTA_CAPTABLE, CTA_SHARES = _c("CAPTABLE", "ക്യാപ് ടേബിൾ ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം"), _c("SHARES", "ഷെയർ റെക്കോർഡ് നിയമങ്ങൾ\nഅയച്ചുതരാം")
CTA_ESOP, CTA_OPTIONS = _c("ESOP", "ESOP പ്ലാൻ ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം"), _c("OPTIONS", "ESOP നികുതി എങ്ങനെ എന്ന\nഗൈഡ് അയച്ചുതരാം")
CTA_CONTRACT, CTA_VENDOR = _c("CONTRACT", "ബിസിനസ് കരാർ ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം"), _c("VENDOR", "വെണ്ടർ കരാർ ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം")
CTA_INCUBATION, CTA_SCHEME = _c("INCUBATION", "ഇൻകുബേറ്റർ ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം"), _c("SCHEME", "ഗ്രാന്റ് എങ്ങനെ എന്ന\nഗൈഡ് അയച്ചുതരാം")
CTA_CLAUSE, CTA_REDFLAG = _c("CLAUSE", "കരാറിലെ റെഡ് ഫ്ലാഗ്\nക്ലോസുകൾ അയച്ചുതരാം"), _c("REDFLAG", "ടേം ഷീറ്റ് ക്ലോസുകൾ\nഅയച്ചുതരാം")
CTA_SWEAT, CTA_DEVSHARE = _c("SWEAT", "ഇക്വിറ്റി കൊടുക്കും മുമ്പുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("DEVSHARE", "ഇക്വിറ്റി കൊടുത്തുള്ള\nതെറ്റുകൾ അയച്ചുതരാം")
CTA_STAFF, CTA_OFFERLETTER = _c("STAFF", "സ്റ്റാഫ് അഗ്രിമെന്റ്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("OFFERLETTER", "നടക്കാത്ത ക്ലോസുകളും\nപകരം വേണ്ടതും അയച്ചുതരാം")
CTA_PRESEED, CTA_RAISE = _c("PRESEED", "എത്ര റെയ്സ് ചെയ്യണം എന്ന\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("RAISE", "ഫണ്ട് റെയ്സിംഗ്\nതെറ്റുകൾ അയച്ചുതരാം")
CTA_FUNDFIT, CTA_WORKINGCAP = _c("FUNDFIT", "ലോണോ ഇൻവെസ്റ്ററോ:\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("WORKINGCAP", "കടമായി സ്റ്റോക്ക്:\nഒളിഞ്ഞ ചെലവ് അയച്ചുതരാം")
CTA_VALIDATE, CTA_IDEA = _c("VALIDATE", "ഐഡിയ ടെസ്റ്റ് ചെയ്യാനുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("IDEA", "പുതിയ ഐഡിയയ്ക്ക് ആദ്യം\nഎന്ത്, പിന്നെ എന്ത്: അയച്ചുതരാം")
CTA_GTM, CTA_FIRSTSALE = _c("GTM", "ആദ്യ കസ്റ്റമർമാരിലേക്കുള്ള\nപ്ലാൻ അയച്ചുതരാം"), _c("FIRSTSALE", "ആദ്യ സെയിൽ വൈകുന്ന\nതെറ്റുകൾ അയച്ചുതരാം")
CTA_LEAN, CTA_PIVOT = _c("LEAN", "ചെറിയ ചെലവിൽ ടെസ്റ്റ്\nചെയ്യാനുള്ള വഴികൾ അയച്ചുതരാം"), _c("PIVOT", "തുടരണോ മാറ്റണോ:\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_PRICING, CTA_MARGIN = _c("PRICING", "ലാഭം ബാക്കിയാകുന്ന വിലയിടാൻ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("MARGIN", "മാർജിനും മാർക്കപ്പും:\nവ്യത്യാസം അയച്ചുതരാം")
CTA_DEAL, CTA_MOU = _c("DEAL", "ഡീൽ ഉറപ്പിക്കും മുമ്പുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("MOU", "MoU എപ്പോൾ ബാധകം എന്ന\nഗൈഡ് അയച്ചുതരാം")
CTA_HIRING, CTA_INTERVIEW = _c("HIRING", "ശരിയായ ആളെ എടുക്കാനുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("INTERVIEW", "നല്ല ഇന്റർവ്യൂ ചോദ്യങ്ങൾ\nഅയച്ചുതരാം")
CTA_INTERNSHIP, CTA_APPRENTICE = _c("INTERNSHIP", "ഇന്റേൺഷിപ്പ് ശരിയായി നടത്താൻ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("APPRENTICE", "അപ്രന്റിസ്, സർക്കാർ സഹായം:\nഗൈഡ് അയച്ചുതരാം")
CTA_POSH, CTA_EXIT = _c("POSH", "POSH ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം"), _c("EXIT", "സ്റ്റാഫ് പോകുമ്പോൾ ചെയ്യേണ്ടത്\nഅയച്ചുതരാം")
CTA_OFFERCHECK, CTA_PFCHECK = _c("OFFERCHECK", "ഓഫർ ലെറ്റർ ഒപ്പിടും മുമ്പ്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം"), _c("PFCHECK", "PF ശരിക്കും അടച്ചോ എന്ന്\nനോക്കാനുള്ള വഴി അയച്ചുതരാം")
CTA_TIPS, CTA_HACK = _c("TIPS", "10 ഫൗണ്ടർ ടിപ്സ്\nഅയച്ചുതരാം"), _c("HACK", "പണം ലാഭിക്കാനുള്ള\n5 ഹാക്കുകൾ അയച്ചുതരാം")
CTAS = {"hacks": [CTA_TIPS, CTA_HACK], "jobsafe": [CTA_OFFERCHECK, CTA_PFCHECK], "hire": [CTA_HIRING, CTA_INTERVIEW], "intern": [CTA_INTERNSHIP, CTA_APPRENTICE], "team": [CTA_POSH, CTA_EXIT], "price": [CTA_PRICING, CTA_MARGIN], "b2b": [CTA_DEAL, CTA_MOU], "gtm": [CTA_GTM, CTA_FIRSTSALE], "lean": [CTA_LEAN, CTA_PIVOT], "raise": [CTA_PRESEED, CTA_RAISE], "fundfit": [CTA_FUNDFIT, CTA_WORKINGCAP], "inc": [CTA_INCUBATION, CTA_SCHEME], "clause": [CTA_CLAUSE, CTA_REDFLAG], "sweat": [CTA_SWEAT, CTA_DEVSHARE], "staff": [CTA_STAFF, CTA_OFFERLETTER], "dpr": [CTA_PROJECTREPORT, CTA_DPR], "deck": [CTA_PITCHDECK, CTA_DECK], "cap": [CTA_CAPTABLE, CTA_SHARES], "esop": [CTA_ESOP, CTA_OPTIONS], "contract": [CTA_CONTRACT, CTA_VENDOR], "idea": [CTA_VALIDATE, CTA_IDEA], "dr": [CTA_DATAROOM, CTA_DILIGENCE], "acc": [CTA_ITR, CTA_ACCOUNTS], "kl": [CTA_SHOPS, CTA_KSMART], "nri": [CTA_PRAVASI, CTA_NORKA], "pay": [CTA_ESIC, CTA_PAYROLL], "pg": [CTA_GATEWAY, CTA_PAYMENT], "web": [CTA_WEBSITE, CTA_WEBPLAN], "val": [CTA_VALUATION, CTA_WORTH], "tm": [CTA_TRADEMARK, CTA_BRAND], "roc": [CTA_ROC, CTA_FILING], "fssai": [CTA_FSSAI, CTA_FOOD], "iec": [CTA_IEC, CTA_EXPORT],
        "nda": [CTA_NDA, CTA_SECRET], "cfa": [CTA_COFOUNDER, CTA_VESTING], "fp": [CTA_PROJECTION, CTA_FORECAST], "ud": [CTA_UDYAM, CTA_MSME], "gst": [CTA_GST, CTA_LIMIT, CTA_PENALTY], "inv": [CTA_INVEST, CTA_TERMSHEET, CTA_FUNDING], "sui": [CTA_DPIIT, CTA_BENEFITS], "sk": [CTA_KSUM, CTA_GRANT]}

SEGMENTS = {
    "hacks": ["idea_stage", "student_founder", "returnee", "women_founder", "freelancer", "proprietor"],   # 6 Dec: founder tips & tricks category
    "co": ["freelancer", "cofounders", "proprietor", "salaried", "solo", "nri"],
    # GST: who in Kerala and the Gulf actually needs it soon (researched Nov 2026)
    "gst": ["online_seller",   # Amazon / Flipkart / Meesho / Instagram sellers of goods: GST from the first sale via a marketplace
            "trader",          # shops, wholesalers, home-food and spice sellers nearing Rs 40 lakh, or selling to other states
            "service_pro",     # consultants, agencies, freelancers, clinics near Rs 20 lakh or with B2B clients asking for a GSTIN
            "new_company",     # newly registered companies / LLPs whose corporate clients want a GSTIN on invoices
            "nri_business"],   # Gulf Malayalis running or starting a business in Kerala from abroad
    # Investor agreements: both sides of the table
    "inv": ["founder_raising", # startup founders raising angel / seed money
            "family_money",    # money from friends, family, a relative in the Gulf: still needs papers
            "nri_investor",    # Gulf Malayalis investing in Kerala companies (FEMA reporting)
            "angel",           # doctors, business owners, first-time angel investors protecting their money
            "cofounder_split"],# co-founders splitting shares before outside money arrives
    # Startup India (DPIIT): registered startups that want credibility, schemes, tenders, tax holiday
    "sui": ["tech_founder",    # app / SaaS / product founders with a Pvt Ltd or LLP
            "grant_seeker",    # founders chasing government grants and schemes (KSUM, seed fund)
            "traditional_innovator",  # food, agri, ayurveda, manufacturing businesses with a new process or product
            "student_founder", # college / young founders with a prototype
            "investor_ready"], # founders preparing to raise who want recognition first
    # Kerala Startup Mission
    "sk": ["idea_stage",       # idea / prototype founders wanting the idea grant and incubation
           "kerala_registered",# Pvt Ltd / LLP in Kerala that never applied for the Unique ID
           "returnee",         # Gulf returnees and NRIs starting a startup in Kerala
           "campus",           # students, IEDC / college incubator founders
           "women_founder"],   # women-led startups
    # Udyam / MSME: small manufacturers and service businesses chasing payments, loans and tenders
    "ud": ["manufacturer",     # small units: food processing, furniture, garments, printing, coir, rubber products
           "service_unit",     # service businesses selling to companies: IT, agencies, repair, transport, catering
           "trader_ud",        # shops / wholesalers (Udyam only for priority lending)
           "loan_seeker",      # owners applying for a business loan
           "supplier_unpaid"], # suppliers whose big buyers pay late
    "tm": ["d2c_brand", "food_brand", "salon_clinic", "app_founder", "copied_brand"],
    "roc": ["dormant_company", "new_company_roc", "late_filer", "llp_owner", "nri_director"],
    "fssai": ["home_baker", "cloud_kitchen", "spice_exporter", "cafe_owner", "packaged_food"],
    "iec": ["first_exporter", "importer", "first_import", "spice_trade", "handicraft_export", "service_export"],
    "nda": ["founder_pitching", "agency_client", "freelancer_nda", "vendor_supplier", "employee_nda"],
    "cfa": ["friends_cofounders", "tech_nontech", "family_cofounders", "late_joiner", "remote_cofounder"],
    "val": ["raising_round", "esop_plan", "partner_exit", "nri_share_issue", "share_transfer"],
    "pg": ["online_seller_pg", "service_pro_pg", "proprietor_pg", "new_company_pg", "app_founder_pg"],
    "web": ["no_website", "insta_only", "old_website", "service_business", "online_shop", "app_idea", "mvp_founder", "ops_software"],
    "dpr": ["term_loan", "pmegp_dpr", "mudra_dpr", "expansion", "working_capital"],
    "deck": ["first_raise_deck", "demo_day", "grant_deck", "sales_deck", "bank_deck"],
    "cap": ["pre_round", "messy_shares", "share_transfer", "demat_due", "founder_split"],
    "esop": ["first_hires", "key_hire", "esop_employee", "investor_pool", "founder_esop"],
    "contract": ["client_deal", "vendor_deal", "freelance_service", "unpaid_dues", "staff_contract"],
    "inc": ["incubator_offer", "grant_hunt", "lab_hardware", "campus_founder", "grant_received"],
    "clause": ["about_to_sign", "dev_contract", "term_sheet", "lease_franchise", "late_payment"],
    "sweat": ["dev_for_equity", "agency_equity", "advisor_equity", "tech_cofounder", "left_halfway"],
    "staff": ["first_hire", "staff_left", "tech_team", "consultant_intern", "training_bond"],
    "jobsafe": ["job_seeker", "fresher_offer", "employer_fix", "pf_missing", "bond_clause"],
    "hire": ["first_employee", "shop_staff", "tech_hire", "fixed_term", "hiring_mistake"],
    "intern": ["student_interns", "free_labour_trap", "apprentice_trade", "college_letter", "intern_ip"],
    "team": ["posh_ten", "warning_process", "resignation", "final_settlement", "hr_policy"],
    "price": ["home_seller_price", "service_pricing", "new_product_price", "discount_trap", "price_raise"],
    "b2b": ["first_b2b_client", "collab_deal", "supplier_deal", "distributor_deal", "corporate_vendor"],
    "gtm": ["first_customers", "local_shop_gtm", "d2c_launch", "b2b_service_gtm", "distributor_route"],
    "lean": ["mvp_builder", "preorder_test", "pivot_point", "interview_mistake", "app_first_trap"],
    "raise": ["preseed_mvp", "community_first", "late_founder", "marketplace_raise", "angel_round"],
    "fundfit": ["profitable_shop", "stock_credit", "partnership_raise", "returnee_expand", "direct_import"],
    "idea": ["career_switch", "marketplace_idea", "side_project", "build_first", "occasion_products"],
    "dr": ["raising_first", "investor_asked", "loan_dd", "selling_business", "unregistered_dr", "messy_docs"],
    "acc": ["nil_filer", "freelancer_itr", "small_trader_acc", "new_company_acc", "notice_holder"],
    "kl": ["new_shop", "home_office", "no_staff_shop", "salaried_staff_kl", "town_business"],
    "nri": ["gulf_returnee", "nri_investing", "returnee_loan", "family_business_nri", "mudra_repeat"],
    "pay": ["first_hire", "ten_staff", "twenty_staff", "salary_split", "new_hires_incentive"],
    "fp": ["investor_pitch", "bank_loan", "grant_application", "early_revenue", "pre_revenue"],
}

# Facts the scripts may use (checked Nov 2026; sources in the INSIGHTS notes). Nothing else, and never a service price.
FACTS_GST = """
- Kerala: GST registration needed when aggregate turnover crosses Rs 40 lakh a year (goods) or Rs 20 lakh (services)
- compulsory regardless of turnover: inter-state supply of goods (online orders from other states too); casual taxable
  persons. Selling goods on Amazon / Flipkart / Meesho also needs GST from the first sale, EXCEPT (since 1 Oct 2023,
  notification 34/2023) a seller below the limit who sells only within Kerala may use a PAN-based enrolment number if
  the marketplace supports it. Never say "every online seller needs GST". Inter-state SERVICES stay exempt up to Rs 20 lakh
- anyone may register voluntarily (B2B clients often ask for a GSTIN; input tax credit only for registered persons)
- composition scheme: up to Rs 1.5 crore turnover for goods, Rs 50 lakh for services
- approval: since 1 Nov 2025 low-risk applicants are auto-approved within 3 working days; otherwise 7 working days,
  up to 30 days if physical verification is needed
- proprietor documents: PAN, Aadhaar (OTP to its linked mobile), photo, business address proof (own: bill / tax receipt;
  rented: a REGISTERED rent agreement alone is enough, NO owner's NOC (CBIC Circular 257/03/2026-GST, 26 Oct 2026); unregistered agreement: agreement + one ownership document of the landlord, e.g. property tax receipt or electricity bill; no agreement: Annexure V undertaking + your own latest electricity/water bill), bank proof (cancelled cheque / passbook / statement)
- CBIC Circular 257/03/2026-GST (26 Oct 2026): officers may not ask for documents outside the prescribed list, nor photos of the premises or landlord; any query only through REG-03. Never say the owner's NOC is required for GST.
- not registering when required: pay the tax, 18% interest, and a penalty of Rs 10,000 or 10% of the tax due, whichever higher
- GSTR-3B late fee: Rs 50 a day, Rs 20 a day for a nil return (capped at Rs 500 for nil, Rs 2,000 for turnover up to Rs 1.5 crore)
- returns are due even in months with no sales (nil returns)
- query on an application (CGST rule 9, read on taxinformation.cbic.gov.in 27 Nov 2026): the officer can raise a notice in
  FORM GST REG-03; the applicant answers in FORM GST REG-04 within 7 working days (clarifications, documents; PAN, State,
  mobile and e-mail cannot be changed this way); with no reply or an unsatisfactory one the officer MAY reject, with reasons
  in writing, in FORM GST REG-05; after a reply the officer decides within 7 working days. Never promise approval
"""
FACTS_INV = """
- only a private limited company can take equity investment (LLP / partnership / proprietorship cannot issue shares)
- term sheet: mostly non-binding; confidentiality, exclusivity (no-shop), costs and governing law usually bind from signing
- documents: term sheet -> share subscription agreement (SSA) -> shareholders' agreement (SHA)
- SHA rights (share transfer limits, right of first refusal, tag-along, drag-along, board seat, anti-dilution, founder
  vesting) bind the company only if written into the Articles of Association: amend the AoA
- private placement: special resolution, offer letter PAS-4, money only from the investor's own bank account into a
  separate bank account; allot within 60 days of receiving the money or refund within the next 15 days (else 12% interest);
  file PAS-3 within 15 days of allotment; the money cannot be used until PAS-3 is filed
- angel tax abolished for all investors from FY 2024-25
- NRI / foreign investor on repatriation basis: price not below fair value (valuation report), report FC-GPR to RBI within
  30 days of allotment; NRI investment on non-repatriation basis is treated as domestic (no FC-GPR)
- money from friends and family is still an investment: shares, agreement and filings are needed the same way
"""

FACTS_SUI = """
- DPIIT recognition (Startup India): private limited company, LLP, registered partnership or cooperative society;
  under 10 years since incorporation/registration (20 for Deep Tech); turnover never above Rs 200 crore in any year
  (Rs 300 crore Deep Tech) since the 4 Feb 2026 notification (was Rs 100 crore); working on innovation / improvement of
  products or services, or a scalable business model. A proprietorship cannot be recognised
- recognition opens: 80% rebate on patent filing fees, 50% on trademark fees, faster IP examination, self-certification
  under labour and environment laws, eligibility for many central and state schemes and tenders
- startup tax holiday (Section 140 of the Income-tax Act, 2025, earlier section 80-IAC) (100% of profits for 3 consecutive years out of the first 10; Pvt Ltd / LLP) is a SEPARATE
  application approved by the Inter-Ministerial Board: never say recognition gives it automatically
- never promise approval or a benefit
"""
FACTS_SK = """
- KSUM Unique ID: Kerala Startup Mission's identity for startups; KSUM schemes, grants, incubation and programmes are for
  startups that hold it; apply on KSUM's startup portal
- startup should be registered in Kerala; most KSUM grants and the seed fund also ask for DPIIT recognition and a
  private limited company or LLP with 'Active' status at MCA
- idea grant: you may apply before incorporating, but the company and the Unique ID are needed before money is released
- KSUM innovation grants (idea, productisation, market acceleration, scale-up, R&D) are paid in tranches (usually half first, the rest
  after an interim report and utilisation certificate), need the founder's own margin money (10% idea up to 50% scale-up), cannot pay
  founder salaries or rent, and later grants pay only the balance of one overall cap; KSUM's seed fund is a soft LOAN, not a grant
  (shown as 'coming soon' on the official page on 29 Nov 2026). The Startup India Seed Fund Scheme closed to new applications on 31 May 2026
- never state grant amounts or promise selection (amounts and calls change; the team checks the live call)
"""

FACTS_UD = """
- Udyam registration = the government's MSME registration (since 1 July 2020): online, Aadhaar-based, PAN (and GSTIN
  where the business has one), self-declaration; no renewal, but keep details updated. Never mention any fee
- classification since 1 Apr 2025, BOTH limits must be met: micro = investment up to Rs 2.5 crore and turnover up to
  Rs 10 crore; small = Rs 25 crore and Rs 100 crore; medium = Rs 125 crore and Rs 500 crore (crossing either moves you up)
- manufacturing and service micro / small units: buyers must pay within 15 days, or the agreed time up to 45 days; after
  that they owe compound interest at 3x the RBI bank rate; complaints go to the MSME Samadhaan portal / facilitation
  council; a buyer paying late loses the income-tax deduction until payment (section 43B(h))
- retail and wholesale traders can register (since July 2021) but only for priority sector lending: NO 45-day protection
- registration helps with priority sector lending, collateral-free loan schemes (CGTMSE) and preferences in government
  tenders. Never promise a loan, subsidy or recovery
"""

# Facts for the seven topics added 19 Nov evening. The worker's NEWT holds the same facts for the DM bot.
FACTS_TM = """trademark: filed with the Trade Marks Registry; TM symbol after filing, R symbol only after registration; 45 classes,
file in the classes you trade in; objection reply within 30 days; opposition within 4 months of journal publication;
valid 10 years, renewable; a company name approval does NOT protect a brand. Never promise registration or mention fees."""
FACTS_ROC = """ROC (Pvt Ltd): AGM by 30 September; AOC-4 within 30 days of AGM; MGT-7/7A within 60 days of AGM; DIR-3 KYC for every
director by 30 September; late fee Rs 100 per day per form, no cap; INC-20A within 180 days of incorporation; first
auditor within 30 days; 3 years of non-filing can disqualify directors for 5 years and the company can be struck off;
LLP: Form 11 by 30 May, Form 8 by 30 October; due even with zero business."""
FACTS_FSSAI = """FSSAI (changed 1 Apr 2026: FSS Licensing and Registration Amendment Regulations 2026, gazette 10 Mar 2026, FSSAI
order 13 Mar 2026): basic registration up to Rs 1.5 crore turnover a year (home bakers too; was Rs 12 lakh); state
licence above Rs 1.5 crore up to Rs 50 crore (was Rs 20 crore); central licence above Rs 50 crore, and for importers
whatever the turnover; some kinds of business need a licence regardless of turnover, so check the category on FoSCoS.
Registrations and licences ISSUED ON OR AFTER 1 Apr 2026 have perpetual validity (valid until suspended, cancelled or
surrendered; no renewal application). FSSAI's FAQ does not say how licences issued before April 2026 move to it: never tell
someone with an older licence that they can skip renewal; tell them to check its expiry on FoSCoS. In all cases the ANNUAL FEE is still payable (it can be paid ahead for several years) and annual returns continue for those who must file them (licensed
manufacturers / importers: see Form D-1 below; not petty registration holders or retailers); a business that
now falls in a lower category can surrender its licence for registration. 14-digit FSSAI number printed on packaged
food; selling without it: penalty up to Rs 5 lakh and up to 6 months' imprisonment; delivery apps ask for the number.
NEVER quote the old Rs 12 lakh / Rs 20 crore limits or a renewal date.
More FSSAI facts (all checked 4 Dec 2026 on official FSSAI / PIB pages; never state anything beyond them):
- moving to the new category (FSSAI FAQ order on the 2026 amendment, 27 Mar 2026, fssai.gov.in/upload/advisories/2026/03/
  69c6a23234827order_27032026.pdf): existing businesses migrate on FoSCoS by self-declaration, done automatically by the system
  with no approval and no fee for the migration; the licence / registration NUMBER STAYS THE SAME; FSSAI will give "sufficient
  time" (no deadline stated: never give one); a state licence holder who becomes eligible for registration gets the fee already
  paid adjusted against the registration's annual fee; the annual fee can be paid for any number of years at once, at any time.
- street food vendors (same FAQ, Q8): vendors, hawkers, carts and food trucks registered under the Street Vendors Act, 2014 are
  DEEMED registered under the FSS Act (no second registration or second fee), but must still follow the hygiene and sanitary
  rules of Schedule 4. A vendor NOT registered under that Act gets no such cover.
- risk-based inspection (same FAQ, Q14): a computer-assisted system uses the business's compliance history (inspections,
  surveillance, its own testing, third-party audits); compliant businesses are inspected less often, repeat offenders more.
- records and stock rotation (PIB release 26 Jun 2026, pib.gov.in PRID=2278119): the duty to keep records and follow FIFO / FEFO
  (first in first out / first expiry first out) now applies only to food MANUFACTURING businesses; retailers and other
  non-manufacturers are exempted from it.
- one premises, one licence (FoSCoS FAQ on licensing and registration, fssai.gov.in FAQs_Licensing_Registration_26_07_2022.pdf,
  Q1, Q31, Q68, Q77): the licence is based on the premises; a separate licence or registration is needed for EACH unit / premises;
  no business may hold more than one licence for one premises; cloud kitchens need a licence or registration like any other.
- modification (same FAQ, Q40, Q70, Q126, Q129): a manufacturer may make a product only after it is endorsed on the licence (new
  products are added by a modification application on FoSCoS); a rise in production capacity is reported through modification;
  a business that changes its premises address keeps its licence / registration number. Never state a modification fee.
- annual return Form D-1 (FSSAI advisory 16 Apr 2024, fssai.gov.in/docs/whatsnew/advisories-orders/661e73c35373eRevised annual
  return.pdf, and the same FAQ Q47, Q95, Q96): filed online on FoSCoS only, by 31 May, for the previous financial year, by
  licensed manufacturers (incl. repackers and relabellers), importers and manufacturer-exporters; late fee Rs 100 a day from
  1 June (capped at five times the annual licence fee; waiver requests not considered); a revised return can be filed (free up
  to 31 May). Retailers, distributors, wholesalers, storage and transport businesses and petty registration holders do NOT file
  it at present. (So "annual return" talk applies to licensed manufacturers / importers, not to every home baker.)
- petty registration and labels (same FAQ, Q4, Q119): a registration (petty food business) number is 14 digits starting with 2;
  petty businesses must also print it on their product labels.
- e-commerce (same FAQ, Q78-Q80): platforms that sell food need an FSSAI licence in the e-commerce category; a seller using its
  OWN website / online platform needs the e-commerce category too; listing-only platforms must list only businesses holding a
  valid FSSAI licence or registration.
- water (same FAQ, Q121-Q123): water used as an ingredient is tested against BIS IS 10500 at least once every financial year; a
  municipal supply with its bills kept needs no separate test; a private supplier's report must be under one year old.
- labelling of pre-packaged food (FSS (Labelling and Display) Regulations 2020, FSSAI compendium version VIII, 9 Sep 2025):
  name of the food; ingredients in descending order by weight / volume (not for single-ingredient food); nutrition information
  per 100 g / 100 ml or per serving pack; the green veg / brown non-veg symbol on the front panel; allergens declared separately
  as "Contains"; date of manufacture or packing and "Expiry / Use by" ("Best before" optional extra; manufacture date not needed
  for shelf life of 7 days or less); batch / lot number; name and full address of the BRAND OWNER ("Manufactured by" /
  "Marketed by"); the FSSAI logo and licence number, and the manufacturer's or packer's number too when someone else makes it;
  net quantity, retail sale price and consumer care details as per the Legal Metrology Act. Packs of 100 sq cm or less are
  exempt from some items (they go on the outer multi-pack). Online sellers must show the label information before sale
  (except batch, dates). Hotels and caterers show minimum information, allergens and the veg / non-veg logo at the point of sale.
- display at the premises (same regulations, 5(7)(d)): every food business displays its registration / licence number (or the
  Food Safety Display Board where specified) at a prominent place in every premises where food is stored, made or sold.
- Food Safety Supervisor (FSSAI press release 7 Feb 2019; fostac.fssai.gov.in): FoSTaC = Food Safety Training and Certification,
  FSSAI's training programme (basic, advanced and special courses); food businesses are required to have at least one trained
  and FoSTaC-certified Food Safety Supervisor for every 25 food handlers or part of 25 in each premises. The release does not
  say whether this covers registration holders: say it for licensed businesses only, and never state a penalty for it.
- Hygiene Rating (hygiene.fssai.gov.in guidance document): for hotels, restaurants, cafeterias, dhabas, meat shops, sweet shops,
  bakeries; the business must hold an FSSAI licence / registration and follow Schedule 4; it chooses an FSSAI-recognised Hygiene
  Rating Audit Agency, which audits the premises; rating 1-5 smileys (5 excellent = 81-100% score); valid two years (re-audit
  possible on complaints); ratings 3-5 are displayed where customers can see them. Never promise a rating."""
FACTS_ACC = """Monthly compliance (checked 27 Nov 2026): GST returns are due even with no sales (nil returns); since the July 2025
tax period the portal blocks a return once 3 years have passed from its due date; from July 2025 GSTR-3B sales figures come
locked from GSTR-1 (fix in GSTR-1A before 3B); GST rates reset on 22 Sep 2025 (5% / 18%, 40% for a few goods); the
Income-tax Act, 2025 replaced the 1961 Act from 1 Apr 2026 ("Tax Year", new section numbers); late ITR fee Rs 1,000
(income up to Rs 5 lakh) or Rs 5,000; presumptive taxation for professionals exists under conditions. Never state a due
date as fixed (tell them to check with the team), a tax amount for them, or our fee."""
FACTS_KL = """Kerala licences (checked 27 Nov 2026): a business place needs a local-body licence (panchayat / municipality /
corporation; towns use K-SMART); every shop and commercial establishment registers under the Kerala Shops and Commercial
Establishments Act whatever the number of workers (even none), online, within 60 days of starting, with the local-body
licence copy attached, renewed every year; professional tax (revised 1 Oct 2024) is collected by the local body, deducted
by the employer, maximum Rs 2,500 a year. GST / FSSAI do not replace these. Home-business rules were being changed in 2025:
never state a home-business rule or a penalty.
Shops Act renewal (Kerala Shops and Commercial Establishments (Amendment) Bill 2021, deemed from 9 Nov 2020; Bill text read
27 Nov 2026 on prsindia.org): registration and renewal are applied for online through the Labour Commissionerate Automation
System (LCAS); a renewal applied for at least 30 days before the certificate expires, with the prescribed fee, is renewed
automatically. Never state the fee amount; the validity period is not in that text (check the certificate's expiry date)."""
FACTS_NRI = """Pravasi founder (checked 27 Nov 2026): NORKA NDPREM gives bank loans of Rs 1 lakh to Rs 30 lakh to Keralites who
returned for good after at least 2 years abroad, 15% capital subsidy (max Rs 3 lakh) and 3% interest subsidy for the first
4 years for those who repay on time, via partner banks (never state when the subsidy is released); Mudra Tarun Plus (Rs 20 lakh) only after repaying a Tarun loan; PMEGP
loans are decided by banks; FEMA: FC-GPR within 30 days of issuing shares to a non-resident, FC-TRS within 60 days of a
transfer, FLA return by 15 July. The bank decides: never promise a loan or subsidy, never state our fee.
PMEGP (KVIC is the nodal agency; revised-guidelines salient features, Delhi KVIB govt sheet, read 27 Nov 2026; tell people to
check the live guidelines): new units only (existing units and units that already got another central / state government
subsidy are not eligible); age 18+; VIII pass for manufacturing projects above Rs 10 lakh or service above Rs 5 lakh; maximum
project cost for the subsidy Rs 50 lakh manufacturing, Rs 20 lakh business / service; margin-money subsidy general category
15% urban / 25% rural, special categories (incl. women, SC/ST/OBC, minorities, ex-servicemen) 25% urban / 35% rural; own
contribution 10% general, 5% special; banks sanction the loan; one person per family (self + spouse)."""
FACTS_PAY = """Payroll (checked 27 Nov 2026): the four Labour Codes in force from 21 Nov 2025; ESIC for establishments with 10+
employees (wage ceiling Rs 21,000 a month); EPF for 20+ employees, wage ceiling Rs 25,000 a month from 17 Sep 2026
(was Rs 15,000); allowances above 50% of pay are added back to wages; appointment letters required; PM-VBRY (from
1 Aug 2025): EPFO-registered employers can get up to Rs 3,000 a month per additional employee for 2 years, subject to
conditions (amount depends on the wage slab; employee kept 6+ months; minimum new hires). Never promise an incentive or state our fee; disputes / inspections go to a labour-law professional.
ESIC (esic.gov.in/contribution, read 27 Nov 2026, page reviewed Apr 2025): contributions 0.75% of wages (employee) and
3.25% (employer); employees with an average daily wage up to Rs 176 pay no employee share, the employer still pays its
share; deposit within 15 days of the end of the calendar month; two 6-month contribution periods (Apr-Sep, Oct-Mar)."""
FACTS_IDEA = """Idea validation (our advisory; topic added 28 Nov from an anonymised call): validate before you build. Pick ONE
niche; test demand with real customers on Instagram / social media; handle the first orders by hand (connect buyer and seller
yourself) before building an app or website; track the cost to win each customer against what each order earns (commission or
margin) and repeat purchases; find out whether customers or reliable suppliers are the harder side; let real orders decide
whether to continue, change direction or stop. Occasion-based products (gifts, custom work) need repeat buyers checked early.
Structure in stages: a sole proprietorship with free Udyam registration (official government portal, Aadhaar and PAN) is enough
to test, but it has no separate legal identity, so personal and business liability are linked; a private limited company gives
limited liability and can issue shares when investors come in. Early valuation without revenue rests on projections, market and
business model; a CA's valuation can support early investor talks, formal share issues may need a registered valuer or
merchant banker depending on the case; a valuation is for one purpose and date and usually needs updating after a few months or
as the business changes. NEVER promise demand, sales, funding or results; never a price or fee."""
FACTS_DPR = """A project report (often called a DPR, detailed project report) brings the proposal together for a bank or scheme: about the promoter, the business and market, project cost (machinery, setup, working capital), means of finance (own contribution and loan), projected sales, costs and profit for the coming years, and whether the business can repay the loan (banks often look at the debt service coverage ratio, DSCR). There is no single RBI format for every loan: the lender's or scheme's checklist and template come first. PMEGP applications need a project report; banks may also ask for CMA data for working-capital or larger loans, usually prepared or certified by a CA. Numbers must be realistic and match across the report; inflated sales projections are a common reason for questions or rejection. NEVER promise a loan, a sanction, a subsidy or a timeline, and never state a price or fee."""
FACTS_DECK = """A pitch deck is a short slide presentation of the business. Different purposes need different decks: an investor deck (problem, solution, market, traction, business model, competition, team, the ask and use of funds), a short demo-day or pitch-event deck (a few slides for a timed pitch), a grant or incubator application deck (KSUM and other programmes look at the idea, stage, team and how the money will be used), a lender or bank deck (repayment ability, cash flows, security), a sales deck for clients (their problem and your solution, proof, process), and a one-page summary sent before a meeting. Investors often see the deck before meeting you, so the story should be clear in a few slides. Numbers in the deck must match the financial projections and the data room; inflated traction loses trust. NEVER promise funding, an investor, selection, a grant or any result, and never state a price or fee."""
FACTS_CAP = """A cap table shows who owns how many shares (founders, investors, ESOP pool) and how that changes after each round. It must match the company's own records: share certificates or demat records, the register of members, and the filings with the ROC for every share issue and transfer (for example the return of allotment, form PAS-3, after shares are allotted). Investors check that the cap table matches these records during due diligence; mismatches are a common red flag. Under MCA rules (Rule 9B, PAS Rules), private companies other than small companies must issue and transfer securities only in demat form (the deadline was extended to 30 June 2025), and must demat promoters' and directors' holdings before a new issue; small companies are exempt. Dilution: each new round reduces existing holders' percentage. Promises of shares to early helpers or advisers should be written down and approved properly. NEVER state a company value or a price or fee, and never promise funding."""
FACTS_ESOP = """An ESOP gives employees the option to buy company shares later at a fixed price. Private companies issue ESOPs under Section 62(1)(b) of the Companies Act, 2013 and Rule 12 of the Share Capital Rules, with shareholders' approval by special resolution. There must be at least one year between grant and vesting. Normally promoters and directors holding more than 10% cannot get ESOPs, but a DPIIT-recognised startup can grant them to such people for up to 10 years from incorporation. Tax: when an employee exercises the option, the difference between the share's fair value and the exercise price is taxed as salary (a perquisite); when the shares are sold later, capital gains tax applies. Employees of eligible startups with the Inter-Ministerial Board certificate (Section 140 of the Income-tax Act, 2025, earlier 80-IAC) can defer the tax at exercise; DPIIT recognition alone is not enough. ESOP pools reduce founders' percentage and appear in the cap table investors check. NEVER promise the value of options, a payout, a valuation or tax savings, and never state a price or fee."""
FACTS_CONTRACT = """Key business contracts: client or service agreements, vendor and supplier agreements, employment and consultant agreements, rent or lease agreements, and distributor or franchise agreements. A good contract covers: the parties, scope of work or goods, price and payment terms, delivery and timelines, who owns the work (IP), confidentiality, liability limits, termination, and how disputes are resolved. In Kerala, agreements are governed by the Kerala Stamp Act, 1959: an agreement that is not properly stamped can be refused as evidence until the deficit duty and a penalty are paid; e-stamping is available. Some documents (such as leases above a certain term) must also be registered. Messages and emails can help prove a deal but a signed written contract is far stronger. Investors check key customer and vendor contracts during due diligence. NEVER promise the outcome of a dispute or recovery of money, never give a stamp duty amount unless it's from the official schedule, and never state a price or fee."""
FACTS_INC = """Incubation is not the same as funding. Many incubators give no cash but give other benefits: workspace, mentors, lab or Fab Lab access, investor connects, cloud credits, legal and compliance help, support letters for DPIIT and tax-holiday applications, and market access. Kinds: government and academic incubators (DST NIDHI-TBIs, IIT / IIM / NIT incubators, BIRAC BioNEST), Atal Incubation Centres (the AIM grant goes to the incubator, not to the startup), KSUM incubators and IEDCs in Kerala, corporate incubators and accelerators (may want pilots, exclusivity or first look), private accelerators (usually invest for equity), and virtual programmes. Some incubators take a small equity stake for incubation services and more for any seed money: read the incubation agreement for the equity %, whether it's shares or a convertible, IP ownership (IP should stay with the startup), exclusivity or first right on your next round, lock-in and exit, monthly fees, grant clawback, board or veto rights. Some grants and schemes only reach you through an incubator (for example NIDHI-PRAYAS through PRAYAS centres, BIRAC BIG through partner incubators). The Startup India Seed Fund Scheme stopped taking new startup applications on 31 May 2026. Startup India Fund of Funds invests through SEBI-registered funds and is not a grant; startups can't apply to it directly. Grants come with conditions: milestones, tranches, utilisation certificates, the founder's own margin money, limits on what they can pay for (usually not founder salaries or rent), and return of unused money. Some schemes are loans or equity, not grants (KSUM seed fund is a soft loan). NEVER promise selection, a grant, funding or an amount, never state an amount above an official 'up to' limit, never say a scheme is open without checking the live call, and never state a price or fee."""
FACTS_CLAUSE = """Clauses that commonly hurt small businesses: vague scope ('build an app' with no deliverables or acceptance criteria); no payment dates or late-payment interest (registered micro and small suppliers must be paid within the agreed time, never more than 45 days, or 15 days with no written agreement, and late payment carries compound interest at three times the RBI bank rate under the MSMED Act, whatever the contract says); one-sided termination with no payment for work done; unlimited liability or indemnity (cap it, usually to fees paid, and exclude indirect losses); IP left with the developer or vendor (assign all IP and source code to the company on payment); auto-renewal with a long notice window; exclusivity with no sales target; post-termination non-competes (an agreement restraining someone from a lawful trade is void to that extent under Section 27 of the Indian Contract Act, except on sale of goodwill; restraints during the contract are generally fine; Delhi High Court, Varun Tyagi v. Daffodil Software, 2025); arbitration seat in a far-away city; no dispute-resolution steps; missing confidentiality; 'penalty' figures (under Section 74 courts award reasonable compensation up to the stated amount, not automatically the full figure). An unstamped agreement is not void, but courts won't admit it as evidence until the duty and a penalty are paid (Supreme Court, 7 judges, Dec 2023); Kerala offers e-stamping. Electronic contracts and Aadhaar eSign are valid under the IT Act, with exceptions such as wills and property sale. Investor terms to understand: liquidation preference (1x non-participating is founder-friendlier than participating), anti-dilution (full ratchet hurts founders far more than broad-based weighted average), drag-along (needs a minimum price and thresholds), tag-along, founder vesting and good / bad leaver, reserved matters and vetoes, ROFR timelines, board control, and put options (avoid personal founder liability). Leases and franchises: lock-in with rent for the rest of the term, yearly escalation, deposit refund terms, royalty on gross sales, no territory protection. NEVER say a template is court-proof or 100% enforceable, never say non-competes are always void, never state a stamp duty amount or an interest rate figure, never promise the outcome of a dispute, and never state a price or fee; this is general information, not legal advice for a specific case."""
FACTS_SWEAT = """Giving equity instead of paying is often the most expensive way to pay. Risks: giving too much too early; no vesting, so someone who leaves after a few months keeps a big stake; the code, designs, GitHub, cloud, domain and App Store / Play Store accounts held in the developer's or agency's name; IP never assigned to the company (fails investor due diligence); 'dead equity' with people no longer involved, which worries investors; disputes over what the work was worth; and tax for the person who receives shares. Legal routes in India: sweat equity under Section 54 of the Companies Act and Rule 8 can be issued only to employees and directors, with a special resolution and a registered valuer's report, within limits (startups have higher limits for 10 years from incorporation), and is locked in for 3 years; a 3-year lock-in only stops selling, it is not vesting. ESOPs are only for employees and directors, not outside agencies. For an outside developer or agency the route is usually a properly valued share issue with the right approvals, or cash plus a smaller vesting stake, or a convertible arrangement, or a contract-based upside (phantom equity). Angel tax (Section 56(2)(viib)) no longer applies from AY 2025-26, but the person receiving shares can still be taxed. Non-resident recipients need FEMA compliance. Protective terms: vesting with a cliff or milestone vesting (MVP, launch, maintenance), present assignment of all IP to the company, repositories and accounts in the company's name with the founder as admin, good-leaver / bad-leaver and buy-back of unvested shares, confidentiality and non-solicit during the term (post-term non-competes on individuals are generally void), and a cap on advisor equity that vests only while they help. Is the person a real co-founder (full-time, long-term) or a vendor paid in equity? Treat them differently. NEVER say sweat equity can be issued to an outside agency, never say there's no tax, never give a 'standard' percentage, never state a company value or a price or fee."""
FACTS_STAFF = """Under the Labour Codes in force from 21 Nov 2025, employers must give employees appointment letters. A good staff agreement covers: role and reporting, pay and what counts as wages (allowances above 50% of pay are added back for wage calculations), working hours and leave, probation, notice period on both sides, confidentiality, assignment of all work and IP created on the job to the company, return of laptops, data and accounts on exit, non-solicitation of clients and staff during employment, and how disputes are handled. Consultants and freelancers need a separate consultant agreement (not an appointment letter) with scope, payment and IP assignment. Post-employment non-compete clauses are generally void under Section 27 of the Indian Contract Act (Delhi High Court, Varun Tyagi v. Daffodil Software, 2025, also set aside a post-employment non-solicit), so protect the business through confidentiality, IP assignment and restrictions during employment instead. Training bonds or 'pay us if you leave' clauses are not automatically enforceable for the full figure; under Section 74 courts allow only reasonable compensation, for example actual training costs. Agreements should be properly stamped. Shops and Establishments registration and PF / ESI rules apply separately. NEVER promise that a clause will be enforced, never state a stamp duty amount, salary figure or our price or fee; disputes go to a labour-law professional."""
FACTS_JOBSAFE = """Safe jobs: offer letters, PF and job agreements (owner's TEST niche, 1 Dec night: mostly for employers / B2B, a small
part for job seekers; balanced, NO blame or hate on employers, never name or accuse any company or person). Every employee
must get an appointment letter (Labour Codes, from 21 Nov 2025): role, pay and split, hours, probation, notice, any bond.
Allowances above 50% of pay are added back to wages. An employer that deducts PF must deposit it; employees check deposits in
the EPFO passbook with their UAN (online or UMANG app) and can complain on EPFO's grievance portal (EPFiGMS). Post-employment
non-compete clauses are generally void in India; training bonds usually hold only for a reasonable amount tied to real training
cost, not as a penalty. Wages due on exit within two working days (Code on Wages). Red flags: a fee to get a job, company
details you can't verify, pressure to sign the same day, original certificates kept without a written receipt. Employers who
get this wrong face disputes, PF recovery with interest and damages, and lost trust. Not final legal advice; never our fee."""
FACTS_HIRE = """Hiring employees (our advisory; topic added 1 Dec; checked against Labour Codes sources). Write the role: tasks, skills,
hours, place, pay band, reporting. Find people via referrals, job portals, LinkedIn, campus cells, local groups. Same questions
for every candidate + a short job-related task; ask what they did, not what they would do. References; background checks only
with the candidate's written consent. Labour Codes (from 21 Nov 2025): appointment letter for every employee; allowances above
50% of pay are added back to wages; the Code on Wages bars gender discrimination in recruitment and in wages for the same work;
fixed-term employment allowed with parity in pay and benefits, gratuity after one year for fixed-term staff. 10+ employees:
ESIC and a POSH Internal Committee; 20+: EPF. Shops Act registration. Written onboarding and probation. Never our fee."""
FACTS_INTERN = """Interns and apprentices (our advisory; topic added 1 Dec; NAPS checked on myscheme.gov.in / msde.gov.in). Internship
letter: duration, hours, stipend if any, learning plan and mentor, confidentiality, ownership of work / IP, completion certificate.
Long full-time regular work by an 'intern' can be treated as employment: pay fairly, no free labour. Colleges often need an
internship letter and certificate. Apprentices: Apprentices Act, contract on the apprenticeship portal, employer pays at least
the prescribed stipend; under NAPS the government shares 25% of the stipend, up to Rs 1,500 a month per apprentice, by direct
transfer to the apprentice, subject to scheme conditions. Interns count toward the 10-person POSH Internal Committee threshold.
Never promise jobs or stipend support; never state the prescribed stipend amounts (they were revised in 2025-26)."""
FACTS_TEAM = """Running a team (our advisory; topic added 1 Dec). Written HR policies (hours, leave, attendance, conduct, devices,
data). POSH Act applies to every workplace; 10 or more employees (interns, part-time counted) -> Internal Committee mandatory,
led by a senior woman with an external member; failing to form it: fine up to Rs 50,000. Regular reviews; document warnings;
fair process (tell the issue, chance to explain) before termination. Notice terms from the appointment letter. Code on Wages
s.17(2) (from 21 Nov 2025): wages due on resignation, removal, dismissal or retrenchment paid within two working days; gratuity
and some other dues follow their own timelines. Gratuity: 5 years continuous service (permanent), 1 year (fixed-term). Relieving
and experience letters; recover laptop, data and account access on the last day. Never our fee; disputes to a labour lawyer."""
FACTS_PRICE = """Pricing (our advisory; topic added 30 Nov; this topic MAY use price words to TEACH pricing, never to state our fees
or a price for the viewer's business). Count every cost: stock or materials, own time, rent and bills, packing and delivery,
payment gateway and marketplace charges, returns, GST. Cost-plus = cost + margin; value-based = what the result is worth to the
customer; competitor prices are a check, not the answer. Margin = profit / selling price; markup = profit / cost (a 50% markup
is about a 33% margin). Say whether a price includes GST; a registered business's invoice must show GST. Packaged goods must
show the MRP inclusive of all taxes and must not be sold above it (Legal Metrology rules). Shops and distributors need their
own margin: work back from the shelf MRP. Discounts must stay above cost. Raise prices with notice and a reason. Examples use
percentages, never rupee prices."""
FACTS_B2B = """B2B deals and collaborations (our advisory; topic added 30 Nov). Before finalising: check the other business (GSTIN
via the GST portal's taxpayer search, company / LLP details on the MCA portal, references); a written agreement signed by both
(WhatsApp alone causes disputes) covering exact scope and deliverables, price and payment terms with milestones and advance,
delivery dates and delay consequences, ownership of work and IP, confidentiality (NDA if ideas or data are shared), exclusivity
only if both agree and time-limited, termination and notice, dispute resolution and place. An MoU or letter of intent is often
not binding unless it says so: don't start full work on an MoU alone. Stamp agreements as the state's stamp law requires.
GST-compliant invoices if registered; check whether TDS applies. Udyam micro / small suppliers must be paid within the agreed
time, never more than 45 days (15 days with no written agreement), or the buyer owes interest; MSME Samadhaan portal for delays.
Collaborations: who invests what, who invoices the customer, how revenue / profit is split and calculated, what happens if one
side leaves. Not final legal advice; complex deals go to a lawyer. Never state our fee."""
FACTS_GTM = """Go-to-market (GTM) plan (our advisory; topic added 29 Nov evening). Good practice, not law: who exactly the first
customer is (one niche, one city or one type of business); the one problem you solve for them; where they already spend time
and how they buy; ONE main channel to test first (WhatsApp and Instagram, a Google Business Profile for local search,
referrals, direct calls to businesses, distributors or retailers, online marketplaces). Price from the value to the customer
and your margin, and test it; distributors and shops need a margin of their own, so work back from the shelf price. Track
what it costs to win each customer against what that customer brings over time (repeat orders); stop channels that don't
pay back. First sales are usually founder-led: the founder sells by hand, learns the objections, then writes the sales
script. Launch small, in one place, before spending on ads everywhere. Investors and banks expect a GTM section in pitch
decks and project reports. NEVER quote market sizes, conversion rates, ad costs or other statistics; never promise sales,
customers, leads or results; never state our fee."""
FACTS_LEAN = """Lean validation (our advisory; topic added 29 Nov evening; different from idea = validating BEFORE starting: lean
is running experiments, MVPs and pivot decisions). Find the riskiest assumption (will people pay? can we reach them? can we
deliver?) and test it cheaply before building more. Build-measure-learn: build the smallest test, measure real behaviour,
decide. An MVP (minimum viable product) is the smallest thing that tests the assumption, not a cheap version of the full
product: a landing page or WhatsApp catalogue taking pre-orders or a waitlist; a 'concierge' service done by hand; a
'Wizard of Oz' test (looks automatic, people do the work behind it); a pilot with a few customers. Decide the pass mark
before the test. In customer interviews ask what people did in the past and what they paid, not whether they 'would buy';
compliments are not evidence. Payment, pre-orders and repeat use are the strongest signals. After each test: continue,
change one thing, or pivot (change the customer, the problem or the channel, keeping what you learned). Pre-payments need
clear refund terms and honest delivery dates. NEVER quote failure-rate statistics; never promise success or funding;
never state our fee."""
FACTS_RAISE = """Know your stage first: bootstrapping (own money and revenue), friends and family, grants and incubator support (KSUM, the Kerala Startup Mission, is the Kerala government's startup agency; DPIIT recognition is the central government's startup certificate), pre-seed (idea or prototype to first product or MVP, the minimum viable product), seed (early users or revenue, finding product-market fit), pre-Series A or bridge rounds (between seed and A), Series A (a repeatable business model with growing revenue, usually venture capital funds), Series B, C and later (scaling across markets), venture debt (loans to funded startups), and pre-IPO and IPO (listing on a stock exchange; SME platforms exist with their own SEBI eligibility rules). Signs of your stage: what you have built, how many paying customers, revenue and growth, and the team. Raise for the next milestone, with a clear use of funds: how much, for what, by when, and what it proves for the next round. The ask must be the same everywhere: if the deck says one figure and the founder says a smaller one, investors lose trust; if you raise in stages, show each stage's milestone in the deck. Preparation by stage: pitch deck, financial projections, valuation (a registered valuer's report is needed when shares are issued on a preferential basis), cap table, data room with incorporation papers, filings, agreements and IP; term sheet, then due diligence, then the share subscription agreement (SSA) and shareholders' agreement (SHA). Compliance when shares are issued: board and shareholder approval (a special resolution, filed with the ROC, the Registrar of Companies, in form MGT-14), a private placement offer letter (PAS-4), the return of allotment (PAS-3) within the time limit, updated register of members, demat where it applies, and for a foreign investor FEMA pricing and the FC-GPR filing with RBI within 30 days of allotment. Equity investors buy a share and take the risk with you; they are not promised a fixed return or guaranteed buyback, and offering one turns it into something else that needs different paperwork and advice. Instruments: equity shares, compulsorily convertible preference shares (CCPS), and convertible notes: a DPIIT-recognised startup can take a convertible note of Rs 25 lakh or more in a single tranche from a person, convertible or repayable within ten years, without it counting as a deposit. Raising from your community or many people at once is regulated: a private placement offer can go to at most 200 persons in a financial year (excluding qualified institutional buyers and ESOP employees), identified by the board; anything wider is a public offer. Market size: a bottom-up count of real customers you can reach convinces more than 'a huge industry, we take 1%'. Comparing yourself to a famous app ('Uber for X') helps people understand, but investors still ask what is different and why now. Dilution: every round reduces existing holders' percentage; keep enough for later rounds and an ESOP pool. NEVER promise funding, an investor, a valuation, a return, an exit or a timeline, never state a price or fee, and explain every abbreviation (KSUM, DPIIT, ROC, MVP, SHA, CCPS) in plain words the first time."""
FACTS_FUNDFIT = """Equity means giving a share of the business, and of every future profit, for as long as the investor holds it; a loan is repaid with interest and then it's over. For a steady, profitable business that needs money for stock, fit-out or expansion, a loan or working-capital limit (cash credit, overdraft) is often cheaper than giving equity, even if the interest rate looks high; compare the interest with the share of profit you would give away. Equity investors usually look for businesses that can grow many times and give them an exit; a single well-run shop may suit loans better. Collateral-free loans: under the CGTMSE credit guarantee scheme (Ministry of MSME and SIDBI), member banks and lenders give eligible micro and small enterprises loans without collateral or third-party guarantee; the guarantee ceiling was raised from 5 crore to 10 crore from 1 April 2025; approval is the bank's decision. Buying stock on credit has a hidden cost: suppliers' credit prices or lost cash discounts can cost more than a working-capital loan; work it out before choosing. A partnership firm has no shares: an investor would have to join as a partner (sharing liability under the partnership) or the business must first become an LLP or private limited company; every partner's consent matters. Schemes: PMEGP is mainly for setting up new units; check eligibility before planning expansion on it; returnee schemes such as NORKA's have their own rules. Importing stock directly (for example from China) needs an IEC and brings customs duty and product rules. A project report prepared properly is reused for banks, schemes and investors. NEVER promise a loan, sanction, subsidy, interest rate or investor, never state a rate or amount unless official, and never state a price or fee."""
FACTS_DR = """Data rooms are used for: investor fundraising (each round), bank and NBFC loans, selling the company or a stake (M&A), bringing in a strategic or joint-venture partner, large grants and incubator due diligence, and big client or government tenders; each needs a different depth. Investor data room (our service, 28 Nov): a secure, organised online folder that investors, lenders or buyers review
during due diligence. Usual contents: incorporation documents (certificate of incorporation, MOA, AOA, PAN), cap table and share
records, shareholder / co-founder / key agreements, financial statements and bank statements, financial projections and the
business model, tax and compliance records (GST returns, income tax, ROC filings), IP such as trademarks, key customer and vendor
contracts, team details and ESOPs, the pitch deck. Missing or messy documents slow due diligence and raise red flags (pending
ROC or GST filings, no signed co-founder agreement, a cap table that doesn't match share records, no projections, brand not
protected). Our team sets up the data room AND prepares whatever is missing: company registration if not registered,
projections, valuation, agreements, pending filings. NEVER promise funding, an investor, a valuation figure, a timeline or
any outcome; never state a price or fee."""
FACTS_PG = """Payment gateway (checked 27 Nov 2026 against Razorpay's public KYC docs, Master KYC from 1 Jan 2026): every online
payment gateway in India runs KYC on the business before live payments (RBI / PMLA rules); documents depend on the business
type: proprietor = identity + address proof, a business proof and bank details; private limited company = company PAN,
incorporation record (CIN), MOA and AOA (newly asked from Jan 2026), board resolution or authorisation, owner (UBO)
declaration for holders above 10%, signatory KYC; settlement bank account in the business's name; the name must match
on PAN, bank and registration or activation is delayed / rejected; existing CKYC records can make activation faster,
otherwise video KYC; website policy pages are no longer needed at onboarding at some major gateways, but website / app
details are commonly asked. Never name a gateway's fees or promise activation; don't recommend one gateway."""
FACTS_WEB = """Tech development (OUR service, widened 28 Nov): we build websites, mobile apps, software for a team, MVPs and
automations for startups and businesses. Why us instead of a plain developer: we understand the business (customers, revenue,
compliance, payments, investors) and build what moves it, not just what was asked. Clients can pay in monthly parts until the
total is paid; the amount depends on the project and the team quotes on a call. NEVER state a price, an instalment amount, a
timeline or a delivery date; never promise rankings, users, sales, funding or any result. Good practice: start with the
smallest version that solves the main problem (MVP); mobile-friendly; a domain in the business's name; clear contact details;
fast loading; payment gateways commonly ask for website / app details during KYC; terms, privacy and refund pages build trust.
An Instagram page alone can be lost (hacked, banned); a website or app is yours."""
FACTS_IEC = """IEC: 10-digit Import Export Code from DGFT linked to the business PAN; needed to import or export goods (customs and
banks ask); one per PAN; never expires but must be updated online every year between April and June or it is
deactivated; not needed for personal-use imports.
Services (checked 27 Nov 2026, DGFT / FTP 2023): for exporting services an IEC is required only when the service provider takes
benefits under the Foreign Trade Policy (or deals in specified services / technologies); under FTP 2023 the IEC must be held ON THE
DATE the service is rendered to claim those benefits, so get it before billing foreign clients, not when claiming. The old Service
Exports from India Scheme (SEIS, duty credit up to 7% of net foreign earnings) was discontinued under FTP 2023: never say service
exporters get a 7% or cash incentive today. High export performers can be recognised as Status Holders (privileges) under FTP 2023.
IMPORT CLEARANCE (added 1 Dec from an anonymised call: a clothing brand got an IEC, imported fabric from China, and at arrival faced extra steps nobody had told her about, with delays and extra cost). The IEC is only the start. BEFORE ordering: find the correct HS code of the goods; work out the total landed cost: Basic Customs Duty (BCD) + Social Welfare Surcharge (10% of BCD) + IGST on (value + BCD + surcharge), plus any anti-dumping or safeguard duty notified for that product from that country (some Chinese textiles and yarns have them), plus freight, insurance, customs broker, port and transport charges; check whether a BIS Quality Control Order covers the product (some textile items such as certain polyester yarns are covered; the list changes often, so check at the time of ordering); be GST-registered to claim credit for the IGST paid at customs. Clearance: a Bill of Entry is filed on ICEGATE, usually through a licensed customs broker, by the end of the day before the ship or aircraft arrives (it may be filed up to 30 days in advance); late filing attracts per-day charges, and goods waiting at the port pile up storage and container charges. Keep the commercial invoice, packing list and bill of lading / airway bill matching each other. Goods packed for retail sale need Legal Metrology labels (importer's name and address, MRP and other details). Never state duty rates as fixed for a product (they depend on the HS code and current notifications); never promise clearance times or our fee."""
FACTS_NDA = """NDA: enforceable contract in India if properly drafted and stamped per the state's stamp law; one-way or mutual;
define confidential information, exclusions (already public, independently developed), duration and remedies such as
an injunction; cannot protect what is already public; many investors don't sign NDAs at pitch stage."""
FACTS_CFA = """co-founder agreement: equity split, vesting (a common practice is 4 years with a 1-year cliff), roles and decisions,
all IP assigned to the company, leaver/buy-back of unvested shares, dispute resolution; post-exit non-compete is
generally not enforceable in India but confidentiality and non-solicit can be; mirror the share rights in the SHA and
articles. Never decide the split.
Partner disputes (checked 27 Nov 2026 against the primary texts; GENERAL INFORMATION ONLY):
- LLP Act 2008 s.23(1): partners' mutual rights and duties are governed by the LLP agreement; s.23(4): on any matter the
  agreement does not cover, the First Schedule applies. First Schedule defaults: partners share capital, profits and
  losses equally (para 2); no new partner without the consent of all partners (para 7); decisions by a majority in number
  of partners, one vote each, and no change in the nature of business without all partners' consent (para 8); each
  partner must give true accounts and full information to any partner (para 10); a partner who, without consent, runs a
  business of the same nature competing with the LLP must account for and pay over its profits (para 11), and must
  account for any benefit from using the LLP's property, name or business connection (para 12); disputes between partners
  arising out of the LLP agreement that cannot be resolved under it are referred to arbitration under the Arbitration
  and Conciliation Act 1996 (para 14). These are LLP rules only: for a company or a partnership firm, never quote them.
  Sources: LLP Act text (Govt copy) https://mumbaiport.gov.in/writereaddata/linkimages/0944308551.pdf ; s.23(1),(4) and
  para 14 as quoted by the Karnataka High Court, Maverick Motors LLP v Rohith Murthy, CMP 34/2025, 31 Oct 2025
  (NC 2025:KHC:43884); India Code: https://www.indiacode.nic.in/handle/123456789/2023
- Arbitration and Conciliation Act 1996 s.9: before, during or after arbitral proceedings (before the award is enforced)
  a party may ask a COURT for interim measures, e.g. preservation or interim custody of goods, detention / preservation /
  inspection of property in dispute, securing the amount, an interim injunction or a receiver; once the tribunal is
  formed the court normally leaves it to the tribunal (s.9(3)). s.17: the ARBITRAL TRIBUNAL can order the same kinds of
  interim measures during the proceedings, and its order is deemed an order of the court and enforceable under the CPC as
  if it were a court order (s.17(2)). Source: https://thc.nic.in/Central%20Governmental%20Acts/Arbitration%20and%20Conciliation%20Act,%201996..pdf
- Breaking an injunction: CPC Order 39 Rule 2A: the court MAY order the property of the person who disobeyed to be
  attached and MAY order civil prison up to 3 months (Supreme Court, Samee Khan v Bindu Khan, 1 Sep 1998, quoting the
  rule: https://api.sci.gov.in/jonew/judis/13037.pdf); wilful disobedience of a court order is civil contempt
  (Contempt of Courts Act 1971 s.2(b); punishment s.12: https://www.highcourtchd.gov.in/hclscc/subpages/pdf_files/6.pdf).
  Always "may": the court decides; never say it WILL happen.
- Changing your advocate: a party may engage another advocate; the earlier appointment ends with the court's leave by a
  writing signed by the client or the advocate (CPC Order III Rule 4(2)); the new advocate comes on record with the former
  advocate's consent or the court's leave (High Court rules, e.g. https://www.highcourtchd.gov.in/sub_pages/left_menu/Rules_orders/high_court_rules/Vol-V--PDF/chap6partBV5.pdf rule 11).
- What to keep ready (general good practice): the LLP / partnership / co-founder agreement, copies of every order,
  minutes and messages with dates, bank statements, a list (and photos) of the firm's assets and stock.
NEVER give legal advice on a specific case and never predict an outcome: say a lawyer must look at the documents (our team
can connect them with a lawyer). Never say the police or a court WILL do something, never criticise the police or a
lawyer, never a fee."""
FACTS_FP = """financial projections: investors, banks and grant panels ask for them; 3 years, month by month for year 1; revenue
drivers (customers, price, growth), costs and hiring, P&L, cash flow, break-even, written assumptions; realistic and
tied to traction (inflated numbers lose trust); banks may ask for a project report for loans. NEVER mention our fee."""
FACTS_VAL = """company valuation: needed when raising investment, issuing ESOPs, transferring shares, a founder/partner exits,
buy-backs, mergers, and for NRI/foreign investment (shares not below fair value by an accepted method, certified by a CA,
SEBI-registered merchant banker or cost accountant); preferential allotment of shares needs a registered valuer's report;
methods: discounted cash flow, comparable companies/deals, net asset value; early startups lean on comparables and
projections; a valuation is for a specific purpose and date. Early-stage (no revenue): based on projections, market potential and
business model; a CA's valuation can support early investor discussions and pitching, while formal share issues may need a
registered valuer or SEBI-registered merchant banker depending on the case; a report is usually treated as current only for a few
months and needs updating as the business progresses (depends on purpose). NEVER state a value or our fee."""

# 6 Dec (owner): a tips-and-tricks CATEGORY for business and startup people (practical founder advice, not a registration service),
# so people who like such content follow too. Value only: no selling, no prices, no promises.
FACTS_HACKS = """ONLY these evidence-backed tips may be used (owner, 6 Dec: every tip must have proof; nothing else, no invented tips).
Name the source in the reel or caption when you use its number.
1. Reply to every enquiry fast, within the hour if possible: a Harvard Business Review study (2011) of 1.25 million sales leads found firms that responded within an hour were nearly 7 times as likely to qualify the lead as firms that waited even an hour longer, and over 60 times as likely as firms that waited 24 hours or more.
2. Talk to real customers before you build or stock up: in CB Insights' study of failed startups, "no market need" was the most cited reason (42% of post-mortems in the 2014 study).
3. Watch cash every week and build a cash buffer: running out of cash was the second most cited reason in the same CB Insights study (29%); the JPMorgan Chase Institute (2016, 600,000 small businesses) found the median small business holds only about 27 days of cash buffer, restaurants about 16 days.
4. Keep the customers you have: Bain & Company research (Frederick Reichheld, cited in Harvard Business Review) found a 5% increase in customer retention increases profits by 25% to 95%.
5. Get paid on time as a micro or small supplier: under section 15 of the MSMED Act, 2006, buyers must pay Udyam-registered micro and small suppliers within the period agreed in writing, never more than 45 days from acceptance, and within 15 days if nothing is agreed in writing; late payment carries compound interest at three times the RBI bank rate (section 16); new delayed-payment claims go to the Ministry of MSME's online portal (MSME ODR, which replaced Samadhaan for new cases in Oct 2025).
6. Put payment terms in writing: it sets the payment period (see 5) and is your proof if a dispute comes.
7. Keep a separate business bank account: widely recommended by banks and business bodies because it keeps records clean for tax time and loans, and for a company or LLP keeps business money apart from personal money.
RULES: no other tips; no invented success stories presented as real (examples must be clearly hypothetical: "say a home baker in Kochi..."); say "a study found", never "guaranteed"; no prices, fees or promises."""
