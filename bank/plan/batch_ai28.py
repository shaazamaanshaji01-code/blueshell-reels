# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld139', 'out_of_state', 'B', 'railway', 'തമിഴ്നാട് കർണാടകയിൽ നിന്ന്\nവരുന്നവർ അറിയേണ്ടത്', [('A', 'wide', 'ദിനേശേ, അയൽ സംസ്ഥാനങ്ങളിൽ നിന്ന് വരുമ്പോൾ ട്രെയിൻ വൈകാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'ഷീബേ, സാധ്യതയുണ്ട്. അതുകൊണ്ട് ചെക്ക് ഇൻ സമയം വൈകിയാൽ എന്ത് ചെയ്യുമെന്ന് ചോദിക്കണം.'), ('A', 'A', 'റൂട്ട്, ഭക്ഷണം, ബോട്ട് മാറുന്നുണ്ടോ എന്നിവ വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കാം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങുന്നത് അവസാന നിമിഷത്തെ ബുദ്ധിമുട്ട് ഒഴിവാക്കും.')],
 'യാത്രയ്ക്ക് മുൻപ് വിവരങ്ങൾ\nഎഴുതി ചോദിച്ചു വാങ്ങൂ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='തമിഴ്നാട്, കർണാടക എന്നിവിടങ്ങളിൽ നിന്ന് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്നവർ ട്രെയിൻ സമയം പ്രത്യേകം ശ്രദ്ധിക്കുക. എല്ലാ വിവരങ്ങളും വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. ഈ വീഡിയോ ഷെയർ ചെയ്യൂ.',
 cap_en='Coming from Tamil Nadu or Karnataka for an Alleppey houseboat trip? Keep an eye on train timings and confirm all details via WhatsApp. Share this video.',
 cap_mg='Tamil Nadu, Karnataka enniidangalil ninnu varunnavar train samayam shraddhikkanam. Ellaa vivarangalum WhatsApp-il chothichu urappakkuka. Ee video share cheyyoo.')
