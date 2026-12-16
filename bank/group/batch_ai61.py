# group: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd297', 'office_friends', 'A', 'office', 'ഓഫീസ് ട്രിപ്പിൽ ആളുകൾ കൂടിയാൽ?', [('A', 'wide', 'രാഹുലേ, ട്രിപ്പ് ഡേറ്റിൽ ഒരു സഹോദരൻ കൂടി വന്നു. എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ബോട്ടിന്റെ കപ്പാസിറ്റി കണക്കെടുക്കൂ. അധികം ആളുകൾക്ക് പറ്റില്ല.'), ('A', 'A', 'അപ്പോൾ ബോട്ട് മാറ്റണം?'), ('V', 'wide', 'നാളെ ബോട്ട് ഒഴിവുണ്ടോ എന്ന് ചോദിക്കൂ. എഴുതി ഉറപ്പിക്കൂ.'), ('V', 'V', 'ഇത് ചെയ്താൽ പ്രശ്നങ്ങൾ ഇല്ല. സമയം അറിയാം.'), ('A', 'wide', 'നാളെ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'ഓഫീസ് ട്രിപ്പ്\nപ്ലാനിംഗിൽ അയയ്ക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='ഗ്രൂപ്പ് സൈസ് മാറുമ്പോൾ ബോട്ടിന്റെ കപ്പാസിറ്റി പരിശോധിക്കണം. എഴുതിയ ഉത്തരം സുരക്ഷിക്കുന്നത് നല്ലത്. നിങ്ങളുടെ ഓഫീസ് ട്രിപ്പ് ഏപ്പോഴാണ്?',
 cap_en='Check boat capacity if group size changes. Keep written confirmation. When is your office trip?',
 cap_mg='Group size maarumbaalum boat-inum kappasiti parishodhikkunam. Ezhuthiya utharam surakshikkunam nallath. Neengude office trip epozhan?')

duo('grd299', 'big_gang', 'A', 'jetty', '2 ബോട്ട് വേണോ? എങ്ങനെ ചോദിക്കും?', [('A', 'wide', 'അജ്മലേ, 12 പേർ ഉണ്ട്. ഒരു ബോട്ട് മതിയോ? രണ്ട് വേണോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ടിന്റെ കപ്പാസിറ്റി അറിയില്ല. അത് ചോദിച്ച് എഴുതി വാങ്ങൂ.'), ('A', 'A', 'രണ്ട് ബോട്ട് വേണ്ടിയാൽ എങ്ങനെ?'), ('V', 'wide', 'രണ്ട് ബോട്ടും അതേ സമയത്തിൽ ഓടാൻ പറ്റുമോ എന്ന് ചോദിക്കൂ.'), ('V', 'V', 'ഇത് മുൻകൂട്ടി ചെയ്താൽ ജെറ്റിയിൽ തർക്കങ്ങൾ ഇല്ല.'), ('A', 'wide', 'രണ്ട് ബോട്ടിന്റെ സമയം ചോദിക്കാം.')],
 'വലിയ ഗ്രൂപ്പിന്\nഈ അറിവ് വേണം', topics.CTAS['group'][0], theme='crm',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് രണ്ട് ബോട്ട് വേണ്ടിയാൽ സമയം മത്സമിക്കണം. എഴുതിയ ഉത്തരം സുരക്ഷിക്കുന്നത് നല്ലത്. നിങ്ങളുടെ ഗ്രൂപ്പ് എത്ര പേർ?',
 cap_en='If two boats are needed, check timing alignment. Keep written proof. How many in your group?',
 cap_mg='Valiya groups-ku randu boat ventiyaaalum samayam mathasikkunam. Ezhuthiya utharam surakshikkunam nallath. Neengude group enthu peru?')
