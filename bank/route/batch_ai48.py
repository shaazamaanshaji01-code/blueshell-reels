# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd197', 'short_time', 'B', 'office', 'സമയക്കുറവുണ്ടോ? ഈ റൂട്ട് നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ഞങ്ങൾക്ക് കുറച്ചു സമയം മാത്രമേ ഉള്ളൂ, അപ്പോൾ ഏത് റൂട്ടാണ് തിരഞ്ഞെടുക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, കുറഞ്ഞ സമയമാണെങ്കിൽ ഫിനിഷിംഗ് പോയിന്റിന് അടുത്തുള്ള പ്രധാന കായലുകൾ കാണുന്നതാണ് നല്ലത്.'), ('A', 'A', 'ദൂരെയുള്ള സ്ഥലങ്ങളിലേക്ക് പോകാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പോകാം, പക്ഷെ തിരിച്ചു വരാനുള്ള സമയം കൂടി കണക്കിലെടുത്ത് വേണം റൂട്ട് തീരുമാനിക്കാൻ.'), ('V', 'V', 'നിങ്ങളുടെ സമയത്തിന് അനുയോജ്യമായ റൂട്ട് ഏതാണെന്ന് ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'അത് നന്നായി, വെറുതെ യാത്ര ചെയ്ത് സമയം കളയേണ്ടല്ലോ.')],
 'സമയത്തിന് അനുയോജ്യമായ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിൽ സമയം കുറവാണോ? എങ്കിൽ ദൂരെയുള്ള റൂട്ടുകൾ ഒഴിവാക്കി അടുത്തുള്ള മികച്ച കാഴ്ചകൾ കാണാൻ ശ്രമിക്കൂ. റൂട്ട് നേരത്തെ ചോദിക്കണം.',
 cap_en='Short on time in Alleppey? Choose a route that covers the best spots nearby rather than traveling too far. Confirm the plan on WhatsApp.',
 cap_mg='Samayam kuravaano? Enkil nalla route thirannidukkuka. Ningalkku ethra samayam kittum? Share this with your travel partner.')

duo('rtd198', 'lake_vs_canal', 'B', 'balcony', 'ആലപ്പുഴ പോകുന്നവർ ഇത് കാണുക', [('A', 'wide', 'വിവേക്, എല്ലാ ഹൗസ്ബോട്ടുകളും വെമ്പനാട് കായലിലൂടെ തന്നെയാണോ പോകുന്നത്?'), ('V', 'V', 'അമ്മൂ, അല്ല, ഓരോ ബോട്ടിനും അവരുടെ റൂട്ട് മാപ്പുകൾ ഉണ്ടായിരിക്കും.'), ('A', 'A', 'അപ്പോൾ നമുക്ക് ഇഷ്ടമുള്ള റൂട്ട് പറയാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പറയാം, പക്ഷെ അന്നത്തെ വള്ളംകളിയോ മറ്റ് നിയന്ത്രണങ്ങളോ ഉണ്ടോ എന്ന് നോക്കണം.'), ('V', 'V', 'പോകുന്ന വഴികൾ കൃത്യമായി ഒരു പേപ്പറിലോ വാട്സാപ്പിലോ വാങ്ങി വെക്കുന്നത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ഗൾഫിലുള്ള എന്റെ ഇക്ക വരുമ്പോൾ ഇത് പറഞ്ഞു കൊടുക്കണം.')],
 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് റൂട്ട് ഉറപ്പാക്കേണ്ടത് അത്യാവശ്യമാണ്. ഗൾഫിൽ നിന്നും വരുന്ന നിങ്ങളുടെ പ്രിയപ്പെട്ടവർക്കായി ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey trip? Make sure to confirm the route in writing to avoid confusion. Send this to your brother in the Gulf who is planning a visit.',
 cap_mg='Alleppey pokunnavar ithu kaanuka. Route munkootti urappaakkuka. Gulf-ilulla ikkakku ithu ayachu kodukkuka.')

