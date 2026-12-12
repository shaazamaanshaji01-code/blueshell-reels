# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd074', 'college_friends', 'B', 'houseboat', 'കോളജ് കൂട്ടുകാർക്ക് സംഗീതം വെക്കാമോ?', [('A', 'wide', 'ബൈജൂ, സംഗീതം വെക്കുന്നതിൽ എന്താണ് നിയമം?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എല്ലാവർക്കും ഉള്ളതാണോ?'), ('A', 'A', 'ബോട്ടിലെ നിയമങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് നല്ലതാണ്.')],
 'സംഗീത നിയമങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='കോളജ് കൂട്ടുകാർ യാത്ര പോകുമ്പോൾ സംഗീത നിയമങ്ങളെക്കുറിച്ച് അറിഞ്ഞിരിക്കേണ്ടത് അത്യാവശ്യമാണ്. ബോട്ട് യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചുറപ്പാക്കുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അറിയാമോ?',
 cap_en='College friends must know the music rules before planning a houseboat trip. Always clear this up in writing on WhatsApp. Did you know about this?',
 cap_mg='കോളജ് ഫ്രണ്ട്സ് ട്രിപ്പ് പോകുമ്പോൾ മ്യൂസിക് റൂൾസ് ചോദിച്ചു മനസ്സിലാക്കണം. വാട്സാപ്പിൽ കൺഫേം ചെയ്യുക. ഫ്രണ്ട്സിന് ഇത് അറിയാമോ?')

duo('grd080', 'bachelor_trip', 'B', 'houseboat', 'ഇത് നിന്റെ ഫ്രണ്ട്സിന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ബൈജൂ, ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ കാര്യങ്ങളും കൃത്യമായി ചോദിക്കണം.'), ('A', 'A', 'ബോട്ട് മാറേണ്ടി വന്നാലോ?'), ('V', 'wide', 'വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'ഈ കൂട്ടുകാരന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുമായി ഒരു യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? എങ്കിൽ ഈ വിവരങ്ങൾ അവർക്ക് തീർച്ചയായും ഉപകാരപ്പെടും. ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a group trip with friends? This information is essential. Send this reel to that friend who is planning the trip.',
 cap_mg='ഫ്രണ്ട്സുമായി ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന ആ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.')

