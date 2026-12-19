# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd286', 'short_time', 'A', 'ferry', 'റൂട്ട് ഫിക്സ്ഡ് ആണോ? സത്യം അറിയാം', [('A', 'wide', 'ടോണീ, ഹൗസ്ബോട്ട് റൂട്ട് എല്ലാ ദിവസവും ഒരേ പോലെയാണോ?'), ('V', 'V', 'മീരേ, അല്ല, റൂട്ട് ഒരിക്കലും ഫിക്സ്ഡ് അല്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് റൂട്ട് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'സീസണും ജലനിരപ്പും സർക്കാരിന്റെ നിയമങ്ങളും അനുസരിച്ച് മാറും.'), ('V', 'V', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാട്സാപ്പിൽ വാങ്ങുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ ഇത് ചോദിച്ചേ ബുക്ക് ചെയ്യൂ.')],
 'റൂട്ട് ഒരിക്കലും ഫിക്സ്ഡ് അല്ല\nഎന്നും മുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് ഫിക്സ്ഡ് ആണെന്ന് കരുതുന്നവരാണോ നിങ്ങൾ? സത്യം അതല്ല, ഓരോ ദിവസവും മാറാം. ആലപ്പുഴ യാത്ര ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you think houseboat routes are fixed? The truth is they change. Send this to friends traveling to Alleppey.',
 cap_mg='Houseboat route fixed aanu ennu karuthunna varano ningal? Sathyam athalla, oru divasavum maarum. Alleppey travel cheyyunna friends-nu ithu ayachu kodukku.')
