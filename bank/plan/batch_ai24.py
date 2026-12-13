# plan: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld121', 'out_of_state', 'A', 'railway', 'തമിഴ്നാട് കർണാടക ആളുകൾ ഇതറിയാതെ വരരുത്', [('A', 'wide', 'ദിനേശേ, അയൽസംസ്ഥാനങ്ങളിൽ നിന്ന് വരുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ഷീബേ, ട്രെയിൻ അല്ലെങ്കിൽ റോഡ് മാർഗ്ഗം സമയത്ത് എത്താൻ പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'എത്തുന്ന സമയവും ബോട്ടിന്റെ ചെക്ക് ഇൻ സമയവും ഒത്തുപോകണം.'), ('V', 'wide', 'സമയക്രമം മുൻകൂട്ടി വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'തമിഴ്നാട് കർണാടക സുഹൃത്തിന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['plan'][0], theme='faq',
 cap_ml='തമിഴ്നാട്, കർണാടക എന്നിവിടങ്ങളിൽ നിന്ന് ആലപ്പുഴയിലേക്ക് വരുന്നവർ ചെക്ക് ഇൻ സമയം കൃത്യമായി പ്ലാൻ ചെയ്യണം. ലഗ്ഗേജ് വെക്കാനും മറ്റും മുൻകൂട്ടി സമയം കണ്ടെത്തുക. ഈ വിവരങ്ങൾ തമിഴ്നാട് അല്ലെങ്കിൽ കർണാടകയിൽ നിന്നുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Traveling from Tamil Nadu or Karnataka to Alleppey? Plan your arrival according to the check-in times and get all confirmation over WhatsApp. Send this to a friend coming from outside Kerala.',
 cap_mg='Tamil Nadu / Karnataka-il ninnu varunnavar ariyendathu enthanu? Check-in samayam mumpu ariyukayannu vendathu. Ee video ningalude friend-nu ayachu kodukkoo.')
