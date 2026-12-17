# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnt274', 'budget_couple', 'B', 'jetty', 'കുമരകം വേണോ ആലപ്പുഴ വേണോ?', [('A', 'wide', 'അജ്മലേ, ഹണിമൂൺ യാത്രയ്ക്ക് കുമരകം ആണോ ആലപ്പുഴ ആണോ നല്ലത്?'), ('V', 'V', 'ഫാത്തിമാ, രണ്ടും നല്ലതാണ്, കാഴ്ചകൾ വ്യത്യസ്തമാണെന്ന് മാത്രം.'), ('A', 'A', 'എവിടെയാണ് കൂടുതൽ കനാലുകൾ ഉള്ളത്?'), ('V', 'wide', 'ആലപ്പുഴയിൽ ചെറിയ കനാലുകളിലൂടെയുള്ള യാത്രയാണ് കൂടുതൽ.'), ('V', 'V', 'കുമരകത്ത് തുറന്ന കായൽ കാഴ്ചകളാണ് പ്രധാനമായും ഉള്ളത്.'), ('A', 'wide', 'ഞങ്ങളുടെ താൽപ്പര്യത്തിന് ഏതാണ് അനുയോജ്യം എന്ന് നോക്കാം.')],
 'യാത്രയ്ക്ക് മുൻപ്\nപ്ലാൻ ചെയ്തു തുടങ്ങൂ', topics.CTAS['honey'][0], theme='tip',
 cap_ml='കുമരകം വേണോ ആലപ്പുഴ വേണോ? ഹണിമൂൺ യാത്രയ്ക്ക് ഏതാണ് കൂടുതൽ അനുയോജ്യം? ഈ ചെറിയ ടിപ്പ് കണ്ടു നോക്കൂ.',
 cap_en='Kumarakom or Alleppey? Which one is better for a honeymoon trip? Watch this short tip.',
 cap_mg='Kumarakom veno Alleppey veno? Honeymoon yaathrakku ethu nallathu? Ithu kaanu.')
