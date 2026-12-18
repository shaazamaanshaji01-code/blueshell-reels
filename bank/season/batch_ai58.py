# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd284', 'winter_visitor', 'A', 'home', 'ക്രിസ്മസ് ന്യൂഇയർ പ്ലാൻ ഉണ്ടോ?\nഇപ്പോഴേ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പെടും!', [('A', 'wide', 'അരുണേ, ഡിസംബർ അവസാന ആഴ്ച അലപ്പുഴയിൽ ഒരു ബോട്ട് കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, ആ സമയത്ത് ഭയങ്കര തിരക്കായിരിക്കും, ഹൗസ്ബോട്ടുകൾ നേരത്തെ ബുക്ക് ചെയ്യണം.'), ('A', 'A', 'ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'ചെക്ക് ഇൻ ടൈമും ഭക്ഷണത്തിന്റെ കാര്യവും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'സീസൺ ആയതുകൊണ്ട് അവസാന നിമിഷം നോക്കിയാൽ ഒന്നും കിട്ടില്ല.'), ('A', 'wide', 'അതുകൊണ്ട് ഇപ്പോഴേ അന്വേഷിച്ചു ഉറപ്പിക്കുന്നത് തന്നെയാണ് നല്ലത്.')],
 'സീസൺ തിരക്ക്\nഇപ്പോഴേ പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് അലപ്പുഴയിൽ വലിയ തിരക്കായിരിക്കും. ഇഷ്ടപ്പെട്ട ബോട്ട് കിട്ടാൻ നേരത്തെ പ്ലാൻ ചെയ്യുക. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക.',
 cap_en='Planning a Christmas or New Year trip to Alleppey? Boats get fully booked very fast during this season. Make sure to get your booking details in writing.',
 cap_mg='Christmas New Year plan ippozhe cheythillenkil Alleppey full aakum. Ishtappetta boat kittan nerathe nokkanam. Ellam WhatsAppil ezhuthi vangunnu ennu urappakku. Season ennu comment cheyyu.')
