# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd287', 'festival_seeker', 'A', 'jetty', 'ഓണം സീസണിൽ റൂട്ട് മാറാൻ സാധ്യതയുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ഓണം സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ പ്രത്യേകം ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'ഫാത്തിമാ, ഉത്സവ സീസണിൽ കായലിൽ വലിയ തിരക്ക് അനുഭവപ്പെടാറുണ്ട്.'), ('A', 'A', 'അപ്പോൾ റൂട്ടിൽ എന്തെങ്കിലും മാറ്റം വരുമോ?'), ('V', 'wide', 'തിരക്ക് കാരണം ചിലപ്പോൾ സർവീസ് റൂട്ടും സമയവും മാറിയേക്കാം.'), ('V', 'V', 'അതുകൊണ്ട് ബോട്ടുടമയോട് കൃത്യമായ റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് വാങ്ങണം.'), ('A', 'wide', 'എന്നാൽ റൂട്ടിന്റെ കാര്യം വ്യക്തമായി ചോദിച്ചേക്കാം.')],
 'റൂട്ടുകൾ നേരത്തെ\nചോദിച്ച് ഉറപ്പാക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴ ഹൗസ്ബോട്ട് പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. റൂട്ടും സമയവും ബോട്ട് ഉടമയോട് വാട്സാപ്പിൽ ചോദിച്ച് വാങ്ങുക. ഓണത്തിന് പ്ലാൻ ഉണ്ടോ?',
 cap_en='Points to note while taking a houseboat during the Onam season. Confirm routes and timings via WhatsApp. Any Onam plans?',
 cap_mg='Onam season-il Alleppey houseboat pokumpol ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. Route-um samayam-um WhatsApp-il chodikkaam. Onathin plan undo?')
