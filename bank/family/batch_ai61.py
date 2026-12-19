# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd262', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്രയിൽ\nപേടിക്കേണ്ട കാര്യമുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ സേഫ്റ്റി എങ്ങനെയാവും?'), ('V', 'V', 'ലക്ഷ്മീ, കുട്ടികൾക്ക് കൃത്യമായി ചേരുന്ന ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'മുകളിലത്തെ ഡെക്കിൽ അവരെ കൊണ്ടുപോകാൻ പറ്റുമോ?'), ('V', 'wide', 'കൊണ്ടുപോകാം, പക്ഷേ കുട്ടികൾ എപ്പോഴും മുതിർന്നവരുടെ നിരീക്ഷണത്തിൽ ആയിരിക്കണം.'), ('V', 'V', 'ബോട്ടിലെ അരികുകളിൽ നിൽക്കുമ്പോഴും മുകളിലത്തെ ഡെക്കിലും പ്രത്യേകം ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഇത് മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പിക്കാം.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്ക്\nമുൻഗണന നൽകൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്ര കുട്ടികളുമായി പ്ലാൻ ചെയ്യുമ്പോൾ സുരക്ഷയാണ് പ്രധാനം. ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Planning a houseboat trip with kids? Safety comes first. Ensure life jackets are available. Comment for more info.',
 cap_mg='Kuttikalumayi houseboat yaathra plan cheyyumpol safety aanu pradhanam. Life jackets undennu urappakkuka. Kooduthal vivarangalkku comment cheyyu.')

duo('fmd264', 'kids_small', 'A', 'kitchen', 'കുട്ടികൾക്ക് ബോട്ടിലെ ഭക്ഷണം\nഎരിവില്ലാതെ കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, ഹൗസ്ബോട്ടിലെ ഭക്ഷണം കുട്ടികൾക്ക് കഴിക്കാൻ പറ്റുന്ന രീതിയിൽ കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, മെനു നേരത്തെ ചോദിക്കണം, എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് പറയാം.'), ('A', 'A', 'അവർക്ക് മാത്രമായി വേറെ ഉണ്ടാക്കി തരുമോ?'), ('V', 'wide', 'ഭക്ഷണത്തിന്റെ രീതി ഓരോ ബോട്ടിലും ഓരോ ദിവസവും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'കുട്ടികൾക്ക് വേണ്ട വിഭവങ്ങൾ നേരത്തെ പറഞ്ഞ് വാട്സാപ്പിൽ കൺഫേം ചെയ്യണം.'), ('A', 'wide', 'എങ്കിൽ കുട്ടികൾക്കും സമാധാനമായി ഭക്ഷണം കഴിക്കാമല്ലോ.')],
 'കുട്ടികളുടെ മെനു\nനേരത്തെ ഉറപ്പാക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണം കുട്ടികൾക്ക് അനുയോജ്യമാണെന്ന് ഉറപ്പാക്കാൻ മെനു നേരത്തെ ചോദിക്കുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure houseboat meals are kid-friendly by checking the menu in advance. Comment to know more.',
 cap_mg='Houseboat-ile bhakshanam kuttikalkku anuyojyamannu urappakkan menu nerathe chodhikkuka. Kooduthal ariyan comment cheyyu.')
