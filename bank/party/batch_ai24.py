# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd108', 'birthday', 'B', 'veranda', 'Birthday ആഘോഷം ബോട്ടിൽ ചെയ്യാമോ?', [('A', 'wide', 'ബാലാ, ജന്മദിന ആഘോഷങ്ങൾക്കായി ബോട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ'), ('V', 'V', 'ശാന്തേ, കേക്കും മറ്റ് കാര്യങ്ങളും എങ്ങനെ ക്രമീകരിക്കും?'), ('A', 'A', 'ആവശ്യമായ സഹായങ്ങൾ ചോദിച്ചറിയണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി സൂക്ഷിക്കുക.')],
 'ജന്മദിനം ആഘോഷമാക്കാൻ\nവിവരങ്ങൾ ചോദിച്ചുറപ്പിക്കുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ബോട്ടിലെ ജന്മദിന ആഘോഷങ്ങളെക്കുറിച്ച് അറിയേണ്ട കാര്യങ്ങൾ. കൃത്യമായി ചോദിക്കുക. ഈ വീഡിയോ പങ്കുവെക്കൂ.',
 cap_en='Things to know about birthday celebrations on a boat. Ask clearly. Share this video.',
 cap_mg='Botile janmadina aghoshangale kurichu ariyanulla karyangal. Krithyamayi chodhikkuka. Ee video pankuvekku.')
