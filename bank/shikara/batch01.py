# BlueShell seed batch 01 (11 Dec 2026), topic shikara. Facts only from topics.FACTS_SHIKARA. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("sk001", "two_hours_only", "A", "railway", "രണ്ട് മണിക്കൂറേ ഉള്ളൂ.\nഎന്ത് ചെയ്യും?", [
 ("A","wide","ദിനേശേ, ട്രെയിന് മുമ്പ് രണ്ട് മണിക്കൂറേ ഉള്ളൂ. കായൽ കാണാൻ പറ്റുമോ?"),
 ("V","V","ഷീബേ, ഒരു ഷിക്കാര റൈഡ് നോക്കാം. എത്ര നേരത്തെ റൈഡ് ഉണ്ട് എന്ന് ചോദിക്കൂ."),
 ("A","A","ഏത് സമയമാ നല്ലത്?"),
 ("V","wide","രാവിലെയോ സൂര്യാസ്തമയമോ. ലൈഫ് ജാക്കറ്റ് ഇടാൻ മറക്കല്ലേ.")],
 "കുറച്ച് സമയം,\nനല്ല കാഴ്ച", topics.CTA_SHIKARA, theme="faq")
duo("sk002", "sunset_seeker", "B", "beach", "സൂര്യാസ്തമയം കായലിൽ\nകാണണം", [
 ("A","wide","നിഖിൽ, സൂര്യാസ്തമയം കായലിൽ നിന്ന് കാണണം. വലിയ ബോട്ട് വേണോ?"),
 ("V","V","ദിവ്യേ, ഒരു ചെറിയ ഷിക്കാര റൈഡ് മതി. ഏത് കനാലിലൂടെയാണ് എന്ന് ചോദിക്കാം."),
 ("A","A","എവിടെ നിന്ന് കയറും?"),
 ("V","wide","ബോർഡിംഗ് പോയിന്റ് നേരത്തെ ചോദിക്കൂ. സമയത്ത് എത്തിയാൽ കാഴ്ച പോകില്ല.")],
 "സമയത്ത് എത്തൂ.\nസൂര്യൻ കാത്തുനിൽക്കില്ല", topics.CTA_SHIKARA, theme="new")
