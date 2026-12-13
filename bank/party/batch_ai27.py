# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd119', 'anniversary', 'B', 'houseboat', 'ആനിവേഴ്സറി ആഘോഷം ബോട്ട്-ഇൽ ചെയ്യാമോ?', [('A', 'wide', 'ബൈജൂ, ആനിവേഴ്സറി ആഘോഷങ്ങൾക്കായി പലരും ബോട്ട് എടുക്കാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഡെക്കറേഷനും കേക്കും എവിടെ വെക്കും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിച്ചു കൃത്യമായി മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ആഘോഷങ്ങൾ കുറ്റമറ്റതാക്കാൻ\nമുൻകൂട്ടി സംസാരിക്കുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി ആഘോഷങ്ങൾ ബോട്ട്-ഇൽ നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്. വാട്സാപ്പിൽ ചോദിച്ചുറപ്പാക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to note when celebrating an anniversary on a boat. Confirm on WhatsApp. Send this video to your friends.',
 cap_mg='Anniversary aaghoshangal boat-il nadathumbol shraddhikkendathu. WhatsApp-il chodichurappakkuka. Ee video ningalude koottukarkku ayachu kodukku.')
