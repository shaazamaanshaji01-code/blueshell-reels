# group: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd046', 'college_friends', 'B', 'jetty', 'ഒരു ബോട്ടിൽ എത്ര പേർ?\nഅത് നിങ്ങൾ ചോദിച്ചേക്കാം\nഉത്തരം എല്ലാദിവസവും മാറും', [('A', 'wide', 'അജ്മലേ, കോളജ് ഫ്രണ്ട്സ് ട്രിപ്പ് ആണ്. ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം?'), ('V', 'V', 'ഫാത്തിമാ, എന്താ, അത് എല്ലാ ബോട്ടിലും ഒന്നുതന്നെയല്ലേ?'), ('A', 'A', 'അതെ, ബോട്ടിനനുസരിച്ച് മാറും. എത്ര പേർക്ക് കയറുമെന്ന് എഴുത്തുകൊണ്ട് ചോദിക്കൂ.'), ('V', 'wide', 'എഴുത്തുകൊണ്ട് ചോദിച്ചാൽ തന്നെ എല്ലാം ക്ലിയർ ആവും.')],
 'എഴുത്ത് വേണം\nകമന്റ് ചെയ്യൂ\nഎന്ന്', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്ന് ഒരു നിശ്ചിത എണ്ണം ഇല്ല. ബോട്ടിനനുസരിച്ച് അത് മാറും. യാത്രയ്ക്ക് മുൻപ് WhatsApp-ൽ എഴുത്തുകൊണ്ട് ചോദിക്കൂ. നിങ്ങളുടെ ഗ്രൂപ്പ് എത്ര പേരാണ്?',
 cap_en='There is no fixed capacity for houseboats. It varies by boat. Always ask in writing on WhatsApp before your trip. How many people are in your group?',
 cap_mg='Houseboat-ilu ethra perku kayram ennu oru fixed number illa. Boat-annusrichu maaram. Trip-ku mundu WhatsApp-ilu writing-koru chodikku. Ninge group ethra peran?')

duo('grd047', 'bachelor_trip', 'A', 'canal', 'ഇന്ന് 5 പേരാണ്. നാളെ 10 പേരാകാം\nബോട്ട് മാറേണ്ടിവരും\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുനിലേ, ഇന്ന് 5 പേരാണ്. നാളെ 10 പേരാകാം. ബോട്ട് മാറേണ്ടിവരും.'), ('V', 'V', 'പ്രിയേ, അപ്പോൾ എന്ത് ചെയ്യും? പുതിയ ബോട്ട് കണ്ടെത്താൻ പറ്റില്ലേ?'), ('A', 'A', 'ആദ്യം ചോദിക്കണം: 10 പേർക്ക് ഇതേ ബോട്ട് മതിയോ, അതോ രണ്ടാകാൻ വേണം?'), ('V', 'wide', 'എഴുത്തുകൊണ്ട് ഉത്തരം കിട്ടിയാൽ മാത്രം ബുക്ക് ചെയ്യൂ.')],
 'എണ്ണം മാറിയാലോ\nഎഴുത്ത് വേണം\nഎന്ന്', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഗ്രൂപ്പ് അംഗസംഖ്യ മാറുമ്പോൾ ബോട്ട് മാറേണ്ടി വരാം. ഒരു ബോട്ട് മതിയോ അതോ രണ്ടാകാൻ വേണമോ എന്ന് ചോദിക്കൂ. എഴുത്തുകൊണ്ട് ഉത്തരം തീരുമാനിക്കൂ. നിങ്ങളുടെ ഗ്രൂപ്പ് എണ്ണം സ്റ്റബിൾ ആണോ?',
 cap_en='If your group size changes, the boat might change. Ask if one boat is enough or if you need two. Decide only with written confirmation. Is your group size stable?',
 cap_mg='Group angasankhya maarumbol boat maarenndi vaaram. Oru boat mathayo atho randakaan venamo ennu chodikku. Writing-koru uttaram thirumaanikkoo. Ninge group ennum stable anoo?')

