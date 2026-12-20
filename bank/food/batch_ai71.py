# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt339', 'first_kerala_meal', 'A', 'homestay', '3 കാര്യം: കേരള ഊണ് കഴിക്കാൻ', [('A', 'wide', 'ജോമോനേ, ആദ്യമായി ഹൗസ്ബോട്ടിൽ കേരള ഊണ് കഴിക്കാൻ പോവുകയാണ്, എന്തൊക്കെ അറിയണം?'), ('V', 'V', 'ടീനേ, കേരള ഊണ് സാധാരണയായി ബോട്ടുകളിൽ നൽകാറുണ്ട്.'), ('A', 'A', 'എല്ലാ ദിവസവും ഒരേ വിഭവങ്ങൾ തന്നെയാണോ?'), ('V', 'wide', 'അല്ല, മെനു ദിവസവും ബോട്ടിന്റെ രീതിക്കും സീസണിനും അനുസരിച്ച് മാറും.'), ('V', 'V', 'ഏതൊക്കെ മീൽസ് ഉൾപ്പെടുത്തിയിട്ടുണ്ടെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'വളരെ നന്ദി, ഇത് വലിയൊരു സഹായമായി.')],
 'കേരള ഊണ്,\nമെനു ചോദിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുന്നവർ കേരള ഊണിനെക്കുറിച്ചും മെനുവിനെക്കുറിച്ചും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. ഈ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='First-timers should always check the Kerala meals menu in advance. Send this to a friend planning an Alleppey trip.',
 cap_mg='Aadhyamaayi houseboat yatra cheyyunnavar Kerala ooninekkurichum menu-vinekkurichum munkootti chodhichu manassilaakkanam.')
