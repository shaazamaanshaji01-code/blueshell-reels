# BlueShell seed batch 01 (11 Dec 2026), topic group. Facts only from topics.FACTS_GROUP. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("gr001", "college_friends", "A", "park", "പത്ത് പേർക്ക്\nഒരു ബോട്ട് മതിയോ?", [
 ("A","wide","അനന്തു, നമ്മൾ പത്ത് പേരുണ്ട്. ഒരു ബോട്ടിൽ ഒതുങ്ങുമോ?"),
 ("V","V","ഗായത്രീ, അത് ബോട്ട് അനുസരിച്ച് മാറും. ഒരു ബോട്ടിൽ എത്ര പേർ ആകാം എന്ന് ചോദിക്കണം."),
 ("A","A","ഓവർനൈറ്റ് ആണെങ്കിലോ?"),
 ("V","wide","എങ്കിൽ ബെഡ്റൂം എത്ര എന്നും നോക്കണം. വേണമെങ്കിൽ രണ്ട് ബോട്ട്.")],
 "ആളെണ്ണം ആദ്യം.\nബോട്ട് പിന്നെ", topics.CTA_GROUP, theme="faq")
duo("gr002", "big_gang", "B", "teashop", "പാട്ട് വെക്കാമോ?\nആദ്യം ചോദിക്കൂ", [
 ("A","wide","വിഷ്ണൂ, ബോട്ടിൽ നമ്മുടെ സ്പീക്കർ കൊണ്ടുപോകാം, അല്ലേ?"),
 ("V","V","അനൂ, ബോട്ടിലെ പാട്ടിന്റെ നിയമം ആദ്യം ചോദിക്കണം. ഓരോ ബോട്ടിലും വേറെയാണ്."),
 ("A","A","ഗ്രൂപ്പിൽ ആളെണ്ണം മാറിയാലോ?"),
 ("V","wide","അതും നേരത്തെ ചോദിക്കണം. പിന്നെ ട്രിപ്പ് ദിവസം തർക്കമില്ല.")],
 "നിയമങ്ങൾ നേരത്തെ.\nട്രിപ്പ് അടിപൊളി", topics.CTA_GROUP, theme="new")
