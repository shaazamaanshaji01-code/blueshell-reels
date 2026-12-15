# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd221', 'newly_married', 'A', 'houseboat', 'ഹണിമൂൺ യാത്രയിൽ ഷെയറിങ് ബോട്ട് വേണോ?', [('A', 'wide', 'ബൈജൂ, ഹണിമൂണിന് ഷെയറിങ് ബോട്ട് എടുക്കാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, സ്വകാര്യത ആഗ്രഹിക്കുന്നുവെങ്കിൽ അത് ശരിയല്ല.'), ('A', 'A', 'പിന്നെ ഏതാണ് നല്ലത്?'), ('V', 'wide', 'രണ്ട് പേർക്ക് മാത്രമായി ബോട്ട് എടുക്കാം.'), ('V', 'V', 'അങ്ങനെയാകുമ്പോൾ തടസ്സങ്ങൾ ഒന്നും ഉണ്ടാകില്ല.'), ('A', 'wide', 'ശരി, ഞാൻ അത് തന്നെ നോക്കാം.')],
 'സ്വകാര്യതയാണ് പ്രധാനം\nരണ്ട് പേർക്ക് മാത്രം', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്രയിൽ സ്വകാര്യത വേണമെങ്കിൽ ഷെയറിങ് ബോട്ട് ഒഴിവാക്കുന്നതാണ് നല്ലത്. രണ്ട് പേർക്ക് മാത്രമുള്ള ബോട്ട് തിരഞ്ഞെടുക്കൂ. നിങ്ങളുടെ യാത്ര എങ്ങനെയായിരുന്നു?',
 cap_en='Choose a private boat instead of sharing for your honeymoon. How was your trip?',
 cap_mg='Honeymoon-il privacy venamenkil sharing boat ozhivakkanam. Entha anubhavam?')

duo('hnd224', 'newly_married', 'B', 'veranda', 'ഹണിമൂൺ യാത്രയിൽ അറിയേണ്ട 3 കാര്യം', [('A', 'wide', 'ബാലാ, യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ശാന്തേ, 3 പ്രധാന കാര്യങ്ങൾ ചോദിക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'റൂമിന്റെ സൗകര്യം, എസി സമയം, റൂട്ട്.'), ('V', 'V', 'ഇവയെല്ലാം എഴുതി വാങ്ങിയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഇപ്പോൾ തന്നെ നോട്ട് ചെയ്യാം.')],
 '3 കാര്യങ്ങൾ ചോദിക്കുക\nഎഴുതി വാങ്ങി സൂക്ഷിക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് മുൻപ് ചോദിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? ഈ വിവരങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Do you know the 3 things to ask before a honeymoon trip? Share this.',
 cap_mg='Honeymoon trip-nu munpu chodikkenda 3 karyangal ithaanu.')
