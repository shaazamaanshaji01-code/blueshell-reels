# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd006', 'hr_planner', 'B', 'office', 'ടിം ഔട്ട്ഗ് ബുക്ക് ചെയ്യും മുൻപ്\nഇത് ചോദിക്കൂ\nഅല്ലെങ്കിൽ ബുദ്ധിമുട്ട്', [('A', 'wide', 'രാഹുലേ, ബോട്ട് ബുക്ക് ചെയ്തു, പക്ഷേ ഓഫീസിൽ നിന്ന് ആരാണ് ബോർഡ് ചെയ്യേണ്ടത് എന്ന് സംശയം.'), ('V', 'V', 'നേഹേ, എടിഎംഎസ് പ്രിവ്യൂ ചെയ്ത് ഇത് വൈറ്റ് ഇൻ ചെയ്തോ?'), ('A', 'A', 'ശരി, ഇടനാഴിയിലെ ഫോണിൽ നിന്ന് നമ്പർ നൽകി, വൈറ്റ് ഇൻ ചെയ്ത് സേവ് ചെയ്യൂ.'), ('V', 'wide', 'ഒരു നമ്പർ മാത്രം മതി, ബാക്കി എല്ലാം അയാൾ കൈകാര്യം ചെയ്യും.')],
 'ഒരു കോൺടാക്റ്റ് മാത്രം\nഓഫീസിൽ നിന്ന്', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടിം ഔട്ട്ഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ഏറ്റവും വലിയ പിശക് ഒന്നിലധികം പേർക്ക് നമ്പർ നൽകുക എന്നതാണ്. ഒരു ഒറ്റ കോൺടാക്റ്റ് നിശ്ചയിച്ച്, ബോർഡിംഗ് പോയിന്റ് ഉൾപ്പെടെ എല്ലാം വൈറ്റ് ഇൻ ചെയ്ത് സേവ് ചെയ്യൂ. നിങ്ങളുടെ ടീം ഇപ്പോൾ ഏത് ഊട്ടിപ്പാട്ടത്തിലാണ്?',
 cap_en='The biggest mistake in team outings is giving multiple contact numbers. Designate one single point of contact and get the boarding point in writing on WhatsApp. Which stage is your team planning at right now?',
 cap_mg='Team outing plan cheyyumbol ethu valli pishak onniladhu contact numbers neermu nalku. One single point of contact niṣṭhai cha, boarding point uḷppeḍe ellam white in cheythu save cheyyu. Ningalude team ipole ethi uttipaattuḷilaa?')
