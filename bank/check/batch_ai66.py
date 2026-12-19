# check: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd302', 'far_away_booker', 'B', 'office', 'ബുക്കിംഗിൽ എന്തൊക്കെ ഉൾപ്പെടും?\nവാട്സാപ്പിൽ എഴുതി വാങ്ങണം', [('A', 'wide', 'രാഹുലേ, ദൂരെ നിന്ന് ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ഭക്ഷണം, എസി സമയം, ക്രൂയിസിംഗ് സമയം എന്നിവ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'A', 'ഫോണിൽ പറഞ്ഞാൽ പോരേ? അത് വിശ്വസിക്കാമല്ലോ.'), ('V', 'wide', 'വാട്സാപ്പിൽ മെസ്സേജ് ഉണ്ടെങ്കിൽ പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാം, അതാണ് തെളിവ്.'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങളും കൃത്യമായി അതിൽ ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാം വ്യക്തമായി ഒരു മെസ്സേജ് അയക്കാൻ പറയാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വാക്കുകൾക്ക് സ്ഥാനമില്ല. എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ. സുഹൃത്തുക്കൾക്കും പങ്കുവെക്കൂ.',
 cap_en='Verbal promises mean nothing when booking a houseboat. Get everything in writing on WhatsApp. Share with friends.',
 cap_mg='Alleppey houseboat book cheyyumpol vakkukalkku sthanamilla. Ellam WhatsApp-il ezhuthi vangoo. Suhruthukkalkkum pankuvekkoo.')
