# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd226', 'surprise_planner', 'B', 'home', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ കിട്ടുമോ?\nഇത് ചോദിക്കണം', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ടിൽ ഹണിമൂൺ സർപ്രൈസ് ആയി കേക്കും ഡെക്കറേഷനും കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും കിട്ടും, പക്ഷെ അത് ആര് ഒരുക്കും എന്നത് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ അത് പറയാമോ?'), ('V', 'wide', 'അതെ, കേക്ക്, പൂക്കൾ കൊണ്ടുള്ള അലങ്കാരം എന്നിവയുടെ ലിസ്റ്റ് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'V', 'ഓരോ ബോട്ടിലും ഓരോ രീതിയിലായിരിക്കും ഇത് ചെയ്യുന്നത്.'), ('A', 'wide', 'എന്നാൽ ഇപ്പൊ തന്നെ വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് ഉറപ്പിക്കാം.')],
 'സർപ്രൈസ് പ്ലാനുകൾ\nവാട്സാപ്പിൽ എഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ പങ്കാളിക്ക് ഒരു സർപ്രൈസ് നൽകണോ? ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക. കൂടുതൽ അറിയാൻ മെസ്സേജ് അയക്കൂ.',
 cap_en='Planning a surprise on a houseboat? Always confirm decoration and cake details via WhatsApp before booking. Ask us how.',
 cap_mg='Houseboat-il surprise veno? Decoration karyangal nerathe WhatsApp-il chodichu urappikkaam. Kooduthal ariyaan message cheyyoo.')

duo('hnd228', 'budget_couple', 'B', 'jetty', 'സൂര്യാസ്തമയം കാണാൻ ബോട്ട് എവിടെയാകും?\nഇതറിയാമോ', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ വൈകുന്നേരത്തെ സൺസെറ്റ് കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും, പക്ഷെ ആ സമയത്ത് ബോട്ട് എവിടെയായിരിക്കുമെന്ന് ചോദിക്കണം.'), ('A', 'A', 'എല്ലാ ബോട്ടും കായലിന് നടുവിൽ നിൽക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല, ചില ബോട്ടുകൾ നേരത്തെ പാർക്ക് ചെയ്യും, അപ്പോൾ കാഴ്ചകൾ മറയാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'സൺസെറ്റ് കാണാൻ പറ്റിയ സ്ഥലത്ത് നിർത്തുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക.'), ('A', 'wide', 'ശരിയാണ്, ആ കാഴ്ച മിസ്സ് ചെയ്യാൻ പാടില്ലല്ലോ.')],
 'സൺസെറ്റ് പോയിന്റ്\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിലെ സൂര്യാസ്തമയം ഹൗസ്ബോട്ടിൽ നിന്ന് കാണാൻ പ്രത്യേക ഭംഗിയാണ്. ബോട്ട് നിർത്തുന്ന സ്ഥലം നേരത്തെ ചോദിക്കണം. ഈ വീഡിയോ സേവ് ചെയ്യൂ.',
 cap_en='Watching the sunset from a houseboat is magical. Always ask where the boat will anchor during sunset. Save this for your trip.',
 cap_mg='Sunset kaanaan boat evide park cheyyum ennariyamo? Booking samayathu ithu chodikkaan marakkalle. Save this video.')
