# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd268', 'first_family_trip', 'A', 'veranda', 'ഫാമിലിക്ക് ഡേ ക്രൂയിസാണോ\nതാമസമുള്ള യാത്രയാണോ നല്ലത്?', [('A', 'wide', 'ബാലാ, കുടുംബവുമായി ആദ്യമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ഏതാണ് നല്ലത്?'), ('V', 'V', 'ശാന്തേ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് ഇത് രണ്ടും നല്ലതാണ്.'), ('A', 'A', 'തീരുമാനിക്കാൻ ഒരു എളുപ്പവഴിയുണ്ടോ?'), ('V', 'wide', 'കുട്ടികൾക്കും മുതിർന്നവർക്കും രാത്രി ബോട്ടിൽ നിൽക്കാൻ സൗകര്യമാണോ എന്ന് നോക്കി തീരുമാനിക്കാം.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും റൂട്ടും ഓരോ ബോട്ടിലും മാറും, അത് കൃത്യമായി ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാവരോടും ചോദിച്ചിട്ട് പ്ലാൻ ചെയ്യാം.')],
 'സൗകര്യം നോക്കി മാത്രം\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഡേ ക്രൂയിസ് വേണോ അതോ രാത്രി താമസം വേണോ എന്ന് ആശയക്കുഴപ്പമുണ്ടോ? കുടുംബാംഗങ്ങളുടെ താല്പര്യം അറിഞ്ഞു വേണം ഇത് തീരുമാനിക്കാൻ. ഏതാണ് നിങ്ങളുടെ ഫാമിലിക്ക് കൂടുതൽ ഇഷ്ടം?',
 cap_en="Confused between a day cruise and an overnight stay on an Alleppey houseboat? Consider your family's comfort and check-in times before deciding. Which one does your family prefer for a trip?",
 cap_mg='Alleppey houseboat yathrayil day cruise veno atho rathri thamasam veno ennu aashayakkuzhappamundo? Family-ude thalparyam arinju venam ithu theerumanikkaan. Ethanu ningalkku ishtam?')
