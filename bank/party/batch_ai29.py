# party: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd124', 'baby_shower', 'A', 'veranda', 'ബോട്ടിൽ വളകാപ്പ് ചടങ്ങ് നടത്തുമ്പോൾ', [('A', 'wide', 'ബാലാ, വളകാപ്പിന് എത്ര ആളുകളെ ബോട്ടിൽ കയറ്റാം?'), ('V', 'V', 'ശാന്തേ, ഗസ്റ്റ് ലിമിറ്റ് എങ്ങനെ അറിയാൻ സാധിക്കും?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും ശേഷി വ്യത്യാസപ്പെടും, വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'ആളുകളുടെ എണ്ണം നേരത്തെ പറയാം.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nഎഴുതി വാങ്ങൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ വളകാപ്പ് ചടങ്ങ് നടത്തുമ്പോൾ എത്ര പേർക്ക് കയറാം? ഓരോ ബോട്ടിന്റെയും ഗസ്റ്റ് ലിമിറ്റ് വ്യത്യസ്തമാണ്. ആളുകളുടെ എണ്ണം കൃത്യമായി വാട്സാപ്പിൽ ചോദിച്ചു വിവരങ്ങൾ വാങ്ങുക.',
 cap_en='Planning a baby shower on an Alleppey houseboat? Guest capacity varies by boat. Always check and get confirmation on WhatsApp before finalising your guest list.',
 cap_mg='Boat house-il baby shower plan cheyyumbol guest limit ethrayaanu? WhatsApp-il chodichu manassilaakkoo. Ningalkku enthaanu ariyendo?')

duo('ptd126', 'birthday', 'B', 'homestay', 'ബർത്ത്ഡേ സർപ്രൈസ് സമയം തെറ്റാതിരിക്കാൻ', [('A', 'wide', 'ജോമോനേ, കേക്ക് മുറിക്കുന്ന സമയം എങ്ങനെ പ്ലാൻ ചെയ്യണം?'), ('V', 'V', 'ടീനേ, ബോട്ടിൽ ഫ്രിഡ്ജ് സൗകര്യം ഉണ്ടോ എന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'സൗകര്യങ്ങൾ ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്, വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'സംശയങ്ങൾ നേരത്തെ ചോദിച്ചു വ്യക്തമാക്കൂ.')],
 'എല്ലാ വിവരങ്ങളും\nമെസ്സേജിൽ വാങ്ങൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കുമ്പോൾ കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ് സൗകര്യം ഉണ്ടാകുമോ? ഇത്തരം സൗകര്യങ്ങൾ ബോട്ടുകൾ അനുസരിച്ച് മാറും. ബുക്കിംഗിന് മുൻപ് വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.',
 cap_en='Planning a birthday surprise on an Alleppey houseboat day cruise? Facilities like refrigeration vary by boat. Ask the operator on WhatsApp to ensure your arrangements run smoothly.',
 cap_mg='Houseboat-il birthday celebration plan cheyyumbol fridge ullathano ennariyano? Details WhatsApp-il chodichu manassilaakkoo. Entheedhaanu ningalude സംശയം?')
