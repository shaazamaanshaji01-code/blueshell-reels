# BlueShell seed batch 01 (11 Dec 2026), topic honey. Facts only from topics.FACTS_HONEY. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("hn001", "newly_married", "A", "beach", "ഹണിമൂൺ ബോട്ടിൽ\nവേറെ ആളുകളോ?", [
 ("A","wide","നിഖിൽ, നമ്മുടെ ഹണിമൂൺ ബോട്ടിൽ വേറെ ആളുകളും കാണുമോ?"),
 ("V","V","ദിവ്യേ, അതാണ് ആദ്യം ചോദിക്കേണ്ടത്. നമ്മൾ രണ്ടുപേർക്ക് മാത്രമുള്ള ബോട്ടാണോ എന്ന്."),
 ("A","A","ബെഡ്റൂം ഫോട്ടോയിൽ കണ്ടപോലെ ആകുമോ?"),
 ("V","wide","ഫോട്ടോ മാത്രം പോരാ. ബോട്ടിന്റെ പുതിയ വീഡിയോ ചോദിക്കാം.")],
 "നിങ്ങൾ രണ്ടുപേർക്ക്\nമാത്രമുള്ള ബോട്ട്", topics.CTA_HONEYMOON, theme="faq")
duo("hn002", "surprise_planner", "B", "hotellobby", "സർപ്രൈസ് പ്ലാൻ ചെയ്തു.\nകേക്ക് ആര് ഒരുക്കും?", [
 ("A","wide","ജെയ്സൺ, അവന് ബോട്ടിൽ ഒരു സർപ്രൈസ് കൊടുക്കണം. കേക്കും ഡെക്കറേഷനും വേണം."),
 ("V","V","നീതൂ, ബോട്ടിൽ അവർ എന്തൊക്കെ ഒരുക്കും എന്ന് ആദ്യം ചോദിക്കൂ."),
 ("A","A","ബാക്കി ഞാൻ കൊണ്ടുപോകണോ?"),
 ("V","wide","അതെ. സൂര്യാസ്തമയ സമയത്ത് സർപ്രൈസ് വെച്ചാൽ ആ നിമിഷം മറക്കില്ല.")],
 "സർപ്രൈസ് സൂര്യാസ്തമയത്തിന്", topics.CTA_HONEYMOON, theme="new")
