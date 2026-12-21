# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld292', 'train_arrival', 'B', 'railway', 'ഒരു ദിവസം മാത്രമാണോ ആലപ്പുഴയിൽ?\nഇങ്ങനെ പ്ലാൻ ചെയ്യാം', [('A', 'wide', 'ദിനേശേ, രാവിലെ ട്രെയിൻ ഇറങ്ങി വൈകുന്നേരം തിരിച്ചു പോകണം, ഹൗസ്ബോട്ട് നടക്കുമോ?'), ('V', 'V', 'ഷീബേ, തീർച്ചയായും, ഡേ ക്രൂയിസ് പ്ലാൻ ചെയ്താൽ മതി, കുറഞ്ഞ മണിക്കൂർ യാത്ര ചെയ്യാം.'), ('A', 'A', 'അപ്പോൾ ഭക്ഷണം ബോട്ടിൽ കിട്ടുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും മെനുവും ഭക്ഷണ സമയവും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് മെനു എന്താണെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അത് നല്ലതാണ്, എങ്കിൽ പ്ലാൻ തെറ്റില്ലല്ലോ.')],
 'കുറഞ്ഞ സമയത്തിലും\nആലപ്പുഴ ആസ്വദിക്കാം', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ഒരു ദിവസം കൊണ്ട് ആലപ്പുഴ കണ്ടു മടങ്ങണോ? ഹൗസ്ബോട്ട് ഡേ ക്രൂയിസ് ഇതിന് അനുയോജ്യമാണ്. ഭക്ഷണവും സമയവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Only one day in Alleppey? A day cruise is perfect for you. Confirm the menu and timings before booking. Ask your questions here.',
 cap_mg='Oru divasam maathram Alleppey-il undenkil day cruise plan cheyyaam. Menu-um samayavum nerathe chodikkaam. Ningalude doubts chodikkoo.')

duo('pld295', 'nri_family', 'B', 'balcony', 'നാട്ടിൽ എത്തുമ്പോൾ ഒരു\nബോട്ട് യാത്ര പ്ലാൻ ഉണ്ടോ?', [('A', 'wide', 'വിവേക്, ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ഒരു ഫാമിലി ട്രിപ്പ് പോകണം, എവിടെ തുടങ്ങണം?'), ('V', 'V', 'അമ്മൂ, ആദ്യം എത്ര പേരുണ്ടെന്ന് നോക്കി അതിനനുസരിച്ചുള്ള ബോട്ട് തിരയണം.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഒരേ സൗകര്യങ്ങൾ ആയിരിക്കുമോ?'), ('V', 'wide', 'അല്ല, എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'ബോട്ടിലെ ഗസ്റ്റ് ലിമിറ്റും റൂമുകളുടെ എണ്ണവും മുൻകൂട്ടി ചോദിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഗൾഫിലുള്ള എന്റെ ചേട്ടന് അയച്ചു കൊടുക്കാം.')],
 'നാട്ടിലുള്ള ഈ സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='നാട്ടിൽ അവധിക്ക് എത്തുന്നവർക്ക് ഒരു ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യാൻ ഈ വിവരങ്ങൾ സഹായിക്കും. എസി സമയവും സൗകര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ചറിയുക. നാട്ടിലേക്ക് വരാനിരിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family boat trip during your vacation? Confirm AC timings and guest limits beforehand. Send this to a friend who is coming home soon.',
 cap_mg='Nattil varumbozhekkulla family trip plan cheyyunno? AC samayavum facilities-um nerathe chodikkaam. Ee video nattil varanirikkunna koottukaaranu ayachu kodukkoo.')
