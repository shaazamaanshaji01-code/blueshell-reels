# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd111', 'hr_planner', 'B', 'office', 'Team outing-nu day cruise aano better?', [('A', 'wide', 'രാഹുലേ, ഡേ ക്രൂസ് ആണോ ഓവർനൈറ്റ് ആണോ വേണ്ടത്?'), ('V', 'V', 'നേഹേ, ടീം ഔട്ടിംഗിന് ഏതാണ് നല്ലത്?'), ('A', 'A', 'സമയം, ആഹാരം എന്നിവ മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ ഉണ്ടായാൽ യാത്ര സുഖകരമാകും.')],
 'ഡേയോ ഓവർനൈറ്റോ?\nകൃത്യമായി ചോദിക്കുക.', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗിന് ഡേ ക്രൂസ് ആണോ അതോ ഓവർനൈറ്റ് ആണോ മികച്ചത് എന്ന് ചോദിക്കാറുണ്ട്. ആളുകളുടെ എണ്ണവും സമയവും അനുസരിച്ച് ഇത് തീരുമാനിക്കാം. നിങ്ങളുടെ ടീമിന് ഏതാണ് അനുയോജ്യം എന്ന് തോന്നുന്നത്?',
 cap_en='People often wonder whether a day cruise or overnight stay is better for team outings. This can be decided based on headcount and time available. Which one suits your team best?',
 cap_mg='Team outing-nu day cruise aano overnight aano better ennu chodikkarundu. Aalukalude ennavum samayavum anuserichu ithu തീരുമാനിക്കാം. Ningalude teaminu eതാNanu anuyojyam?')
