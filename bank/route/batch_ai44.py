# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd182', 'village_life', 'A', 'canal', 'കടലിനേക്കാൾ താഴെയുള്ള പാടങ്ങൾ കാണണോ?', [('A', 'wide', 'സുനിലേ, കുട്ടനാട്ടിലെ കടലിനേക്കാൾ താഴെയുള്ള ആ പാടങ്ങൾ ഹൗസ്ബോട്ടിൽ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും, ആലപ്പുഴയിലെ ചില പ്രത്യേക റൂട്ടുകളിൽ പോയാൽ ഈ കാഴ്ചകൾ കാണാം.'), ('A', 'A', 'എല്ലാ ബോട്ടും ഈ പാടങ്ങളുടെ അടുത്തുകൂടി പോകുമോ?'), ('V', 'wide', 'ഇല്ല, റൂട്ട് അനുസരിച്ചാണ് കാഴ്ചകൾ മാറുന്നത്. വലിയ കായൽ മാത്രമാണോ അതോ പാടശേഖരങ്ങൾ ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'വെള്ളം കുറഞ്ഞ സമയമാണെങ്കിൽ ചിലപ്പോൾ വലിയ ബോട്ടുകൾക്ക് അങ്ങോട്ട് പോകാൻ കഴിയില്ല.'), ('A', 'wide', 'എന്നാൽ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് റൂട്ട് മാപ്പ് എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും.')],
 'റൂട്ട് മാപ്പ് \nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='കടൽ നിരപ്പിനേക്കാൾ താഴെ കൃഷി ചെയ്യുന്ന കുട്ടനാടൻ പാടങ്ങൾ കാണാൻ പ്രത്യേക റൂട്ടുകൾ ഉണ്ട്. നിങ്ങളുടെ ബോട്ട് ഈ വഴി പോകുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. ആലപ്പുഴയിലെ ഈ അത്ഭുതം കാണാൻ നിങ്ങൾ തയ്യാറാണോ?',
 cap_en='Want to see the famous paddy fields below sea level? Not all routes cover these areas. Ask your houseboat operator for a clear route map on WhatsApp before confirming. Have you seen this wonder of Kuttanad?',
 cap_mg='Kuttanadile paadangal kaanan prathyeka route undu. Ella boat-um ee vazhi pokilla. Booking-nu munpu route map chodichu vaanguka. Kuttanadile ee kazhcha kandittundo?')
