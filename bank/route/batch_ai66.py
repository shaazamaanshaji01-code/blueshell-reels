# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd275', 'village_life', 'A', 'veranda', 'ഗ്രാമ ജീവിതം കാണാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ബാലാ, ഗ്രാമ ജീവിതം കാണാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ശാന്തേ, ചെറിയ തോടുകളിലൂടെയുള്ള യാത്രയാണ് പ്രധാനം.'), ('A', 'A', 'എല്ലാ ബോട്ടും അങ്ങോട്ട് പോകുമോ?'), ('V', 'wide', 'ഇല്ല, അത് ബോട്ടിന്റെ സൈസിനെയും റൂട്ടിനെയും ആശ്രയിച്ചിരിക്കും.'), ('V', 'V', 'റൂട്ട് വിവരങ്ങൾ എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('A', 'wide', 'ഞാൻ അത് വാട്സാപ്പിൽ ചോദിച്ചു നോക്കാം.')],
 'ഗ്രാമ കാഴ്ചകൾക്ക്\nറൂട്ട് നോക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറം കാണാൻ ആഗ്രഹമുണ്ടോ? റൂട്ട് എങ്ങനെയെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Want to explore village life? Always ask about the exact route in advance.',
 cap_mg='Nattinpuram kaanan agrahamundo? Route enganeyennu munkootty chodichu manasilakku.')
