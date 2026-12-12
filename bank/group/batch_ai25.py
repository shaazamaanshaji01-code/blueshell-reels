# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd124', 'bachelor_trip', 'B', 'jetty', 'ആളെണ്ണം മാറുമ്പോൾ എന്ത് ചെയ്യണം?', [('A', 'wide', 'അജ്മലേ, യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് ആളുകൾ കൂടിയാലോ?'), ('V', 'V', 'ഫാത്തിമാ, ബോട്ട് മാറേണ്ടി വരുമോ എന്ന് ആശങ്കയുണ്ടോ?'), ('A', 'A', 'ആളെണ്ണം കൂടിയാൽ ഉടൻ ഓപ്പറേറ്ററെ വിളിക്കുക.'), ('V', 'wide', 'മാറ്റങ്ങൾ മുൻകൂട്ടി പറഞ്ഞുറപ്പിക്കുന്നത് നല്ലതാണ്.')],
 'മാറ്റങ്ങൾ ഉടൻ\nഅറിയിക്കുക', topics.CTAS['group'][0], theme='new',
 cap_ml='യാത്രയ്ക്ക് തൊട്ടുമുമ്പ് സംഘത്തിലെ ആളെണ്ണം മാറിയാൽ എന്ത് ചെയ്യും? ഈ അവസ്ഥയിൽ ഉടൻ തന്നെ ഓപ്പറേറ്ററുമായി ബന്ധപ്പെടുക. വിവരങ്ങൾ വാട്സാപ്പിൽ സംസാരിച്ച് ഉറപ്പിക്കുക.',
 cap_en='What if the group size changes just before the trip? Contact the operator immediately. Discuss and confirm any changes in writing.',
 cap_mg='Yathraykku thottumumbu sangathile alennam mariyal enth cheyyum? Ee avasthayil udan thanne operatorumayi bandhappeduka.')
