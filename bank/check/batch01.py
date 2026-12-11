# BlueShell seed batch 01 (11 Dec 2026), topic check. Facts only from topics.FACTS_CHECK. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("ck001", "online_booker", "A", "office", "ഫോട്ടോയിൽ കണ്ട\nബോട്ട് അല്ലെങ്കിലോ?", [
 ("A","wide","രാഹുൽ, ഓൺലൈനിൽ ഫോട്ടോ കണ്ട് ബോട്ട് ബുക്ക് ചെയ്യാൻ പോവുകയാണ്."),
 ("V","V","നേഹേ, ഫോട്ടോ മാത്രം പോരാ. ബോട്ടിന്റെ പേരും പുതിയ ഒരു വീഡിയോയും ചോദിക്കൂ."),
 ("A","A","പിന്നെ എന്തൊക്കെ?"),
 ("V","wide","എന്തൊക്കെ ഉൾപ്പെടും, അഡ്വാൻസ് റസീറ്റ്, ക്യാൻസൽ ചെയ്താലുള്ള നിയമം. എല്ലാം എഴുതി.")],
 "വീഡിയോ ചോദിക്കൂ.\nഎഴുതി വാങ്ങൂ", topics.CTA_CHECKLIST, theme="faq")
duo("ck002", "far_away_booker", "B", "airport", "ബോർഡിംഗ് എവിടെ?\nആരെ വിളിക്കും?", [
 ("A","wide","റഫീഖേ, ബോട്ട് ബുക്ക് ചെയ്തു. പക്ഷേ എവിടെ വന്ന് കയറണം എന്നറിയില്ല."),
 ("V","V","ഷമീറേ, കൃത്യമായ ബോർഡിംഗ് പോയിന്റ് ഇപ്പോഴേ ചോദിക്കൂ. ആ ദിവസം വിളിക്കാൻ ഒരു നമ്പറും."),
 ("A","A","ലൈഫ് ജാക്കറ്റ്?"),
 ("V","wide","എല്ലാവർക്കും ഉണ്ടോ എന്നും ചോദിക്കണം. കുട്ടികളുടെ സൈസ് അടക്കം.")],
 "എവിടെ, എപ്പോൾ,\nആരെ വിളിക്കണം", topics.CTA_CHECKLIST, theme="faq")
