# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt251', 'veg_family', 'A', 'ferry', '3 കാര്യം: ബോട്ടിലെ ഭക്ഷണം ഉറപ്പാക്കാൻ', [('A', 'wide', 'ടോണീ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'മീരേ, ആദ്യം തന്നെ വെജ് ആണോ നോൺ വെജ് ആണോ എന്ന് കൃത്യമായി പറയുക.'), ('A', 'A', 'മെനുവിൽ എന്തൊക്കെ ഐറ്റംസ് ഉണ്ടെന്ന് ചോദിക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, കരിമീൻ ഉണ്ടോ എന്നും കുട്ടികൾക്ക് പറ്റിയ ഭക്ഷണമാണോ എന്നും ചോദിക്കണം.'), ('V', 'V', 'പിന്നെ ഈ പറഞ്ഞ കാര്യങ്ങളെല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ പേടിക്കേണ്ടല്ലോ.')],
 'ഭക്ഷണം നേരത്തെ\nചോദിച്ചുറപ്പിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇതാ. ബുക്കിംഗിന് മുൻപ് ഇത് കൃത്യമായി ചോദിക്കുക.',
 cap_en='Here are 3 tips to ensure good food on your houseboat trip. Always confirm your preferences in writing before booking. What is your must-have travel food?',
 cap_mg='Houseboat food-il shraddhikkaam ee 3 karyangal. Booking-nu munpu menu chodichu urappu varuthunno? Ningalude ishta food ethaanu?')

