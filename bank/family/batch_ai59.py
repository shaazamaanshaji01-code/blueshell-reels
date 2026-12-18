# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd255', 'first_family_trip', 'B', 'sunset', 'ആദ്യ യാത്രയിൽ ഡേ ക്രൂയിസാണോ രാത്രി?', [('A', 'wide', 'ലിജോ, ആദ്യമായാണ് ഹൗസ്ബോട്ടിൽ പോകുന്നത്. ഡേ ക്രൂയിസാണോ രാത്രി താമസമാണോ?'), ('V', 'V', 'രശ്മീ, രണ്ട് ഓപ്ഷനുകളും ഉണ്ട്. കുടുംബത്തിന്റെ സമയം അനുസരിച്ച് തീരുമാനിക്കുക. ശ്രദ്ധിക്കുക, റൂട്ടും സമയവും ബോട്ടിനനുസരിച്ച് മാറാം.'), ('A', 'A', 'റൂട്ട് എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'wide', 'ബോട്ട് ഓപ്പറേറ്ററിൽ നിന്ന് റൂട്ട് ചോദിക്കുക. ഇത് ബോട്ടിനനുസരിച്ച് മാറാം. എഴുത്തിൽ ഉറപ്പു വരുത്തുക.'), ('A', 'A', 'ആദ്യ യാത്രയിൽ റൂട്ട് മാറാൻ സാധ്യതയുണ്ടെന്ന് അറിഞ്ഞിരിക്കുന്നു.'), ('V', 'V', 'അതെ. റൂട്ട് എഴുത്തിൽ ഉറപ്പു വരുത്തുക. ഇത് പിന്നീട് പരിപ്രയാസങ്ങൾ ഒഴിവാക്കും.'), ('A', 'wide', 'ഇത് എന്റെ സഹോദരത്തിന് അയച്ചു കൊടുക്കാം. അവൻ ആദ്യ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്.')],
 'റൂട്ട് മാറാം\nഎഴുത്തിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യ ഹൗസ്ബോട്ട് യാത്രയിൽ ഡേ ക്രൂയിസാണോ രാത്രി താമസമാണോ എന്ന് തീരുമാനിക്കാൻ കഴിയും. റൂട്ട് ബോട്ടിനനുസരിച്ച് മാറാം. ഇത് മുൻകൂട്ടി ചോദിക്കുക.\n\nനിങ്ങളുടെ ആദ്യ ഹൗസ്ബോട്ട് യാത്ര ഡേ ക്രൂയിസാണോ രാത്രി താമസമാണോ?',
 cap_en='For your first houseboat trip, you can choose between a day cruise or overnight stay. The route may vary by boat. Ask in advance.\n\nIs your first houseboat trip a day cruise or overnight stay?',
 cap_mg='Aadya houseboat trip-il day cruise ano raatri thamasmano aano aano theerumanikkanu. Route boat-inanusariche maaram. Ith munnkuttyi chodikkanu.\n\nNingalude aadya houseboat trip day cruise ano raatri thamanmano?')
