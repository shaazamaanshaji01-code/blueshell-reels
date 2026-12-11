# BlueShell seed batch 01 (11 Dec 2026), topic corp. Facts only from topics.FACTS_CORP. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("cp001", "hr_planner", "A", "office", "ടീം ഔട്ടിംഗ്.\nആദ്യം എന്ത്?", [
 ("A","wide","രാഹുൽ, മുപ്പത് പേരുടെ ടീം ഔട്ടിംഗ് ഹൗസ്ബോട്ടിൽ. എവിടെ തുടങ്ങും?"),
 ("V","V","നേഹേ, ആദ്യം ഡേ ഔട്ടിംഗ് ആണോ ഓവർനൈറ്റ് ആണോ എന്ന് തീരുമാനിക്കൂ. പിന്നെ കൃത്യമായ ആളെണ്ണം."),
 ("A","A","ഫുഡും ബില്ലും?"),
 ("V","wide","വെജ്, നോൺ വെജ് എണ്ണം. കമ്പനിക്ക് വേണ്ട ബില്ല് വിവരം. എല്ലാവർക്കും ഒരേ റിപ്പോർട്ടിംഗ് സമയം.")],
 "ഒരു കോൺടാക്ട്.\nഒരു സമയം", topics.CTA_CORPORATE, theme="faq")
duo("cp002", "client_hosting", "B", "hotellobby", "ക്ലയന്റ് വരുന്നു.\nബോട്ട് ആകാമോ?", [
 ("A","wide","ജെയ്സൺ, വിദേശത്ത് നിന്ന് ക്ലയന്റ് വരുന്നു. ഒരു ബോട്ട് യാത്ര കൊടുത്താലോ?"),
 ("V","V","നീതൂ, നല്ല ഐഡിയ. കുറച്ച് മണിക്കൂറിന്റെ ഡേ ക്രൂയിസ് മതി. ഫുഡിൽ അവരുടെ ഇഷ്ടം ചോദിക്കൂ."),
 ("A","A","ബോർഡിംഗ് എവിടെ?"),
 ("V","wide","കൃത്യമായ ബോർഡിംഗ് പോയിന്റും ആ ദിവസത്തെ കോൺടാക്ടും ആദ്യമേ വാങ്ങണം.")],
 "നല്ല യാത്ര,\nനല്ല ബന്ധം", topics.CTA_CORPORATE, theme="new")
