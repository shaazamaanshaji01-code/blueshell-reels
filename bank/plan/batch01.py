# BlueShell seed batch 01 (11 Dec 2026), topic plan. Facts only from topics.FACTS_PLAN. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("pl001", "airport_arrival", "A", "airport", "എയർപോർട്ടിൽ ഇറങ്ങി.\nഇനി ആലപ്പുഴ?", [
 ("A","wide","റഫീഖേ, കൊച്ചി എയർപോർട്ടിൽ ഇറങ്ങി നേരെ ഹൗസ്ബോട്ടിൽ കയറാമെന്ന് വിചാരിച്ചു."),
 ("V","V","ഷമീറേ, ബോട്ടിന്റെ ബോർഡിംഗ് സമയം ആദ്യം ചോദിക്കൂ. റോഡിൽ തിരക്ക് മാറും."),
 ("A","A","എപ്പോ ഇറങ്ങണം?"),
 ("V","wide","ബോർഡിംഗിന് നല്ല മുമ്പേ എത്തുന്ന രീതിയിൽ ഫ്ലൈറ്റ് നോക്കൂ.")],
 "ബോർഡിംഗ് സമയം\nനോക്കി യാത്ര", topics.CTA_PLAN, theme="faq")
duo("pl002", "nri_family", "B", "homestay", "ബോട്ടിന് മുമ്പ്\nഒരു രാത്രി?", [
 ("A","wide","ജോമോനേ, ഗൾഫിൽ നിന്ന് വരുന്ന ഫാമിലി നേരെ ബോട്ടിൽ കയറിയാൽ ക്ഷീണിക്കില്ലേ?"),
 ("V","V","ടീനേ, ബോട്ടിന് മുമ്പ് ഒരു രാത്രി സ്റ്റേ വെച്ചാൽ നന്നായി വിശ്രമിക്കാം."),
 ("A","A","ലഗേജ്?"),
 ("V","wide","ബോട്ടിലെ മുറി ചെറുതാണ്. കുറച്ച് മാത്രം കൊണ്ടുപോകൂ.")],
 "വിശ്രമിച്ച്,\nലൈറ്റായി യാത്ര", topics.CTA_PLAN, theme="new")
