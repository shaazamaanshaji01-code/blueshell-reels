# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skt093', 'sunset_seeker', 'A', 'sunset', '3 കാര്യം:\nസൂര്യസ്തമയം കാണുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ലിജോ, മികച്ച സമയം തിരഞ്ഞെടുക്കണം.'), ('V', 'V', 'രശ്മീ, ഏത് സമയമാണ് നല്ലത്?'), ('A', 'A', 'സമയം ഓരോ ദിവസവും മാറും.'), ('V', 'wide', 'നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'മികച്ച സമയം\nആദ്യം ചോദിക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='സൂര്യസ്തമയം കാണുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. മികച്ച സമയം ഏതെന്നും ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='3 things to note when watching the sunset. Ask and know the best time.',
 cap_mg='Sooryasthamayam kaanumbol 3 karyam shraddhikkuka. Michatha samayam ethennum chodichu manassilakkuka.')

duo('skd095', 'sunset_seeker', 'A', 'railway', 'കായൽ യാത്ര ചെയ്യാൻ\nകൂട്ടുകാരോട്\nഇത് പറയൂ.', [('A', 'wide', 'ദിനേശേ, യാത്ര പോകാൻ ആഗ്രഹിക്കുന്നവർ.'), ('V', 'V', 'ഷീബേ, എല്ലാ കാര്യങ്ങളും അറിഞ്ഞിരിക്കണം.'), ('A', 'A', 'ചെറിയ ബോട്ടുകൾ നോക്കുന്നവർ.'), ('V', 'wide', 'ഈ വിവരം പങ്കുവെക്കൂ.')],
 'യാത്ര ചെയ്യുമ്പോൾ\nഇത് അയച്ചു കൊടുക്കൂ സുഹൃത്തിന്', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='കായൽ യാത്ര ചെയ്യാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരോട് ഇത് പറയൂ. ഈ വിവരം സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tell this to friends who want a backwater trip. Send this information to your friend.',
 cap_mg='Kayal yathra cheyyan agrahikkunna kootukarodu ithu parayoo. Ee vivaram suhruthinu ayachu kodukku.')

