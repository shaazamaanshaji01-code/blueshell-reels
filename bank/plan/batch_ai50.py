# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('plt250', 'multi_day_kerala', 'B', 'homestay', '3 കാര്യം: ഒരു ദിവസം മാത്രം ഉണ്ടെങ്കിൽ', [('A', 'wide', 'ജോമോനേ, ഒരു ദിവസം മാത്രം ഒഴിവുണ്ടെങ്കിൽ ആലപ്പുഴ ട്രിപ്പ് എങ്ങനെ പ്ലാൻ ചെയ്യും?'), ('V', 'V', 'ടീനേ, ആദ്യം തന്നെ ബോട്ട് യാത്രയുടെ സമയം ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ടാമതായി എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ലഗ്ഗേജുകൾ സൂക്ഷിക്കുന്ന സ്ഥലവും ബോട്ട് ബോർഡിങ് പോയിന്റും നോക്കണം.'), ('V', 'V', 'മൂന്നാമതായി ചെക്ക് ഇൻ സമയം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഇനി ശ്രദ്ധിക്കാം.')],
 'ഒരു ദിവസത്തെ യാത്രയ്ക്ക്\nകൃത്യമായ പ്ലാൻ അത്യാവശ്യമാണ്', topics.CTAS['plan'][0], theme='tip',
 cap_ml='ഒരു ദിവസത്തെ ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. സുഹൃത്തുക്കൾക്കായി ഷെയർ ചെയ്യൂ.',
 cap_en='3 important things to plan if you have only one day for your Alleppey trip.',
 cap_mg='Oru divasam maathram undenkil Alleppey plan cheyyenda 3 karyangal. ithu share cheyyu.')
