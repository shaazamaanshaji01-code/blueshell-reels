# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd149', 'first_family_trip', 'A', 'sunset', 'Day cruise aano overnight aano?', [('A', 'wide', 'ലിജോ, ആദ്യ യാത്രാ ദീർഘത എത്രയാണെന്ന് ചോദിക്കൂ.'), ('V', 'V', 'രശ്മീ, ചെക്കിൻ സമയം മാറാറുണ്ട്.'), ('A', 'A', 'വാട്സാപ്പിൽ സമയം ക്ലിയർ ആക്കുക.'), ('V', 'wide', 'എല്ലാവർക്കും ഇഷ്ടപ്പെടുന്ന സമയം തിരഞ്ഞെടുക്കുക.')],
 'സമയം മുൻകൂട്ടി ചോദിക്കൂ.\nഏറ്റവും മികച്ച വിശ്രമം.', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യ കുടുംബ യാത്രയ്ക്ക് ഡേ ക്രൂസോ ഓവർനൈറ്റോ എന്നത് പ്രധാനമാണ്. യാത്രാ ദീർഘത എത്രയെന്ന് ചോദിക്കുക. ചെക്കിൻ സമയം ബോട്ട് അനുസരിച്ച് മാറാറുണ്ട്. വാട്സാപ്പിൽ സമയം ക്ലിയർ ആക്കിയാൽ യാത്ര സുഗമമാകും. നിങ്ങൾ ഡേ ക്രൂസാണോ ഓവർനൈറ്റാണോ വേണോ?',
 cap_en='Decide between day cruise or overnight for first family trip. Ask about trip duration. Check-in times vary by boat. Clarify timings on WhatsApp for a smooth trip. Do you want a day cruise or overnight stay?',
 cap_mg='Aadya kuthumba yaarathku day cruiseo overnighto ennatu pradhanaanu. Yaara theerthatha ethraenno chodikuk. Check-in samayam boat anusarichu maraarund. Whatsapp-il samayam clear aakkila yaara sugamaakum. Ningal day cruiseano overnightaano vena?')
