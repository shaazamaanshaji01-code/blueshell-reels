# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd060', 'lake_vs_canal', 'B', 'canal', 'വലിയ കായലും തോടുകളും ഒരുപോലെ കാണാമോ?', [('A', 'wide', 'സുനിലേ, എല്ലാ ബോട്ടും ഒരേ വഴിയിലൂടെ ആകണമെന്നില്ല.'), ('V', 'V', 'പ്രിയേ, ഇത് വാട്ടർ ലെവലിനെയും സർക്കാറിന്റെ നിയമങ്ങളെയും ആശ്രയിക്കും.'), ('A', 'A', 'പ്രധാന കായലും ചെറിയ തോടുകളും ഉൾപ്പെടുത്താമോ എന്ന് ചോദിക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ ഉറപ്പുവരുത്തുക.')],
 'റൂട്ട് മാറി വരാം\nചോദിച്ചറിയാൻ മറക്കരുത്', topics.CTAS['route'][0], theme='faq',
 cap_ml='വലിയ കായലും തോടുകളും കാണുന്നത് ബോട്ടും സീസണും അനുസരിച്ച് മാറും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Lake and canal coverage varies by boat and season. Share this with someone who needs to know.',
 cap_mg='കായലും തോടും മാറാം. Send this to someone planning a backwater trip.')

duo('rtd061', 'short_time', 'A', 'jetty', 'സമയം കുറവാണെങ്കിൽ റൂട്ട് എങ്ങനെയാണ്?', [('A', 'wide', 'അജ്മലേ, കുറഞ്ഞ സമയത്തെ യാത്രയ്ക്ക് റൂട്ടുകൾ വ്യത്യസ്തമാണ്.'), ('V', 'V', 'ഫാത്തിമാ, അത് ബോട്ടിന്റെ സമയത്തെയും നിയമങ്ങളെയും ആശ്രയിക്കും.'), ('A', 'A', 'പ്രധാന സ്ഥലങ്ങൾ മാത്രം ഉൾപ്പെടുത്താൻ പറയുക.'), ('V', 'wide', 'കാഴ്ചകൾ വാട്സാപ്പിൽ കൺഫേം ചെയ്യുക.')],
 'സമയം കുറവാണെങ്കിൽ\nമുൻപ് ചോദിക്കുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='കുറഞ്ഞ സമയത്തെ യാത്രയിൽ റൂട്ട് വളരെ പ്രധാനമാണ്. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Short trips need careful route planning. Send this to someone short on time.',
 cap_mg='സമയം കുറവാണെങ്കിൽ ചോദിക്കുക. Send this to your busy friend.')
