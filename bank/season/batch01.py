# BlueShell seed batch 01 (11 Dec 2026), topic season. Facts only from topics.FACTS_SEASON. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("sn001", "monsoon_lover", "A", "balcony", "മഴക്കാലത്ത്\nഹൗസ്ബോട്ട് പോകാമോ?", [
 ("A","wide","വിവേക്, മഴക്കാലത്ത് ഹൗസ്ബോട്ട് പോയാലോ? പച്ചപ്പ് കാണാൻ നല്ലതല്ലേ?"),
 ("V","V","അമ്മൂ, പോകാം. പക്ഷേ യാത്രയ്ക്ക് മുമ്പ് കാലാവസ്ഥാ ഫോർകാസ്റ്റ് നോക്കണം."),
 ("A","A","മഴ കാരണം നടന്നില്ലെങ്കിലോ?"),
 ("V","wide","മഴ കാരണം ക്യാൻസൽ ആയാലുള്ള നിയമം ബുക്ക് ചെയ്യുമ്പോഴേ എഴുതി വാങ്ങണം.")],
 "മഴ ഭംഗിയാണ്.\nപ്ലാൻ ഉറപ്പാക്കൂ", topics.CTA_MONSOON, theme="faq")
duo("sn002", "festival_seeker", "B", "ferry", "വള്ളംകളി കാണണം.\nതീയതി ഉറപ്പാണോ?", [
 ("A","wide","ടോണീ, നെഹ്റു ട്രോഫി വള്ളംകളി ഓഗസ്റ്റിലെ രണ്ടാം ശനിയാഴ്ച അല്ലേ?"),
 ("V","V","മീരേ, സാധാരണ അങ്ങനെയാണ്. പക്ഷേ ചില വർഷം തീയതി മാറും. പ്രഖ്യാപിച്ച തീയതി നോക്കണം."),
 ("A","A","അന്ന് ബോട്ട് കിട്ടുമോ?"),
 ("V","wide","ആ ദിവസങ്ങളിൽ തിരക്കാണ്. നേരത്തെ പ്ലാൻ ചെയ്യൂ.")],
 "വള്ളംകളി ദിവസം\nനേരത്തെ പ്ലാൻ", topics.CTA_SEASON, theme="faq")