duo('grd049', 'big_gang', 'A', 'ferry', '15 പേർക്ക് ഒരു ബോട്ട് മതിയോ?\nഅത് നിങ്ങൾ ചോദിച്ചേക്കാം\nഉത്തരം എല്ലാദിവസവും മാറും', [('A', 'wide', 'ടോണീ, 15 പേർക്ക് ഒരു ബോട്ട് മതിയോ? അതോ രണ്ടാകാൻ വേണം?'), ('V', 'V', 'മീരേ, എന്താ, അത് എല്ലാ ബോട്ടിലും ഒന്നുതന്നെയല്ലേ?'), ('A', 'A', 'അതെ, ബോട്ടിനനുസരിച്ച് മാറും. 15 പേർക്ക് എത്ര ബോട്ട് വേണമെന്ന് എഴുത്തുകൊണ്ട് ചോദിക്കൂ.'), ('V', 'wide', 'എഴുത്തുകൊണ്ട് ഉത്തരം കിട്ടിയാൽ മാത്രം ബുക്ക് ചെയ്യൂ.')],
 '15 പേർക്ക്\nഎത്ര ബോട്ട്\nഎന്ന്', topics.CTAS['group'][0], theme='faq',
 cap_ml='15 പേർക്ക് ഒരു ബോട്ട് മതിയോ എന്ന് ഒരു നിശ്ചിത ഉത്തരം ഇല്ല. ബോട്ടിനനുസരിച്ച് അത് മാറും. യാത്രയ്ക്ക് മുൻപ് WhatsApp-ൽ എഴുത്തുകൊണ്ട് ചോദിക്കൂ. നിങ്ങളുടെ ഗ്രൂപ്പ് എത്ര പേരാണ്?',
 cap_en='There is no fixed answer on whether one boat is enough for 15 people. It varies by boat. Always ask in writing on WhatsApp before your trip. How many people are in your group?',
 cap_mg='15 perku oru boat mathayo ennu oru fixed uttaram illa. Boat-annusrichu maaram. Trip-ku mundu WhatsApp-ilu writing-koru chodikku. Ninge group ethra peran?')

duo('grd050', 'girls_trip', 'B', 'beach', 'ഗേൾസ് ട്രിപ്പിൽ റൂം എണ്ണം\nഅത് ബോട്ടിനനുസരിച്ച് മാറും\nഎങ്ങനെ ചോദിക്കും?', [('A', 'wide', 'നിഖിലേ, ഗേൾസ് ട്രിപ്പിൽ റൂം എണ്ണം എങ്ങനെ? എല്ലാവർക്കും വേണം.'), ('V', 'V', 'ദിവ്യേ, എന്താ, അത് എല്ലാ ബോട്ടിലും ഒന്നുതന്നെയല്ലേ?'), ('A', 'A', 'അതെ, ബോട്ടിനനുസരിച്ച് മാറും. എത്ര റൂം വേണമെന്ന് എഴുത്തുകൊണ്ട് ചോദിക്കൂ.'), ('V', 'wide', 'എഴുത്തുകൊണ്ട് ഉത്തരം കിട്ടിയാൽ മാത്രം പ്ലാൻ ചെയ്യൂ.')],
 'റൂം എണ്ണം\nഎഴുത്ത് ചോദിക്കൂ\nഎന്ന്', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ റൂം എണ്ണം ഒരു നിശ്ചിത എണ്ണം ഇല്ല. ബോട്ടിനനുസരിച്ച് അത് മാറും. യാത്രയ്ക്ക് മുൻപ് WhatsApp-ൽ എഴുത്തുകൊണ്ട് ചോദിക്കൂ. നിങ്ങളുടെ ഗ്രൂപ്പ് എത്ര പേരാണ്?',
 cap_en='There is no fixed number of rooms in a houseboat. It varies by boat. Always ask in writing on WhatsApp before your trip. How many people are in your group?',
 cap_mg='Houseboat-ilu room ennum oru fixed number illa. Boat-annusrichu maaram. Trip-ku mundu WhatsApp-ilu writing-koru chodikku. Ninge group ethra peran?')

