# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd204', 'special_diet', 'A', 'sunset', 'ഭക്ഷണ അലർജി ഉണ്ടെങ്കിൽ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ലിജോ, ഭക്ഷണ അലർജിയുള്ളവർ ഹൗസ്ബോട്ടിൽ കയറിയാൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'രശ്മീ, ഓരോ ബോട്ടിന്റെയും പാചക രീതിയും മെനുവും വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('A', 'A', 'അപ്പോൾ അലർജിയുള്ളവർക്ക് ഇത് വലിയ ബുദ്ധിമുട്ടാകില്ലേ?'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് തന്നെ അലർജിയുടെ കാര്യം കൃത്യമായി അറിയിക്കണം.'), ('V', 'V', 'അത് വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കിയാൽ യാത്ര ടെൻഷൻ ഇല്ലാതെ ആസ്വദിക്കാം.'), ('A', 'wide', 'ശരിയാണ്, ഇനി മുതൽ ഇത് മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'അലർജി വിവരം\nമുൻപ് പറയുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയുള്ളവർ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഇത്തരം കാര്യങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ പോസ്റ്റ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Have food allergies? Here is what you need to check before an Alleppey houseboat trip. Send this important video to someone who needs it.',
 cap_mg='Food allergy ullavarkku houseboat yathraykku munpu entokke shradrikkanam? Ithanu shariyaaya reethi. Ithu friends-nu anachu kodukku.')
