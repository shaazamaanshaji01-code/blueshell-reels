# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd238', 'seafood_lover', 'A', 'jetty', 'കരിമീൻ ഉണ്ടോ എന്ന് എങ്ങനെ ചോദിക്കണം?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ കയറുമ്പോൾ കരിമീൻ ഫ്രൈ ഉറപ്പായും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, കരിമീൻ കേരളത്തിലെ സ്പെഷ്യൽ ആണെങ്കിലും എല്ലാ ബോട്ടിലും ഇത് നിർബന്ധമില്ല.'), ('A', 'A', 'അയ്യോ, അപ്പോൾ കരിമീൻ കഴിക്കണം എന്ന് ആഗ്രഹമുള്ളവർ എന്ത് ചെയ്യും?'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് തന്നെ കരിമീൻ മെനുവിൽ ഉണ്ടോ എന്ന് പ്രത്യേകം ചോദിക്കണം.'), ('V', 'V', 'മീൻ കറിക്ക് പകരം ഫ്രൈ വേണമെന്നുണ്ടെങ്കിൽ അതും നേരത്തെ പറയുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'അത് ശരിയാണ്, എങ്കിൽ ഇപ്പോഴേ മെനു ഒന്ന് ചോദിച്ചു നോക്കാം.')],
 'സ്പെഷ്യൽ ഡിഷ് ഉണ്ടോ എന്ന്\nനേരത്തെ ചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? എല്ലാ ബോട്ടിലും ഇത് ഒരേപോലെ ലഭിക്കണമെന്നില്ല. നിങ്ങളുടെ ഇഷ്ട വിഭവങ്ങൾ മെനുവിൽ ഉണ്ടോ എന്ന് നേരത്തെ ചോദിക്കൂ.',
 cap_en="Do you want Karimeen on your houseboat trip? It's not guaranteed on every boat. Ask your operator about the menu before you travel.",
 cap_mg='Houseboat-il Karimeen veno? Ella boat-ilum ithu nirbandham illa. Booking samayathu menu chodichu urappakkunnathalle nallathu?')
