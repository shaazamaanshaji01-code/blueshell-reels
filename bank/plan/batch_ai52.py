# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld256', 'out_of_state', 'B', 'home', 'തമിഴ്നാട് കർണാടക ആളുകൾ അറിയേണ്ടത്', [('A', 'wide', 'അരുണേ, ഞങ്ങൾ ഇതര സംസ്ഥാനത്തു നിന്നാണ് വരുന്നത്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, വരുന്ന വഴിയിലെ ട്രാഫിക്കും സമയവും മുൻകൂട്ടി കണക്കാക്കണം.'), ('A', 'A', 'നേരെ ബോട്ട് ജെട്ടിയിലേക്ക് എത്താമോ?'), ('V', 'wide', 'യാത്രാ വേളയിൽ ലഗ്ഗജും മറ്റും കരുതുമ്പോൾ ശ്രദ്ധ വേണം.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പ് വഴി ചോദിച്ച് എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഞങ്ങൾ വരുന്ന വഴി എല്ലാം മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കാം.')],
 'മറ്റ് സംസ്ഥാനങ്ങളിൽ\nനിന്നും വരുമ്പോൾ', topics.CTAS['plan'][0], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്നും ആലപ്പുഴയിലേക്ക് വരുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.\nഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to know when coming to Alappuzha from other states.\nSend this to your friends.',
 cap_mg='Matte samsthangalil ninnu Alleppey-ilekku varumbol arinjirikkenda pradhana karyangal.\nIthu ningalude suhruthukalkku ayachu kodukku.')
