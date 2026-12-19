# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd310', 'burned_before', 'A', 'sunset', 'അഡ്വാൻസ് കൊടുത്താൽ receipt വേണം', [('A', 'wide', 'ലിജോ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യാൻ അഡ്വാൻസ് കൊടുത്താൽ എന്ത് വേണം?'), ('V', 'V', 'രശ്മീ, പണം കൈമാറിയ ഉടൻ തന്നെ കൃത്യമായ രസീത് വാങ്ങി സൂക്ഷിക്കണം.'), ('A', 'A', 'അത് എന്തിനാണ് ഇത്രയധികം നിർബന്ധിക്കുന്നത്?'), ('V', 'wide', 'തുക നൽകിയതിന്റെ തെളിവായി രസീത് കയ്യിലുള്ളത് സുരക്ഷിതമാണ്.'), ('V', 'V', 'ആർക്കാണ് പണം നൽകിയത് എന്ന വിവരവും വ്യക്തമായിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ രസീത് ചോദിച്ചു വാങ്ങും.')],
 'അഡ്വാൻസ് നൽകിയാൽ രസീത് വാങ്ങുക\nസുരക്ഷിതമായി സൂക്ഷിക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് നൽകിയാൽ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്? കൃത്യമായ രസീത് വാങ്ങാൻ മറക്കരുത്. ഈ യാത്ര വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Paid advance for an Alleppey houseboat? Always get a proper receipt. Essential travel tip for your next backwater trip. Share this with friends.',
 cap_mg='Alleppey boat house advance കൊടുത്താൽ receipt ചോദിച്ചു വാങ്ങണം. സുരക്ഷിതമായ യാത്രയ്ക്കായി ഇത് ശ്രദ്ധിക്കൂ. കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.')

duo('ckd311', 'far_away_booker', 'A', 'home', 'മഴ വന്നാൽ cancellation rule എന്താണ്?', [('A', 'wide', 'അരുണേ, യാത്രാ ദിവസങ്ങളിൽ മഴ പെയ്താൽ ബുക്കിംഗ് ക്യാൻസൽ ചെയ്യാമോ?'), ('V', 'V', 'സ്നേഹേ, ഓരോ ബോട്ട് ഉടമകൾക്കും വ്യത്യസ്തമായ ക്യാൻസലേഷൻ നിയമങ്ങളുണ്ട്.'), ('A', 'A', 'അത് ബുക്കിംഗിന് മുൻപ് അറിയാൻ കഴിയുമോ?'), ('V', 'wide', 'മഴയോ മറ്റ് തടസ്സങ്ങളോ ഉണ്ടായാൽ പണം തിരികെ ലഭിക്കുന്ന നിയമങ്ങൾ ചോദിക്കണം.'), ('V', 'V', 'ഈ വ്യവസ്ഥകൾ എല്ലാം മുൻകൂട്ടി എഴുതി വാങ്ങിയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഈ കാര്യം ചോദിക്കാം.')],
 'ക്യാൻസലേഷൻ നിയമങ്ങൾ അറിയുക\nമുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്കിടയിൽ മഴ പെയ്താൽ പണം തിരികെ കിട്ടുമോ? ബുക്കിംഗിന് മുൻപ് ക്യാൻസലേഷൻ നിയമങ്ങൾ ചോദിച്ചറിയൂ. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='What happens to your Alleppey houseboat booking if it rains? Know the cancellation rules before you pay. Share this with someone planning a trip.',
 cap_mg='Alleppey houseboat booking ചെയ്ത ശേഷം മഴ പെയ്താൽ cancellation rule എന്താണ്? മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ ട്രിപ്പ് ടിപ്പ് കൂട്ടുകാർക്ക് അയക്കൂ.')
