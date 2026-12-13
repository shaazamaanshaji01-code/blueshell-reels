# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skt157', 'day_trip', 'A', 'jetty', '3 കാര്യം: മികച്ച ഷിക്കാര സമയം\nഇത് ശ്രദ്ധിക്കണം', [('A', 'wide', 'അജ്മലേ, രാവിലെ പോകുന്നത് വളരെ നല്ലതാണ്.'), ('V', 'V', 'ഫാത്തിമാ, സൂര്യാസ്തമയ സമയവും തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'സമയം ചോദിച്ച് ഉറപ്പുവരുത്തുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ കാര്യങ്ങൾ എഴുതി ചോദിക്കൂ.')],
 'സമയം ചോദിച്ചറിയുക\nഎഴുതി സൂക്ഷിക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ചെറിയ ബോട്ട് യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? സമയവും റൂട്ടും മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരങ്ങൾ നിങ്ങൾക്ക് ഉപകാരപ്പെട്ടോ?',
 cap_en='Know these three things before taking a small boat ride in the backwaters. Always confirm the timing and route details. Did you find this helpful?',
 cap_mg='Boat ride pokum munpu ee karyangal arinjirikkanam. Timingyum route-um whatsapp-il chodichu urappakku.')

duo('skd159', 'sunset_seeker', 'A', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ ഏത്\nസമയം കയറണം?', [('A', 'wide', 'ലിജോ, വൈകുന്നേരം കായലിൽ കാഴ്ച മനോഹരമാണ്.'), ('V', 'V', 'രശ്മീ, എത്ര സമയം യാത്ര ഉണ്ടാകും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാടുക.')],
 'വൈകുന്നേര കാഴ്ച\nമിസ്സ് ചെയ്യരുത്', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='സൂര്യാസ്തമയ സമയത്ത് കായലിൽ കാഴ്ചകൾ കാണാൻ ഏത് സമയത്താണ് ബോട്ട് എടുക്കേണ്ടത്? ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to catch the sunset from the water? Find out the best time to start your evening ride. Send this to someone who loves sunsets.',
 cap_mg='Sunset kanan ethu samayathanu boat-il kerendathu? Iniyulla yatrakku ithu oru nalla option anu.')

duo('skd160', 'elders_short', 'A', 'ferry', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ?\nസുരക്ഷയാണ് പ്രധാനം', [('A', 'wide', 'ടോണീ, കയറാനും ഇറങ്ങാനും ശ്രദ്ധിക്കണം.'), ('V', 'V', 'മീരേ, ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും വേണം.'), ('A', 'A', 'കുട്ടികളും ഒപ്പം ഉണ്ടെങ്കിൽ നോക്കുക.'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് ചെയ്യുക.')],
 'സുരക്ഷയ്ക്കാണ്\nഒന്നാം സ്ഥാനം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='കുടുംബത്തോടൊപ്പം യാത്ര ചെയ്യുമ്പോൾ, പ്രത്യേകിച്ച് മുതിർന്നവരും കുട്ടികളും ഒപ്പം ഉണ്ടെങ്കിൽ സുരക്ഷ മുൻപിൽ നിർത്തുക. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക.',
 cap_en='Traveling with elders and kids? Prioritize safety on the water and make sure everyone wears a life jacket. How do you plan your family trips?',
 cap_mg='Muthirnavorum kuttikalum koode undo? Yatra cheyumbol life jacket vekkan marakkatha irikkuka.')
