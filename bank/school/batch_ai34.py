# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sct151', 'pta_planner', 'A', 'office', '3 കാര്യം: സ്കൂൾ ടൂറിന് ഇത് അറിയണം', [('A', 'wide', 'രാഹുലേ, ബോർഡിങ് പോയിന്റ് ഏതെന്ന് ചോദിക്കണം.'), ('V', 'V', 'നേഹേ, സമയം കൃത്യമായി മനസ്സിലാക്കുക.'), ('A', 'A', 'പെർമിഷൻ ലെറ്റർ കരുതാൻ മറക്കരുത്.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങുക.')],
 'മുൻകരുതലുകൾ എടുക്കുക\nസന്തോഷത്തോടെ യാത്ര ചെയ്യുക', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ ടൂർ പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ബോർഡിങ് പോയിന്റും സമയവും പ്രധാനമാണ്. ഈ റീൽ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind while planning a school tour. Boarding point and time matter. Send this reel to friends.',
 cap_mg='School tour plan cheyyumbol ee 3 karyangal sradhdhikkuka. Boarding point um time um mukhyam aanu. Ithu friends-kku send cheyyoo.')

duo('scd152', 'tuition_centre', 'A', 'hotellobby', 'ട്യൂഷൻ ട്രിപ്പിൽ ഫുഡ് എങ്ങനെ കിട്ടും?', [('A', 'wide', 'ജെയ്സൺ, ആഹാരത്തിന്റെ കാര്യങ്ങൾ നേരത്തെ ചോദിക്കണം.'), ('V', 'V', 'നീതൂ, മെനു ഓരോ ബോട്ടിനും മാറും.'), ('A', 'A', 'ആവശ്യങ്ങൾ വ്യക്തമായി സംസാരിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'ചോദ്യങ്ങൾ ചോദിക്കുക\nവ്യക്തത വരുത്തുക', topics.CTAS['school'][0], theme='new',
 cap_ml='ട്യൂഷൻ ട്രിപ്പിൽ ഭക്ഷണത്തിന്റെ കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കണം. എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Ask about food details in tuition trips. Get everything in writing. Share this with others.',
 cap_mg='Tuition trip-il food details chodhichu manassilakkuka. Ellam writing-il vaanguka. Ithu share cheyyoo.')

duo('scd153', 'ncc_nss', 'B', 'park', 'എൻസിസി ട്രിപ്പിൽ അനുമതി എങ്ങനെ നേടണം?', [('A', 'wide', 'അനന്തു, സ്ഥാപനത്തിന്റെ അനുമതി പത്രം വേണം.'), ('V', 'V', 'ഗായത്രീ, ആരുടെയൊക്കെ പേര് നൽകണം?'), ('A', 'A', 'കൃത്യമായ ലിസ്റ്റ് കൈയിൽ കരുതുക.'), ('V', 'wide', 'എല്ലാ നിർദ്ദേശങ്ങളും പാലിക്കുക.')],
 'അനുമതികൾ നേടുക\nസുരക്ഷിതമായി യാത്ര ചെയ്യുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='എൻസിസി ട്രിപ്പിന് അനുമതി പത്രം ആവശ്യമാണ്. കൃത്യമായ ലിസ്റ്റ് നൽകുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Permission letter is required for NCC trips. Provide correct list. Send this to friends.',
 cap_mg='NCC trip-kku permission letter avashyam aanu. Correct list kodukkuka. Ithu friends-kku send cheyyoo.')
