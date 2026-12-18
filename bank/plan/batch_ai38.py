# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld185', 'out_of_state', 'B', 'jetty', 'തമിഴ്നാട് കർണാടക ആളുകൾ\nഇതറിയാതെ ആലപ്പുഴയ്ക്ക് വരരുത്', [('A', 'wide', 'അജ്മലേ, ഞാൻ തമിഴ്നാട്ടിൽ നിന്നാണ് വരുന്നത് ആലപ്പുഴയിൽ എത്തുമ്പോൾ ശ്രദ്ധിക്കാൻ എന്തെങ്കിലും?'), ('V', 'V', 'ഫാത്തിമാ, ആലപ്പുഴയിൽ റെയിൽവേ സ്റ്റേഷൻ ഉണ്ടെങ്കിലും ദൂരസ്ഥലങ്ങളിൽ നിന്നുള്ളവർ ട്രെയിൻ സമയം നോക്കണം.'), ('A', 'A', 'ട്രെയിൻ വൈകിയാൽ ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'wide', 'ചെക്ക് ഇൻ സമയം ഓരോ ബോട്ടിനും മാറും അത് മുൻകൂട്ടി ഉറപ്പാക്കണം.'), ('V', 'V', 'റൂട്ടും ഭക്ഷണവും ബെഡ്റൂം എണ്ണവും എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'എല്ലാ കാര്യങ്ങളും വ്യക്തമായി ചോദിച്ചറിഞ്ഞു വരുന്നത് തന്നെയാ നല്ലത്.')],
 'വിവരങ്ങൾ ചോദിച്ചറിഞ്ഞു\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='തമിഴ്നാട്, കർണാടക എന്നിവിടങ്ങളിൽ നിന്ന് ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്നവർ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങളുടെ യാത്രാ സമയം കൃത്യമായി പ്ലാൻ ചെയ്യൂ. എപ്പോഴാണ് വരുന്നത്?',
 cap_en='Important tips for travelers coming from Tamil Nadu or Karnataka to Alleppey. Always confirm check-in times and details in writing. Planning a trip soon?',
 cap_mg='Tamil Nadu / Karnataka-il ninnu varunnavar ariyendathu. Boat details ellam WhatsApp-il chodichu urappu varuthuka. Ningal eppozha varunnath?')
