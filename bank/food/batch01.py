# BlueShell seed batch 01 (11 Dec 2026), topic food. Facts only from topics.FACTS_FOOD. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("fd001", "seafood_lover", "A", "kitchen", "കരിമീൻ ഉറപ്പായും\nകിട്ടുമോ?", [
 ("A","wide","രാജേഷേ, ഹൗസ്ബോട്ടിൽ കരിമീൻ ഉറപ്പായും കിട്ടുമല്ലോ?"),
 ("V","V","ബിന്ദൂ, മെനു ഓരോ ബോട്ടിലും വേറെയാണ്. കരിമീൻ ചോദിച്ചാൽ കിട്ടുമോ എന്ന് നേരത്തെ ചോദിക്കണം."),
 ("A","A","ഏതൊക്കെ നേരത്തെ ഭക്ഷണം ഉണ്ടാകും?"),
 ("V","wide","അതും ചോദിച്ച് വാട്സാപ്പിൽ എഴുതി വാങ്ങൂ. പിന്നെ അത്ഭുതമൊന്നുമില്ല.")],
 "മെനു ചോദിച്ച്\nഎഴുതി വാങ്ങൂ", topics.CTA_FOOD, theme="faq")
duo("fd002", "veg_family", "A", "home", "ഞങ്ങൾ വെജാണ്.\nബോട്ടിൽ ഫുഡ്?", [
 ("A","wide","അരുൺ, നമ്മൾ മുഴുവൻ വെജ് ആണ്. ബോട്ടിൽ ഫുഡ് പ്രശ്നമാകുമോ?"),
 ("V","V","സ്നേഹേ, ബുക്ക് ചെയ്യുമ്പോഴേ പറഞ്ഞാൽ മതി. വെജ് ഭക്ഷണം ഉണ്ടോ എന്ന് ചോദിക്കാം."),
 ("A","A","കുട്ടികൾക്ക് എരിവ് കുറച്ച്?"),
 ("V","wide","അതും പറയൂ. ആദ്യം പറഞ്ഞാൽ എല്ലാവർക്കും ഇഷ്ടമുള്ളത് കിട്ടും.")],
 "ആദ്യം പറഞ്ഞാൽ\nഇഷ്ടമുള്ള ഫുഡ്", topics.CTA_FOOD, theme="faq")
