# BlueShell seed batch 01 (11 Dec 2026), topic family. Facts only from topics.FACTS_FAMILY. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("fm001", "kids_small", "A", "home", "കുട്ടികളുമായി ബോട്ട്.\nപേടിക്കണോ?", [
 ("A","wide","അരുൺ, മോന് നാല് വയസ്സ്. ബോട്ടിൽ കൊണ്ടുപോകാൻ പേടിയുണ്ട്."),
 ("V","V","സ്നേഹേ, കുട്ടിയുടെ സൈസിലുള്ള ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് ആദ്യം ചോദിക്കാം."),
 ("A","A","പിന്നെ ഡെക്കിലോ?"),
 ("V","wide","അരികിലും മുകളിലെ ഡെക്കിലും കുട്ടിയുടെ കൂടെ എപ്പോഴും ഒരാൾ വേണം.")],
 "ലൈഫ് ജാക്കറ്റ് ആദ്യം.\nശ്രദ്ധ എപ്പോഴും", topics.CTA_FAMILY, theme="faq")
duo("fm002", "elders_trip", "A", "veranda", "അമ്മൂമ്മയ്ക്ക് ബോട്ടിൽ\nകയറാൻ പറ്റുമോ?", [
 ("A","wide","ബാലാ, അമ്മയ്ക്ക് കാൽമുട്ട് വേദനയാണ്. ബോട്ടിൽ കയറാൻ പറ്റുമോ?"),
 ("V","V","ശാന്തേ, ജെട്ടിയിൽ നിന്ന് ബോട്ടിലേക്ക് എങ്ങനെ കയറണം, സ്റ്റെപ്പുകൾ എത്ര എന്ന് ചോദിക്കാം."),
 ("A","A","ടോയ്‌ലറ്റ് താഴെ തന്നെ വേണം."),
 ("V","wide","അതും ചോദിക്കണം. മുതിർന്നവർക്ക് സൗകര്യമാണോ എന്ന് നോക്കിയിട്ട് മാത്രം ഉറപ്പിക്കാം.")],
 "മുതിർന്നവരുടെ സൗകര്യം\nആദ്യം ചോദിക്കൂ", topics.CTA_FAMILY, theme="faq")
