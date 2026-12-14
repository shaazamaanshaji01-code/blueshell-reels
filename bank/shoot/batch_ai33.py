# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd153', 'family_photos', 'B', 'jetty', 'ഫാമിലി ഫോട്ടോ എടുക്കാൻ സ്ഥലം എവിടെ?', [('A', 'wide', 'അജ്മലേ, കുടുംബത്തോടൊപ്പം ഫോട്ടോ എടുക്കാൻ നല്ല സ്ഥലം വേണം.'), ('V', 'V', 'ഫാത്തിമാ, ഡെക്കിൽ നിൽക്കുമ്പോൾ സുരക്ഷിതത്വം ഉറപ്പാണോ?'), ('A', 'A', 'കുട്ടികളെ പ്രത്യേകം ശ്രദ്ധയോടെ കൂടെ നിർത്തുക.'), ('V', 'wide', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് സുരക്ഷിത സ്ഥലം കണ്ടെത്തുക.')],
 'സുരക്ഷിതമായി നിൽക്കാം\nഫോട്ടോസ് മനോഹരമാക്കാം', topics.CTAS['shoot'][0], theme='new',
 cap_ml='കുടുംബത്തോടൊപ്പം ഫോട്ടോ എടുക്കാൻ നല്ല സ്ഥലം കണ്ടെത്തുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? ഡെക്കിൽ നിൽക്കുമ്പോൾ കുട്ടികളെയും മുതിർന്നവരെയും സുരക്ഷിതമായി നിർത്തുക. ഇത് സംബന്ധിച്ച് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Where is the best spot for family photos? Always keep children safe on the upper deck and check with the operator.',
 cap_mg='Family photo edukkan sthalam evide? Deck-il kids-ne safe aayi nirthuka. Operator-od chodhichu manassilakkuka.')

duo('sht156', 'content_creator', 'B', 'houseboat', 'സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ബൈജൂ, ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർ ഇത് കാണണം.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ കാര്യങ്ങളും കൃത്യമായി അറിയേണ്ടതുണ്ട്.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ഈ വിവരം സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.')],
 'ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ഷൂട്ട് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ. പ്രധാനപ്പെട്ട വിവരങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കാൻ അവരോട് പറയുക.',
 cap_en='Send this reel to a friend who is planning a shoot. Remind them to get all details in writing on WhatsApp.',
 cap_mg='Shoot plan cheyyunna koottukaarukku ee reel send cheyyuka. Details ellam WhatsApp-il get cheyyan parayuka.')

