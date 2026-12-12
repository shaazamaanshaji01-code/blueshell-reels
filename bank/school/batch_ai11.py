# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd047', 'pta_planner', 'A', 'office', 'പിടിഎ മീറ്റിംഗിൽ പറയാത്ത ചില കാര്യങ്ങൾ', [('A', 'wide', 'രാഹുലേ, യാത്രയ്ക്ക് മുൻപ് പല കാര്യങ്ങളും വിട്ടുപോകും'), ('V', 'V', 'നേഹേ, എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'കുട്ടികളുടെ എണ്ണവും ലൈഫ് ജാക്കറ്റും ഉറപ്പാക്കണം'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക')],
 'എല്ലാം എഴുതിവാങ്ങുക\nസുരക്ഷിതമായി യാത്ര ചെയ്യുക', topics.CTAS['school'][0], theme='new',
 cap_ml='പിടിഎ വഴി സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാന വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. സുരക്ഷയ്ക്ക് ആണ് ഏറ്റവും മുൻഗണന. ഈ വിവരം മാതാപിതാക്കളോട് പറയാറുണ്ടോ?',
 cap_en='Get all trip details in writing via WhatsApp when planning through PTA. Safety comes first. Do you share these details with parents?',
 cap_mg='PTA vazhi trip plan cheyumbol ella detailsum WhatsApp-il vangi vakkuka. Safety aanu mukhyam. Ningal ithu cheyyarundo?')

duo('sct048', 'tuition_centre', 'A', 'home', '3 കാര്യം: ട്യൂഷൻ ട്രിപ്പ് സുരക്ഷിതം', [('A', 'wide', 'അരുണേ, ട്യൂഷൻ കുട്ടികളുമായി യാത്ര പോകുമ്പോൾ'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റും കുട്ടികളുടെ മേൽനോട്ടവും പ്രധാനം'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും ഓപ്പറേറ്ററോട് ചോദിച്ചുറപ്പിക്കുക')],
 'സുരക്ഷ പ്രധാനം\nശ്രദ്ധയോടെ യാത്ര', topics.CTAS['school'][0], theme='tip',
 cap_ml='ട്യൂഷൻ സെന്ററിൽ നിന്ന് കുട്ടികളുമായി യാത്ര പോകുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർമ്മിക്കുക. സുരക്ഷയാണ് ഏറ്റവും പ്രധാനം. ഈ റീൽ നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കാമോ?',
 cap_en='Remember these three things when planning a tuition centre trip. Safety is key. Can you share this reel with your friends?',
 cap_mg='Tuition centre trip pokumbol ee moonu karyangal sradhikkuka. Safety mukhyam. Ee reel friendsnu ayachukodukkamo?')