duo('grd051', 'college_friends', 'A', 'home', 'ഇത് നിന്റെ ഫ്രണ്ട്സെല്ലാർക്ക്\nഅവർ ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നു\nഇത് അയച്ചോ', [('A', 'wide', 'അരുണേ, ഇത് നിന്റെ ഫ്രണ്ട്സെല്ലാർക്ക്. അവർ ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'സ്നേഹേ, എന്താ, അവർക്ക് പിന്നെന്തോ അറിയില്ലേ?'), ('A', 'A', 'അതെ, ബോട്ടിന്റെ കപ്പാസിറ്റി, റൂം എണ്ണം എല്ലാം ചോദിക്കണം. എഴുത്തുകൊണ്ട്.'), ('V', 'wide', 'ഇത് അയച്ചോ അവർക്ക്. എഴുത്ത് വേണം എന്ന്.')],
 'ഇത് അയച്ചോ\nനിന്റെ ഫ്രണ്ട്സെല്ലാർക്ക്\nഎന്ന്', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിന്റെ കപ്പാസിറ്റി, റൂം എണ്ണം എല്ലാം ചോദിക്കണം. എഴുത്തുകൊണ്ട് ഉത്തരം തിരിച്ചറിയൂ. ഫ്രണ്ട്സെല്ലാർക്ക് ഇത് അയച്ചോ.\n\nഇത് അയച്ചോ നിന്റെ ഫ്രണ്ട്സെല്ലാർക്ക്?',
 cap_en='When planning a group trip, ask about boat capacity, room count, etc. Get answers in writing. Send this to your friends.\n\nSend this to your friends?',
 cap_mg='Group trip plan cheyumbol boat-ninte capacity, room ennum ellam chodikkanam. Writing-koru uttaram thirichariyoo. Friends-ku ithu ayachho.\n\nIthu ayachho ninge friends-ku?')

duo('grt052', 'office_friends', 'A', 'veranda', '3 കാര്യം: ഗ്രൂപ്പ് യാത്രയിൽ\nചോദിക്കാൻ വേണ്ടത്\nഎഴുത്ത് വേണം', [('A', 'wide', 'ബാലാ, 3 കാര്യം: ഗ്രൂപ്പ് യാത്രയിൽ ചോദിക്കാൻ വേണ്ടത്.'), ('V', 'V', 'ശാന്തേ, എന്തൊക്കെ ചോദിക്കണം?'), ('A', 'A', 'ബോട്ടിന്റെ കപ്പാസിറ്റി, റൂം എണ്ണം, പാട്ട് നിയമം. എല്ലാം എഴുത്തുകൊണ്ട്.'), ('V', 'wide', 'എഴുത്ത് വേണം എന്ന് ഓർക്കൂ.')],
 '3 കാര്യം\nചോദിക്കൂ\nഎഴുത്ത് വേണം', topics.CTAS['group'][0], theme='tip',
 cap_ml='ഗ്രൂപ്പ് യാത്രയിൽ 3 കാര്യം ചോദിക്കൂ: ബോട്ടിന്റെ കപ്പാസിറ്റി, റൂം എണ്ണം, പാട്ട് നിയമം. എല്ലാം എഴുത്തുകൊണ്ട് ഉത്തരം തിരിച്ചറിയൂ. നിങ്ങളുടെ ഗ്രൂപ്പ് എത്ര പേരാണ്?',
 cap_en='Ask about 3 things in a group trip: boat capacity, room count, music rules. Get all answers in writing. How many people are in your group?',
 cap_mg='Group trip-ilu 3 kaaryam chodikku: boat-ninte capacity, room ennum, paattu niyama. Ellam writing-koru uttaram thirichariyoo. Ninge group ethra peran?')

