# shoot: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht161', 'content_creator', 'A', 'ferry', '3 കാര്യം: ഹൗസ്ബോട്ട് കണ്ടന്റ് ഷൂട്ട്', [('A', 'wide', 'ടോണീ, ബോട്ടിൽ കണ്ടന്റ് ഷൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'മീരേ, ലൈറ്റ് ലഭിക്കുന്ന സമയം, ഡ്രോൺ അനുമതി, സുരക്ഷ എന്നിവ നോക്കണം.'), ('A', 'A', 'എല്ലാ നിബന്ധനകളും ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കണം.'), ('V', 'wide', 'കാര്യങ്ങൾ വാട്സ്ആപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുക.')],
 'ചോദ്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ\nകണ്ടന്റ് മികച്ചതാക്കൂ', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ഷൂട്ടിംഗിന് മുൻപ് ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ: കൃത്യമായ ലൈറ്റിംഗ് സമയം, ഡ്രോൺ അനുമതികൾ, ബോട്ട് സുരക്ഷ. കൂടുതൽ വിവരങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ചു വാങ്ങൂ. കണ്ടന്റ് ക്രിയേറ്റ് ചെയ്യുന്നവർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='3 things for content creators on an Alleppey houseboat: check light timing, verify drone permissions, and prioritize deck safety with the operator. Send this to a creator friend.',
 cap_mg='Alleppey houseboat shoot-inu munpu nokkendha 3 karyangal: light timing, drone permissions, safety. Creator friends-inu ithu share cheyyoo.')
