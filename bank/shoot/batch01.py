# BlueShell seed batch 01 (11 Dec 2026), topic shoot. Facts only from topics.FACTS_SHOOT. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("sh001", "prewedding", "A", "weddinghall", "പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ട്.\nഏത് സമയം?", [
 ("A","wide","ശരത്, പ്രീ-വെഡ്ഡിംഗ് ഷൂട്ട് കായലിൽ വേണം. ഉച്ചയ്ക്ക് പോയാലോ?"),
 ("V","V","കാവ്യേ, ഉച്ചയ്ക്ക് വെയിൽ കടുപ്പമാണ്. രാവിലെയോ സൂര്യാസ്തമയത്തിന് മുമ്പോ ആണ് നല്ല വെളിച്ചം."),
 ("A","A","ബോട്ടിൽ ഡ്രസ് മാറ്റാൻ?"),
 ("V","wide","എവിടെ മാറാം എന്ന് ബോട്ടിൽ നേരത്തെ ചോദിക്കണം.")],
 "വെളിച്ചം നോക്കി\nസമയം", topics.CTA_SHOOT, theme="faq")
duo("sh002", "content_creator", "B", "cafe", "ഡ്രോൺ പറത്താമോ?\nആദ്യം നോക്കൂ", [
 ("A","wide","റോഷൻ, കായൽ റീലിന് ഡ്രോൺ ഷോട്ട് വേണം."),
 ("V","V","ആൽവിൻ, ഡ്രോൺ പറത്താൻ ഇന്ത്യയിൽ അനുമതി നിയമങ്ങളുണ്ട്. പറത്തും മുമ്പ് നോക്കണം."),
 ("A","A","ബോട്ടിൽ ഷൂട്ട് ചെയ്യാമോ?"),
 ("V","wide","ബോട്ടിൽ എന്തൊക്കെ ഷൂട്ട് ചെയ്യാം എന്നും ചോദിക്കൂ. ഡെക്കിൽ സൂക്ഷിച്ച് നടക്കണം.")],
 "ആദ്യം നിയമം.\nപിന്നെ ഷോട്ട്", topics.CTA_SHOOT, theme="new")
