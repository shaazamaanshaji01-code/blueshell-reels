# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt272', 'first_family_trip', 'B', 'home', '3 കാര്യം: ആദ്യ ബോട്ട് യാത്രയിൽ!', [('A', 'wide', 'അരുണേ, ആദ്യ ബോട്ട് യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ അറിയണം?'), ('V', 'V', 'സ്നേഹേ, റൂട്ടും ക്രൂയിസിങ് സമയവും ഓരോ ദിവസവും മാറാം.'), ('A', 'A', 'അത് മുൻകൂട്ടി അറിയാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ചെക്ക്-ഇൻ, ചെക്ക്-ഔട്ട് സമയങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'V', 'ഭക്ഷണ മെനുവും എസി സമയവും ഒപ്പം ചോദിക്കണം.'), ('A', 'wide', 'ഇനിമുതൽ എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങാം.')],
 'ആദ്യ യാത്രയ്ക്കായി\nവിവരങ്ങൾ എഴുതി വാങ്ങൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന കുടുംബങ്ങൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. റൂട്ടും സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. ഈ ടിപ്പ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things for your first boat trip! Always get route, timings, and menu details in writing.',
 cap_mg='3 karyam: Aadya boat yaathraykku munpu route-um time-um WhatsApp-il vaanguka.')
