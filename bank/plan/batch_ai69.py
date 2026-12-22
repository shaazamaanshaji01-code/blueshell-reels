# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld350', 'multi_day_kerala', 'A', 'houseboat', 'ബോട്ട് റൂട്ടും സമയവും എങ്ങനെ അറിയാം?', [('A', 'wide', 'ബൈജൂ, ബോട്ട് യാത്രയിൽ റൂട്ട് വ്യത്യാസപ്പെടാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഉവ്വ്, റൂട്ടും ക്രൂയിസിംഗ് സമയവും ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'ഇത് എങ്ങനെ ഉറപ്പുവരുത്തണം?'), ('V', 'wide', 'ബുക്ക് ചെയ്യും മുൻപ് വാട്സാപ്പിൽ റൂട്ട് ചോദിച്ചു വാങ്ങുക.'), ('V', 'V', 'എസി സമയവും അതിൽ തന്നെ വ്യക്തമായി ചോദിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചു വാങ്ങാം.')],
 'റൂട്ടും സമയവും\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഈ റീൽ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ. ബോട്ട് റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിക്കുക.',
 cap_en='Send this reel to your friend planning an Alleppey trip. Ask for route and time on WhatsApp.',
 cap_mg='Ee reel Alleppey yatra plan cheyyunna ningalude suhruthinu ayachu kodukku. Route um samayavum WhatsApp-il chodikkuka.')

