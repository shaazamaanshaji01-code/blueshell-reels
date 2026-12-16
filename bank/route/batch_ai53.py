# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd217', 'first_timer_route', 'B', 'houseboat', 'രാത്രി ബോട്ട് എവിടെ നിർത്തും? ചോദിക്കൂ', [('A', 'wide', 'ബൈജൂ, രാത്രി ബോട്ട് എവിടെയാണ് നിർത്തുക എന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'ലക്ഷ്മീ, റൂട്ട് ഒരു ബോട്ടിൽ നിന്നും മറ്റൊന്നിലേക്ക് മാറും.'), ('A', 'A', 'അത് മുൻകൂട്ടി അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'കപ്പൽ ഓടിക്കുന്ന സമയം സർക്കാരിന്റെ നിയമങ്ങൾ അനുസരിച്ചാണ്.'), ('V', 'V', 'ചെറിയ തോടുകളാണോ വലിയ കായലാണോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ.'), ('A', 'wide', 'ഞാൻ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിച്ച് എഴുതി വാങ്ങിയിരിക്കാം.')],
 'രാത്രി നിർത്തുന്ന സ്ഥലം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ രാത്രി ബോട്ട് എവിടെ നിർത്തും എന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. റൂട്ടുകൾ ഓരോ ബോട്ട് അനുസരിച്ച് മാറാറുണ്ട്.',
 cap_en='Always ask where the houseboat stops for the night before booking your Alleppey trip. Routes vary by boat and day.',
 cap_mg='Alappuzha houseboat yathrayil raathri boat evide nirthum ennu munkooti chodichu manassilakkanam.')
