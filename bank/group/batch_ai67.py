# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd330', 'bachelor_trip', 'A', 'sunset', 'ഗ്രൂപ്പായി വരുമ്പോൾ രണ്ട് ബോട്ട് വേണോ?', [('A', 'wide', 'ലിജോ, വലിയൊരു ഗ്രൂപ്പായി വരുമ്പോൾ രണ്ട് ബോട്ട് എടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'രശ്മീ, അത് നിങ്ങളുടെ ആളുകളുടെ എണ്ണത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'എങ്ങനെയാണ് അത് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'ഒരു ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്ന് ഓരോ ബോട്ട് ഉടമയും പറയും.'), ('V', 'V', 'ആളുകൾ കൂടുതലാണെങ്കിൽ രണ്ട് ബോട്ട് കോർഡിനേറ്റ് ചെയ്യേണ്ടി വരും.'), ('A', 'wide', 'ആളുകളുടെ എണ്ണം നോക്കി ഇത് തീരുമാനിക്കാം.')],
 'രണ്ട് ബോട്ട് വേണ്ടിവന്നാൽ\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് ഒരു ബോട്ട് മതിയോ അതോ രണ്ട് ബോട്ട് വേണമോ? എങ്ങനെ പ്ലാൻ ചെയ്യണം എന്ന് അറിയുക.',
 cap_en='Do big groups need two houseboats in Alleppey? Plan according to your group size. Share with friends.',
 cap_mg='Valiya groups-nu oru boat mathiyo atho randu boat veno? Plan cheyyunna vidham ithan.')
