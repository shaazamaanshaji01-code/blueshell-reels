# BlueShell seed batch 01 (11 Dec 2026), topic party. Facts only from topics.FACTS_PARTY. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("pt001", "birthday", "A", "kitchen", "ബോട്ടിൽ ബർത്ത്ഡേ.\nകേക്ക് എങ്ങനെ?", [
 ("A","wide","രാജേഷേ, മോളുടെ ബർത്ത്ഡേ ബോട്ടിൽ ആഘോഷിച്ചാലോ?"),
 ("V","V","ബിന്ദൂ, ബോട്ടിൽ എന്തൊക്കെ ഒരുക്കാം, നമ്മൾ എന്ത് കൊണ്ടുവരണം എന്ന് ആദ്യം ചോദിക്കാം."),
 ("A","A","മെഴുകുതിരി കത്തിക്കാമോ?"),
 ("V","wide","ഡെക്കിൽ തീ ശ്രദ്ധിക്കണം. ലളിതമായി ചെയ്താൽ സുരക്ഷിതമായി ആഘോഷിക്കാം.")],
 "ലളിതമായി,\nസുരക്ഷിതമായി", topics.CTA_CELEBRATE, theme="faq")
duo("pt002", "proposal", "B", "beach", "ബോട്ടിൽ പ്രൊപ്പോസ്.\nസമയം എപ്പോൾ?", [
 ("A","wide","നിഖിൽ, നീ അവളോട് ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ പോവല്ലേ? എപ്പോൾ?"),
 ("V","V","ദിവ്യേ, സൂര്യാസ്തമയ സമയത്ത് ബോട്ട് വെള്ളത്തിലാണോ എന്ന് ആദ്യം ചോദിക്കണം."),
 ("A","A","ഫോട്ടോ ആര് എടുക്കും?"),
 ("V","wide","അതും നേരത്തെ തീരുമാനിക്കണം. ആ നിമിഷം ഒരിക്കലേ വരൂ.")],
 "ആ നിമിഷം\nഒരിക്കലേ വരൂ", topics.CTA_CELEBRATE, theme="new")
