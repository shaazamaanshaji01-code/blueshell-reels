# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpt133', 'startup_team', 'B', 'office', '3 കാര്യം: ഓഫീസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ', [('A', 'wide', 'രാഹുലേ, ആളുകളുടെ എണ്ണം ആദ്യം തന്നെ പറയണം.'), ('V', 'V', 'നേഹേ, ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കൂ.'), ('A', 'A', 'സിംഗിൾ കോൺടാക്റ്റ് മാത്രം വെക്കുക.'), ('V', 'wide', 'ഇൻവോイス വേണമെങ്കിൽ മുൻപേ പറയുക.')],
 'കൃത്യമായ വിവരം\nനല്ല യാത്ര', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ഓഫീസ് ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ അറിയാമോ. ആഹാര ആവശ്യങ്ങളും എണ്ണവും കൃത്യമായി പറയുക. ഈ വിവരം ടീമിലെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the three important things to note while planning an office trip? State headcount and food needs clearly. Send this info to a team friend.',
 cap_mg='Office trip plan cheyumbol shraddhikkanamya pradhana moonu karyangal അറിയാമോ. Ahara avashyangalrum ennavum kshruthamayi parayuka. Ee vivaram teamile suhruthinu ayachu kodukku.')
