# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld285', 'multi_day_kerala', 'A', 'jetty', 'ബോട്ട് യാത്രയിൽ റൂട്ട്\nനേരത്തെ ചോദിക്കണോ?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ട് യാത്രയിൽ എല്ലാ ബോട്ടും ഒരേ റൂട്ടിലാണോ പോകുന്നത്?'), ('V', 'V', 'ഫാത്തിമാ, അല്ല, റൂട്ടും കാണുന്ന സ്ഥലങ്ങളും ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'അപ്പോൾ നമുക്ക് ഇഷ്ടമുള്ള റൂട്ട് തിരഞ്ഞെടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പലപ്പോഴും റൂട്ട് നിശ്ചയിച്ചിട്ടുണ്ടാവും, അത് നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ റൂട്ട് മാപ്പ് ചോദിക്കുന്നത് എപ്പോഴും നല്ലതാണ്.'), ('A', 'wide', 'ശരിയാണ്, എവിടെയൊക്കെ പോകുമെന്ന് എഴുതി വാങ്ങാം.')],
 'റൂട്ട് വിവരങ്ങൾ\nഎഴുതി വാങ്ങുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ റൂട്ട് വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കുന്നത് അബദ്ധങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്കായി പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Asking about the houseboat route in advance helps avoid confusion later. Comment PLAN for more details.',
 cap_mg='Alleppey houseboat yathrayil route vivarangal munkootti chodikkuka. Comment PLAN for more details.')

