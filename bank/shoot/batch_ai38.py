# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd175', 'family_photos', 'A', 'jetty', 'ഫാമിലി ഫോട്ടോ എടുക്കാൻ അനുമതി വേണോ?', [('A', 'wide', 'അജ്മലേ, ഫാമിലി ഫോട്ടോ എടുക്കാൻ അനുമതി വേണോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് ഉടമയോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഇത് അനുവദിക്കുമോ?'), ('V', 'wide', 'വ്യത്യസ്ത ബോട്ടുകൾക്ക് പല നിയമങ്ങളാണ്.'), ('V', 'V', 'ഡെക്ക് സുരക്ഷിതമായി സൂക്ഷിക്കാൻ പ്രത്യേകം ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ ബോട്ട് ഉടമയോട് ചോദിക്കാം.')],
 'ഫാമിലി ഫോട്ടോ\nചോദിച്ച് ഉറപ്പിക്കുക', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ഫോട്ടോ ഷൂട്ട് നടത്തുമ്പോൾ ബോട്ടിലെ സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക. സുരക്ഷിതമായി ഡെക്ക് ഉപയോഗിക്കുക.',
 cap_en='Ask in advance about facilities on board when doing a family photo shoot. Use the deck safely.',
 cap_mg='Family photo shoot cheyyumpol boat-ile facilities munkootti chodhikkuka. Deck safe aayi use cheyyuka.')

duo('sht179', 'content_creator', 'A', 'houseboat', '3 കാര്യം: കണ്ടന്റ് ഷൂട്ട് വിജയിക്കാൻ', [('A', 'wide', 'ബൈജൂ, 3 കാര്യം: കണ്ടന്റ് ഷൂട്ട് വിജയിക്കാൻ'), ('V', 'V', 'ലക്ഷ്മീ, ആദ്യം തന്നെ ലൈറ്റിംഗ് സമയം നോക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഡെക്ക് സുരക്ഷിതമായി ഉപയോഗിക്കുക.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഈ ടിപ്പുകൾ വളരെ ഉപകാരപ്രദമാണ്.')],
 'കണ്ടന്റ് ഷൂട്ട്\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='കണ്ടന്റ് ഷൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർമ്മയിൽ വെക്കുക. സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind when planning a content shoot. Send this reel to your friends.',
 cap_mg='Content shoot plan cheyyumpol ee three karyangal memory-il vekkuka. Friends-nu ee reel send cheyyu.')

