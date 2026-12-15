# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd197', 'surprise_planner', 'A', 'jetty', 'യാത്രയ്ക്ക് മുൻപ് ഈ 3 കാര്യം ചോദിക്കണം', [('A', 'wide', 'അജ്മലേ, ബോട്ട് യാത്രയ്ക്ക് പോകും മുൻപ് എന്താണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, എസി പ്രവർത്തിക്കുന്ന സമയം, റൂട്ട്, ഭക്ഷണക്രമം എന്നിവ.'), ('A', 'A', 'ഇവയെല്ലാം ഓരോ ബോട്ട് അനുസരിച്ച് മാറുമോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓരോ ബോട്ടിനും നിബന്ധനകൾ വ്യത്യാസമാണ്.'), ('V', 'V', 'അതുകൊണ്ട് ബുക്കിംഗിന് മുൻപ് തന്നെ ചോദിച്ചറിയണം.'), ('A', 'wide', 'നിങ്ങൾ ഇത് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')],
 'യാത്ര പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ട് യാത്രയ്ക്ക് മുൻപ് എസിയുടെ സമയവും റൂട്ടും ഭക്ഷണവും ചോദിക്കണം. ഇത് യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask about AC timing, route, and food before the boat trip. Send this to your friend who is planning a trip.',
 cap_mg='Boat yaathraykku munp AC-yude samayavum rootum bhojanamum chodikkanam. Ithu yaathra plan cheyyunna ningalude koottukaran anachukodukku.')

