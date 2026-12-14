# party: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd156', 'reunion', 'B', 'jetty', 'കൂട്ടുകാർ ഒന്നിച്ചു ബോട്ടിൽ പോകുമ്പോൾ?', [('A', 'wide', 'അജ്മലേ, കൂട്ടുകാരുമായി യാത്ര പോകുമ്പോൾ ആഘോഷം എങ്ങനെ നടക്കും?'), ('V', 'V', 'ഫാത്തിമാ, എത്ര പേർക്ക് കയറാം എന്ന് ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'ആഘോഷ കാര്യങ്ങൾ അവർ ചെയ്തു തരുമോ?'), ('V', 'wide', 'സൗകര്യങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടും.')],
 'ഒത്തുകൂടൽ പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ.', topics.CTAS['party'][0], theme='crm',
 cap_ml='കൂട്ടുകാരുടെ ഒത്തുകൂടൽ ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണവും സൗകര്യങ്ങളും മുൻകൂട്ടി ബോട്ട് ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കുക. യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഈ വീഡിയോ അയക്കൂ.',
 cap_en='Planning a reunion trip on an Alleppey houseboat? Always confirm guest limits and arrangements with the operator in writing. Send this to a friend planning a trip.',
 cap_mg='Boat house trip plan cheyyunna koottukaarkku ee video ayakkoo.')
