# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd141', 'reunion', 'B', 'veranda', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര?\nഅറിയേണ്ടത് 3 കാര്യം', [('A', 'wide', 'ബാലാ, സുഹൃത്തുക്കളുമൊത്തുള്ള യാത്രകൾ രസകരമാണ്'), ('V', 'V', 'ശാന്തേ, റൂട്ടും സമയവും എങ്ങനെ നിശ്ചയിക്കും'), ('A', 'A', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങുക'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക')],
 'യാത്രകൾ എന്നും\nമനോഹരമാണ്', topics.CTAS['party'][0], theme='new',
 cap_ml='കൂട്ടുകാരുമൊത്തുള്ള ഒത്തുകൂടൽ യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? അറിയേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ.',
 cap_en='Planning a get-together trip with friends? Here is what you need to ask your operator before booking.',
 cap_mg='Koottukaarude ottukoodal yaathra? Ee 3 kaaryangal munpu thanne operator-odu choadichu manassilaakkuka.')

