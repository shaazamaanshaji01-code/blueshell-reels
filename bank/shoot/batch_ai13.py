# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd066', 'prewedding', 'A', 'houseboat', 'ഷൂട്ട് ചെയ്യുമ്പോൾ ലൈറ്റ് കിട്ടാൻ?', [('A', 'wide', 'ബൈജൂ, രാവിലെ വെളിച്ചം കുറവാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, സൂര്യൻ ഉദിക്കുമ്പോൾ എവിടെയാകും?'), ('A', 'A', 'ഗോൾഡൻ അവർ സമയം ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ വെളിച്ചം ചിത്രങ്ങൾക്ക് കിട്ടും.')],
 'മികച്ച വെളിച്ചം\nകണ്ടെത്തൂ', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ടിന് മികച്ച വെളിച്ചം എപ്പോഴാണ് കിട്ടുക? ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കുക. സുഹൃത്തുക്കൾക്കായി ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When is the best light for a pre-wedding shoot? Always check with the operator. Send this to a friend.',
 cap_mg='Pre-wedding shoot-il nalla light eppozha kittuka? Operator-od chodikkuka. Ithu oru friend-inu send cheyyu.')

duo('shd068', 'family_photos', 'B', 'jetty', 'ഷൂട്ട് വസ്ത്രങ്ങൾ മാറ്റാൻ വിഷമമാണോ?', [('A', 'wide', 'അജ്മലേ, വസ്ത്രങ്ങൾ മാറ്റാൻ സ്ഥലമില്ലേ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിനുള്ളിൽ സൗകര്യം ഉണ്ടോ?'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'സൗകര്യങ്ങൾ മുൻകൂട്ടി\nചോദിച്ചറിയുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ഷൂട്ട് ചെയ്യുമ്പോൾ വസ്ത്രങ്ങൾ മാറ്റാൻ സൗകര്യം ഉണ്ടോ എന്ന് ചോദിക്കുന്നത് നന്നായിരിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Check if there is space to change outfits before the shoot. Share this with someone who needs it.',
 cap_mg='Shoot cheyyumbol dress maarാൻ space undo ennu chodikkuka. Ithu aarkkengilum send cheyyu.')

duo('shd069', 'save_the_date', 'A', 'ferry', 'റൂട്ട് പെട്ടെന്ന് മാറിയാൽ?', [('A', 'wide', 'ടോണീ, റൂട്ട് വിവരങ്ങൾ ചോദിച്ചോ?'), ('V', 'V', 'മീരേ, പെട്ടെന്ന് മാറ്റങ്ങൾ വരാമോ?'), ('A', 'A', 'എല്ലാം എഴുതി വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം ഉറപ്പാക്കുക.')],
 'എല്ലാം എഴുതി\nവാങ്ങാൻ ശ്രദ്ധിക്കുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ടിന് റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങി വെക്കുക. ഈ വീഡിയോ ആർക്കാണ് ആവശ്യം എന്ന് നോക്കൂ.',
 cap_en='Get route details in writing for your save the date shoot. Send this to the right person.',
 cap_mg='Save the date shoot-inu route details whatsapp-il vanguka. Ithu aarkkanu avashyam ennu ariyamo?')

duo('shd070', 'prewedding', 'B', 'home', 'ഷൂട്ട് സമയത്ത് എസി തടസ്സമോ?', [('A', 'wide', 'അരുണേ, എസി സമയം എത്രയാണ്?'), ('V', 'V', 'സ്നേഹേ, ഷൂട്ട് ചെയ്യുമ്പോൾ തടസ്സമോ?'), ('A', 'A', 'മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'സമയം കൃത്യമായി പ്ലാൻ ചെയ്യുക.')],
 'എസി സമയം\nമുൻകൂട്ടി അറിയുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ടിന് എസി പ്രവർത്തിക്കുന്ന സമയം ബോട്ടിനനുസരിച്ച് മാറും. ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC timings vary by boat during shoots. Send this video to a friend who needs it.',
 cap_mg='AC timing boat-in anusarichu maarum. Ithu oru friend-inu send cheyyu.')

duo('shd071', 'content_creator', 'B', 'balcony', 'ഷൂട്ട് പെർമിഷൻ ചോദിച്ചോ?', [('A', 'wide', 'വിവേക്, ബോட்டில் ഷൂട്ട് ചെയ്യാമോ?'), ('V', 'V', 'അമ്മൂ, അനുമതി ചോദിക്കാൻ മറക്കരുത്.'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ ഉറപ്പിക്കുക.'), ('V', 'wide', 'പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'അനുമതി വാട്സാപ്പിൽ\nഉറപ്പിക്കുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ബോട്ടിനുള്ളിൽ ഷൂട്ട് ചെയ്യുന്നതിന് അനുമതി ചോദിക്കാൻ മറക്കരുത്. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always get permission in writing before shooting on a boat. Send this to a friend.',
 cap_mg='Boat-il shoot cheyyunnu enkil permission whatsapp-il vanguka. Ithu friend-inu send cheyyu.')

