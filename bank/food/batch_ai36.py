# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd171', 'seafood_lover', 'B', 'sunset', 'ഗൾഫിലുള്ള സഹോദരന് ഈ ടിപ്സ് അയക്കൂ', [('A', 'wide', 'ലിജോ, നാട്ടിൽ വരുമ്പോൾ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഭക്ഷണം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'രശ്മീ, എല്ലാ ബോട്ടിലും ഒരേ തരം മീൻ വിഭവങ്ങൾ ആയിരിക്കില്ല കിട്ടുക.'), ('A', 'A', 'ഇഷ്ടമുള്ള മീൻ മെനുവിൽ ഉണ്ടോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('V', 'wide', 'മെനു നേരത്തെ അറിഞ്ഞാൽ യാത്ര കൂടുതൽ സന്തോഷകരമാക്കാം.')],
 'ഗൾഫിലുള്ള\nസഹോദരന് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴയിൽ പോകാൻ നിൽക്കുന്നവർക്ക് ഈ വിവരം ഉപകരിക്കും. ഭക്ഷണത്തിന്റെ കാര്യത്തിൽ നേരത്തെ ധാരണ ഉണ്ടാക്കുന്നത് നല്ലതാണ്. ഗൾഫിലുള്ള നിങ്ങളുടെ സഹോദരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning an Alleppey trip during your vacation? Make sure to confirm the food menu in writing before booking. Send this to your brother in the Gulf.',
 cap_mg='Nattil varumbo Alleppey-il pokan nikkunnavarkku ee vivaram upakarikkum. Food menu nerathe chodichu urappikkuka. Gulf-ilulla ningalude sahodaranu ithu ayachu kodukkoo.')
