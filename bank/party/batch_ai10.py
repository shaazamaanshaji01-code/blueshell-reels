# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd045', 'birthday', 'B', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ കേക്ക്,\nഎവിടെ സൂക്ഷിക്കും?', [('A', 'wide', 'ബൈജൂ, കേക്കുമായി ബോട്ടിൽ കയറുമ്പോൾ ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എല്ലാ ബോട്ടിലും ഒരുപോലെ ആകണമെന്നില്ലല്ലോ?'), ('A', 'A', 'ആദ്യം തന്നെ ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കൂ.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി അറിയുന്നത് ടെൻഷൻ കുറയ്ക്കും.')],
 'ഫ്രിഡ്ജ് കാര്യം\nആദ്യം ചോദിക്കൂ.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബോട്ടിൽ ബർത്ത്ഡേ കേക്ക് കൊണ്ടുപോകുമ്പോൾ ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് ചോദിക്കാൻ മറക്കരുത്. ഓരോ ബോട്ടിന്റെയും സൗകര്യങ്ങൾ വ്യത്യസ്തമായിരിക്കും. നിങ്ങൾ ബോട്ടിൽ കേക്ക് കൊണ്ടുപോകാൻ പ്ലാൻ ചെയ്യാറുണ്ടോ?',
 cap_en='Always ask if there is a fridge on the boat when planning a birthday cake. Facilities vary by boat and operator. Do you usually check these details in advance?',
 cap_mg='Bottil birthday cake kondupokumbol fridge undo ennu chodikkan marakkarut. Oru boatinteyum sowkaryangal vyathyasthamayirikkum. Ningal bottil cake kondupokarundo?')

duo('ptd050', 'birthday', 'A', 'jetty', 'ബോട്ടിൽ ബർത്ത്ഡേ.\nഅംഗങ്ങൾ എത്രയാകാം?', [('A', 'wide', 'അജ്മലേ, കൂട്ടുകാർ ഒക്കെ കൂടാമെന്നു കരുതി പെട്ടെന്ന് ആളുകൾ കൂടിയാലോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിന്റെ ഗസ്റ്റ് ലിമിറ്റ് ഓരോ ദിവസവും വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'കയറുന്ന ആളുകളുടെ എണ്ണം മുൻകൂട്ടി ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'wide', 'നിയമങ്ങൾ പാലിച്ചാൽ ആഘോഷം വളരെ സമാധാനമായി നടക്കും.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nമുൻകൂട്ടി ചോദിക്കൂ.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കുമ്പോൾ ആളുകളുടെ എണ്ണം കൃത്യമായി അറിഞ്ഞിരിക്കണം. ഗസ്റ്റ് ലിമിറ്റ് ബോട്ടിന്റെ വലിപ്പത്തിന് അനുസരിച്ച് മാറും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the exact guest limit when celebrating a birthday on a boat. Guest limits vary by boat size. Send this video to a friend planning a birthday party.',
 cap_mg='Bottil birthday aghoshikkumbol alugalude ennam krithyamayi arinjirikkanam. Guest limit boatinte valippathinu anusarichu marum. ee vivaram koottukarkku ayachu kodukku.')
