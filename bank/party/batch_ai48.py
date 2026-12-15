# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd213', 'reunion', 'B', 'jetty', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ ബോട്ടിൽ ആകാമോ?', [('A', 'wide', 'അജ്മലേ, കൂട്ടുകാരുമൊത്തുള്ള റീയൂണിയൻ ഒരു ഹൗസ്ബോട്ടിൽ പ്ലാൻ ചെയ്യാമോ?'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും ചെയ്യാം, എന്നാൽ ആളുകളുടെ എണ്ണം പ്രധാനമാണ്.'), ('A', 'A', 'റൂട്ടും സമയവും എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'അത് ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ അനുസരിച്ച് മാറും.'), ('V', 'V', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തണം.'), ('A', 'wide', 'ഞാൻ സുഹൃത്തുക്കളോട് സംസാരിച്ച് പ്ലാൻ ചെയ്യാം.')],
 'റീയൂണിയൻ പ്ലാൻ\nവിവരങ്ങൾ ചോദിച്ചറിയൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='കൂട്ടുകാരുമൊത്ത് ഒരു ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ? അറിഞ്ഞിരിക്കേണ്ട പ്രധാന വിവരങ്ങൾ. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a boat trip with friends? Important info to know. Send this video to your friends.',
 cap_mg='Koottukaarumotha oru boat yathra plan cheyyunundo? Arinjirikkേണ്ട pradhana vivarangal. Ningalude koottukaarkku ee video ayachu kodukkuu.')
