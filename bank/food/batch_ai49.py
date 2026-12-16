# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd233', 'first_kerala_meal', 'B', 'homestay', 'ആദ്യമായി ബോട്ടിൽ കേരള ഊണ് കഴിക്കുമ്പോൾ', [('A', 'wide', 'ജോമോനേ, ഹൗസ്ബോട്ടിൽ നൽകുന്ന കേരള ഊണ് എങ്ങനെയൊക്കെയാണ്?'), ('V', 'V', 'ടീനേ, ചോറും കറികളും മീൻ കറിയും അടങ്ങിയതാണ്.'), ('A', 'A', 'എല്ലാ മീൽസും പാക്കേജിൽ ഉൾപ്പെടുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ട് അനുസരിച്ച് മെനു മാറും.'), ('V', 'V', 'ഏതൊക്കെ മീൽസ് ഉണ്ടെന്ന് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഞാൻ ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് മെനു ചോദിച്ചു നോക്കാം.')],
 'കേരള ഊണ്\nമെനു ചോദിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='കേരള ഊണ് കഴിക്കാൻ ആഗ്രഹിക്കുന്നവർ ഹൗസ്ബോട്ടിൽ ഏതെല്ലാം മീൽസ് ഉണ്ടെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.\n\nകേരള യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Check which meals are included in the houseboat menu before your trip.\n\nSend this to a friend planning a Kerala trip.',
 cap_mg='Kerala oon kazhikkan agrahikkunnavar houseboat-il ethellam meals undennu munkootti chodichu manassilakkanam.\n\nKerala yatra plan cheyyunna kootukarannu ayakku.')
