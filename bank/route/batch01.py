# BlueShell seed batch 01 (11 Dec 2026), topic route. Facts only from topics.FACTS_ROUTE. No prices, offers, licences or staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo("rt001", "first_timer_route", "A", "ferry", "ബോട്ട് എങ്ങോട്ടാ\nപോകുന്നത്?", [
 ("A","wide","ടോണീ, നമ്മുടെ ബോട്ട് ഏത് വഴിയാ പോകുന്നത്? എല്ലാ ബോട്ടും ഒരേ വഴിയല്ലേ?"),
 ("V","V","മീരേ, അല്ല. റൂട്ട് ബോട്ടും സമയവും സീസണും അനുസരിച്ച് മാറും."),
 ("A","A","അപ്പോ എന്ത് ചോദിക്കണം?"),
 ("V","wide","ഏതൊക്കെ ഭാഗം കാണും, വലിയ കായലാണോ ചെറിയ കനാലാണോ, രാത്രി എവിടെ നിർത്തും.")],
 "റൂട്ട് ഫിക്സഡ് അല്ല.\nചോദിച്ച് അറിയൂ", topics.CTA_ROUTE, theme="faq")
duo("rt002", "village_life", "B", "veranda", "ഗ്രാമ ജീവിതം\nകാണണമെങ്കിൽ?", [
 ("A","wide","ബാലാ, എനിക്ക് വലിയ കായൽ മാത്രം പോരാ. ഗ്രാമങ്ങളും കാണണം."),
 ("V","V","ശാന്തേ, എങ്കിൽ ചെറിയ കനാലുകളിലൂടെ പോകുമോ എന്ന് ചോദിക്കണം."),
 ("A","A","മഴക്കാലത്ത് മാറുമോ?"),
 ("V","wide","മാറാം. ആ ദിവസം റൂട്ട് മാറുമോ എന്നും നേരത്തെ ചോദിക്കൂ.")],
 "എന്ത് കാണണം എന്ന്\nആദ്യം പറയൂ", topics.CTA_ROUTE, theme="new")
