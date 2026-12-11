# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd021', 'family_photos', 'A', 'jetty', 'ഫാമിലി ഫോട്ടോക്ക് സ്ഥലം പരതിയോ?', [('A', 'wide', 'അജ്മലേ, കുട്ടികളുമായി ഷൂട്ട് ചെയ്യാൻ സ്ഥലമില്ല.'), ('V', 'V', 'ഫാത്തിമാ, ഡെക്കിൽ സുരക്ഷ എങ്ങനെ ഉറപ്പാക്കും?'), ('A', 'A', 'ഇടങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാവരുടെയും സുരക്ഷയാണ് പ്രധാനം.')],
 'സുരക്ഷിതമായി ഫോട്ടോസ് എടുക്കൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ഫോട്ടോ എടുക്കുമ്പോൾ ഡെക്കിന്റെ സുരക്ഷ പ്രധാനമാണ്. കുട്ടികളെ ശ്രദ്ധയോടെ നോക്കുക. കുടുംബത്തോടൊപ്പം ട്രിപ്പ് പോകുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Family photo shoots need careful attention to deck safety, especially with kids. Send this to family members planning a trip.',
 cap_mg='Family-yodu koode photo edukkumbol deck-inte safety romba important aanu. Send this to family members planning a trip.')

duo('shd022', 'brand_shoot', 'A', 'office', 'ബ്രാൻഡ് ഷൂട്ട് ലൊക്കേഷൻ മാറിപ്പോയോ?', [('A', 'wide', 'രാഹുലേ, ഉദ്ദേശിച്ച സ്ഥലത്ത് ഷൂട്ട് ചെയ്യാൻ പറ്റിയില്ല.'), ('V', 'V', 'നേഹേ, റൂട്ട് മുൻകൂട്ടി അറിയാൻ പ的结果 എന്താണ്?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് റൂട്ട് കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ വാട്സാപ്പിൽ വാങ്ങി വെയ്ക്കുക.')],
 'റൂട്ട് വിവരങ്ങൾ എഴുതി വാങ്ങുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ബ്രാൻഡ് ഷൂട്ടിനായി പോകുമ്പോൾ റൂട്ടും സമയവും മാറിപ്പോകാതെ നോക്കണം. ഓപ്പറേറ്ററോട് സംസാരിച്ച് വ്യക്തത വരുത്തുക. ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Brand shoots need clear route and timing confirmation. Always get it in writing. Send this to a business partner.',
 cap_mg='Brand shoot-inayi pokumbol route-um samayamum maaripokathe nokkanam. Send this to a business partner.')

duo('shd023', 'save_the_date', 'A', 'sunset', 'സേവ് ദി ഡേറ്റ് ഡ്രോൺ പ്രശ്നം?', [('A', 'wide', 'ലിജോ, ഡോൺ പറത്തിയപ്പോൾ അനുമതി ചോദിച്ചു.'), ('V', 'V', 'രശ്മീ, എല്ലാ സ്ഥലത്തും ഡ്രോൺ അനുവദനീയമാണോ?'), ('A', 'A', 'ഇന്ത്യയിലെ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.'), ('V', 'wide', 'പറത്തുന്നതിന് മുൻപ് അനുമതി ഉറപ്പാക്കുക.')],
 'ഡ്രോൺ നിയമങ്ങൾ പാലിക്കുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ടിന് ഡ്രോൺ ഉപയോഗിക്കുമ്പോൾ പ്രത്യേക അനുമതി ആവശ്യമുണ്ട്. നിയമങ്ങൾ അറിഞ്ഞു മാത്രം പ്രവർത്തിക്കുക. വിവാഹം കഴിക്കാൻ പോകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Save the date shoots with drones require proper permissions under national rules. Send this to someone getting married soon.',
 cap_mg='Save the date shoot-il drone use cheyyumbol proper permission venam. Send this to someone getting married soon.')

duo('shd024', 'content_creator', 'B', 'balcony', 'ഷൂട്ട് വസ്ത്രങ്ങൾ മാറ്റാൻ സ്ഥലമില്ലേ?', [('A', 'wide', 'വിവേക്, ഡ്രസ്സ് മാറ്റാൻ ബുദ്ധിമുട്ട് നേരിട്ടു.'), ('V', 'V', 'അമ്മൂ, ബോർഡിൽ അതിനുള്ള സൗകര്യമുണ്ടോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുമ്പ് തന്നെ ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയൂ', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ഷൂട്ടിനിടയിൽ വസ്ത്രങ്ങൾ മാറേണ്ടി വരുമ്പോൾ സൗകര്യങ്ങളെക്കുറിച്ച് ചോദിക്കണം. ഓപ്പറേറ്ററോട് സംസാരിച്ച് ഉറപ്പുവരുത്തുക. വീഡിയോ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always check about outfit change spaces on board before your shoot day. Send this to a creator friend.',
 cap_mg='Shoot-inidayil dress maaranda varumbol facilities-ne patti chodikkuka. Send this to a creator friend.')
