# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd058', 'surprise_planner', 'B', 'jetty', 'ബോട്ടിൽ കേക്ക് മുറിക്കാൻ പ്ലാൻ ചെയ്തോ?', [('A', 'wide', 'അജ്മലേ, സർപ്രൈസ് കേക്ക് വേണമെന്ന് ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ഇത് എല്ലാ ബോട്ടിലും കിട്ടുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'ലഭ്യതയെക്കുറിച്ച് എഴുതി വാങ്ങി വയ്ക്കുക.')],
 'മുൻകൂട്ടി ചോദിക്കുക\nസർപ്രൈസ് പൊളിയട്ടെ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ബോട്ടിൽ കേക്ക് മുറിക്കാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? എല്ലാ ബോട്ടിലും ഇത് കിട്ടണമെന്നില്ല. ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Planning to cut a cake on the boat? Check availability with the operator in advance.',
 cap_mg='ബോട്ടിൽ കേക്ക് മുറിക്കാൻ പ്ലാൻ ചെയ്യുന്നുണ്ടോ? എല്ലാ ബോട്ടിലും ഇത് കിട്ടണമെന്നില്ല. ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കുക.')

duo('hnt062', 'surprise_planner', 'B', 'hotellobby', '3 കാര്യം യാത്രയ്ക്ക് മുൻപ് ചോദിക്കൂ:', [('A', 'wide', 'ജെയ്സൺ, റൂമും സ്വകാര്യതയും പ്രധാനമാണ്.'), ('V', 'V', 'നീതൂ, എസി സമയവും ഭക്ഷണവും നോക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും രീതികൾ മാറും.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'ചോദ്യങ്ങൾ ചോദിക്കുക\nസുഖമായി യാത്ര ചെയ്യാം', topics.CTAS['honey'][0], theme='tip',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. സ്വകാര്യതയും സൗകര്യങ്ങളും കൃത്യമായി മനസ്സിലാക്കുക.',
 cap_en="Don't forget to ask these three things before your trip. Know your facilities well.",
 cap_mg='യാത്രയ്ക്ക് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. സ്വകാര്യതയും സൗകര്യങ്ങളും മനസ്സിലാക്കുക.')

