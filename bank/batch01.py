# BlueShell seed batch 01 (11 Dec 2026), topic co = day cruise vs overnight (keyword BOAT / OVERNIGHT).
# Short format: hook <= 7 words, 4 lines, quotable last line. Facts only from topics.FACTS_CO. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
CTA_BOAT, CTA_OVERNIGHT = topics.CTA_BOAT, topics.CTA_OVERNIGHT
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = CTA_BOAT, CTA_OVERNIGHT, CTA_BOAT, CTA_OVERNIGHT   # names the engine expects for topic co

duo("bt001", "first_timer", "A", "ferry", "ഓവർനൈറ്റ് എടുത്താൽ\nകൂടുതൽ കാണാം?", [
 ("A","wide","ടോണീ, ഓവർനൈറ്റ് ഹൗസ്ബോട്ട് എടുത്താൽ രാത്രിയും കായൽ കാണാമല്ലോ?"),
 ("V","V","അങ്ങനെയല്ല മീരേ. രാത്രി ബോട്ട് ഒരിടത്ത് നിർത്തും. പകലാണ് യാത്ര."),
 ("A","A","അപ്പോ ഓവർനൈറ്റ് എന്തിനാ?"),
 ("V","wide","ബോട്ടിലെ ശാന്തമായ രാത്രിയും രാവിലത്തെ കായലും. അതിനാണ് ഓവർനൈറ്റ്.")],
 "കാഴ്ചയ്ക്ക് ഡേ ക്രൂയിസ്.\nഅനുഭവത്തിന് ഓവർനൈറ്റ്", CTA_BOAT, theme="faq")
duo("bt002", "short_visit", "A", "railway", "ഒരു ദിവസം മാത്രം.\nഹൗസ്ബോട്ട് നടക്കുമോ?", [
 ("A","wide","ദിനേശേ, ആലപ്പുഴയിൽ ഒരു ദിവസമേ ഉള്ളൂ. ഹൗസ്ബോട്ട് പറ്റുമോ?"),
 ("V","V","ഷീബേ, ഡേ ക്രൂയിസ് ഉണ്ട്. കുറച്ച് മണിക്കൂർ കായലിൽ, അന്ന് തന്നെ തിരിച്ച്."),
 ("A","A","അതിലും കുറവ് സമയമാണെങ്കിലോ?"),
 ("V","wide","എങ്കിൽ ഒരു ചെറിയ ഷിക്കാര റൈഡ്. സമയം നോക്കി തിരഞ്ഞെടുത്താൽ മതി.")],
 "സമയം നോക്കി\nട്രിപ്പ് തിരഞ്ഞെടുക്കൂ", CTA_BOAT, theme="faq")
duo("bt003", "weekend_couple", "B", "balcony", "എസി രാത്രി മുഴുവൻ\nഉണ്ടാകുമോ?", [
 ("A","wide","വിവേക്, ഓവർനൈറ്റ് ബോട്ടിൽ എസി രാത്രി മുഴുവൻ ഉണ്ടാകുമല്ലോ?"),
 ("V","V","അമ്മൂ, അത് ബോട്ട് അനുസരിച്ച് മാറും. എപ്പോഴൊക്കെ എസി ഉണ്ടാകും എന്ന് ചോദിക്കണം."),
 ("A","A","ചെക്ക്-ഇൻ സമയവും?"),
 ("V","wide","അതും ചോദിക്കണം. എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങിയാൽ പിന്നെ സംശയമില്ല.")],
 "ചോദിച്ച് ഉറപ്പിച്ച്\nഎഴുതി വാങ്ങൂ", CTA_OVERNIGHT, theme="faq")
