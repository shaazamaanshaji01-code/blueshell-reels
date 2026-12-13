# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd175', 'budget_visitor', 'A', 'ferry', 'വലിയ ബോട്ടുകൾ പോകാത്ത വഴികൾ അറിയാമോ?\nചെറിയ ബോട്ടുകൾക്ക് എവിടെയെല്ലാം പോകാം?', [('A', 'wide', 'ടോണീ, വലിയ ഹൗസ് ബോട്ടുകൾക്ക് പ്രവേശിക്കാൻ പറ്റാത്ത'), ('V', 'V', 'മീരേ, ചെറിയ കനാലുകളിലേക്ക് ഇത് പോകുന്നു.'), ('A', 'A', 'ഏതൊക്കെ റൂട്ടുകൾ ഉണ്ടെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ ഉണ്ടായാൽ യാത്ര എളുപ്പമാകും.')],
 'ചെറിയ കനാലുകളിലൂടെയുള്ള\nയാത്ര എപ്പോഴും മനോഹരമാണ്', topics.CTAS['shikara'][0], theme='new',
 cap_ml='വലിയ ബോട്ടുകൾക്ക് പ്രവേശിക്കാൻ കഴിയാത്ത ചെറിയ കനാലുകൾ കാണാൻ ഷിക്കാര ബോട്ടുകൾ മികച്ചതാണ്. ഏത് റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് മുൻകൂട്ടി ചോദിക്കുക. അലപ്പുഴ യാത്ര പോകുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Explore narrow canals where large boats cannot reach using shikara boats. Always ask about the exact routes beforehand. Send this to friends planning an Alleppey trip.',
 cap_mg='Valiya boat-ukalkku povan pattatha cheriya canal-kal kaanan shikara boat-ukal nallathaanu. Ethu route-ilude aanu pokunnathu ennu munkooti chodikkuka. Alleppey trip plan cheyyunna koottukaarkku ithu ayachu kodukku.')

duo('skd176', 'sunset_seeker', 'A', 'sunset', 'സൂര്യാസ്തമയം കായലിൽ കാണണം എങ്കിൽ\nഏത് സമയത്താണ് ബോട്ട് എടുക്കേണ്ടത്?', [('A', 'wide', 'ലിജോ, വൈകുന്നേരത്തെ കാഴ്ചകൾ കാണാൻ'), ('V', 'V', 'രശ്മീ, ശരിയായ സമയം തിരഞ്ഞെടുക്കണം.'), ('A', 'A', 'ഏത് സമയത്താണ് മികച്ചത് എന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കുക.'), ('V', 'wide', 'സൂര്യൻ താഴേക്ക് പോകുമ്പോഴുള്ള കാഴ്ച അതിമനോഹരമാണ്.')],
 'വൈകുന്നേരത്തെ കായൽ കാഴ്ചകൾ\nഒരിക്കലും നഷ്ടപ്പെടുത്തരുത്', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='സൂര്യാസ്തമയം കാണാൻ കായലിൽ എപ്പോഴാണ് ഇറങ്ങേണ്ടത്? മികച്ച സമയം ഏതെന്ന് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. അലപ്പുഴ യാത്ര പോകുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to catch the sunset on the backwaters? Ask the operator for the best time to start your evening ride. Send this to friends planning an Alleppey trip.',
 cap_mg='Sunset kaanan kayalil eppozhaanu irangendathu? Ettavum nalla samayam ethu ennu operator-odu munkooti chodichu manassilakkuka. Alleppey trip plan cheyyunna koottukaarkku ithu ayachu kodukku.')
