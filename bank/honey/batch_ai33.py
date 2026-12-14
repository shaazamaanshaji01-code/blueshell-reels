# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd166', 'surprise_planner', 'A', 'jetty', 'ബോട്ടിൽ കേക്ക് സർപ്രൈസ് ഉണ്ടോ?', [('A', 'wide', 'അജ്മലേ, സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്തിട്ടുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ഇത് ബോട്ട് തരുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കണ്ട.')],
 'സർപ്രൈസ് സുരക്ഷിതമാക്കാൻ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിൽ കേക്ക് സർപ്രൈസ് കിട്ടുമോ എന്ന് എങ്ങനെ അറിയാം? ഓപ്പറേറ്ററോട് ചോദിച്ചു ഉറപ്പിക്കുക. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a cake surprise on the houseboat? Always check with the operator in advance. Send this to a friend.',
 cap_mg='Boat-il cake surprise undo? Operator-od chodichu confirm cheyyuka. Ithokke advance aayi chodikkanam.')

duo('hnd170', 'surprise_planner', 'B', 'hotellobby', 'ബോട്ടിലെ അലങ്കാരം എങ്ങനെ കിട്ടും?', [('A', 'wide', 'ജെയ്സൺ, ഹണിമൂൺ ഡെക്കറേഷൻ വേണം.'), ('V', 'V', 'നീതൂ, ഇത് എല്ലാവരും തരുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിക്കുക.'), ('V', 'wide', 'വ്യക്തത വരുത്തി ബുക്ക് ചെയ്യാം.')],
 'ആവശ്യങ്ങൾ വ്യക്തമായി\nചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ ലഭിക്കുമോ? ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do honeymoon boats come with special decorations? Always confirm with the operator. Send this to a friend.',
 cap_mg='Boat-il decoration kittumo? Operator-od munpoote chodhichu manasilaakkuka.')

