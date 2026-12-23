# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd425', 'joint_family', 'A', 'home', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nഏത് ദിവസമാണ് യാത്രക്ക് നല്ലത്?', [('A', 'wide', 'അരുണേ, ഫാമിലിയുമായി ആലപ്പുഴയിൽ പോകാൻ ഗൾഫിലെ അവധി നോക്കി വരികയാണ്.'), ('V', 'V', 'സ്നേഹേ, തിരക്ക് കുറഞ്ഞ ദിവസങ്ങൾ നോക്കി പ്ലാൻ ചെയ്താൽ സമാധാനമായി കാണാം.'), ('A', 'A', 'ചെക്ക് ഇൻ സമയമൊക്കെ എല്ലാ ബോട്ടിലും ഒരുപോലെയാണോ?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിനും സമയം മാറും, അത് വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'അവധിക്ക് വരുന്നവർക്ക് സമയം ലാഭിക്കാൻ ഇത് നേരത്തെ അറിയുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'എന്നാൽ ഏത് ദിവസം വരണമെന്ന് പ്ലാൻ ചെയ്യാം.')],
 'യാത്രാ സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്നും അവധിക്ക് വരുന്നവർക്ക് ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ ചില കാര്യങ്ങൾ. സമയവും മറ്റ് വിവരങ്ങളും ഓരോ ബോട്ടിനും വ്യത്യസ്തമായിരിക്കും. ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ മറക്കല്ലേ.',
 cap_en='Planning a family trip from the Gulf? Remember that check-in times and schedules vary by boat. Plan ahead for a smooth experience.',
 cap_mg='Gulf-il ninnu avadhikku varunnavarude family trip planning. Samayavum mattu kaaryangalum oro boat-num vyathyasthamayirikkum. Trip plan cheyyan follow cheyyu.')

