# party: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd224', 'anniversary', 'B', 'houseboat', 'ആനിവേഴ്സറി യാത്രയിൽ ആളുകൾ എത്രയാകാം?', [('A', 'wide', 'ബൈജൂ, ആനിവേഴ്സറി യാത്രയിൽ ബോട്ടിൽ എത്രാളുകൾക്ക് സ്ഥലമുണ്ടാകും?'), ('V', 'V', 'ലക്ഷ്മീ, അത് ബോട്ടിനാകെ വ്യത്യാസപ്പെടും. ഓപ്പറേറ്ററോട് ചോദിച്ചു വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'A', 'എനിക്ക് 6 പേർ കൂടെ വരണം.'), ('V', 'wide', 'അത് ബോട്ടിനാകെ വ്യത്യാസപ്പെടും. ചോദിച്ചാൽ തന്നെ ഉറപ്പുവരുത്താം.'), ('A', 'A', 'അതെ, എനിക്ക് ചോദിക്കാം.'), ('V', 'V', 'ശരി, സുരക്ഷ മാത്രം ശ്രദ്ധിക്കൂ.'), ('A', 'wide', 'ഞാൻ അത് ചോദിച്ചു വാങ്ങും.')],
 'ചോദിച്ചു,\nഉറപ്പുവരുത്തി', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ ബോട്ടിൽ എത്രാളുകൾക്ക് സ്ഥലമുണ്ടാകും? അത് ബോട്ടിനാകെ വ്യത്യാസപ്പെടും. നിങ്ങളുടെ അടുത്ത ആനിവേഴ്സറി പ്ലാൻ ഏതു?',
 cap_en='How many guests can fit on a houseboat for an anniversary? It varies by boat. What is your next anniversary plan?',
 cap_mg='Anniversary yaathrayil boothile ethralukalkku sthalam undaakum? Athu boothinaake vyathyasappetum. Ninge adutha anniversary plan ethu?')
