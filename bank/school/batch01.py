# BlueShell seed batch 01 (11 Dec 2026), topic school. Facts only from topics.FACTS_SCHOOL. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("sc001", "school_teacher", "A", "classroom", "അമ്പത് കുട്ടികൾ.\nബോട്ട് ട്രിപ്പ്?", [
 ("A","wide","ആദർശ്, അമ്പത് കുട്ടികളെ ബോട്ട് ട്രിപ്പിന് കൊണ്ടുപോകണം. പേടിയാണ്."),
 ("V","V","നിമ്മീ, ഓരോ കുട്ടിക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് ആദ്യം ഉറപ്പാക്കൂ."),
 ("A","A","ഡെക്കിൽ കുട്ടികൾ ഓടിയാലോ?"),
 ("V","wide","എപ്പോഴും അധ്യാപകർ കൂടെ വേണം. ഒരു കോൺടാക്ട് പേഴ്സണും.")],
 "ഓരോ കുട്ടിക്കും\nലൈഫ് ജാക്കറ്റ്", topics.CTA_TRIP, theme="faq")
duo("sc002", "college_rep", "B", "canteen", "കോളേജ് ടൂർ.\nആര് പ്ലാൻ ചെയ്യും?", [
 ("A","wide","അമൽ, കോളേജ് ടൂറിന് ബോട്ട് വേണം. എല്ലാവരും എന്നെ വിളിക്കുന്നു."),
 ("V","V","ആതിരേ, ഒരാൾ മാത്രം കോൺടാക്ട് ആകട്ടെ. ആളെണ്ണവും സമയവും ആദ്യം ഉറപ്പിക്കൂ."),
 ("A","A","കോളേജ് കത്ത് വേണോ?"),
 ("V","wide","കോളേജ് ആവശ്യപ്പെടുന്ന അനുമതി കത്തുകൾ നേരത്തെ ശരിയാക്കൂ.")],
 "ഒരു കോൺടാക്ട്.\nഒരു പ്ലാൻ", topics.CTA_TRIP, theme="new")
