# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptt111', 'anniversary', 'A', 'sunset', '3 കാര്യം: ആനിവേഴ്സറി ആഘോഷം ബോട്ട്-ഇൽ', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറി യാത്രയിൽ സർപ്രൈസ് പ്ലാൻ ചെയ്യാം.'), ('V', 'V', 'രശ്മീ, എന്നാൽ സമയം തെറ്റിയാൽ പ്രശ്നമാകാം.'), ('A', 'A', 'സൺസെറ്റ് സമയവും ക്രീകരണങ്ങളും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിച്ചുറപ്പിക്കുക.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nശ്രദ്ധയോടെ ചോദിക്കൂ', topics.CTAS['party'][0], theme='tip',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം. സമയം വളരെ പ്രധാനമാണ്. ഡെക്കറേഷനും കേക്കിന്റെ കാര്യവും മുൻകൂട്ടി ചോദിക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കാമോ?',
 cap_en='Keep 3 things in mind when planning an anniversary surprise on a boat. Timing is very important. Ask about decorations and cake in advance. Would you share this with friends?',
 cap_mg='Anniversary yathrayil surprise plan cheyyumbol 3 karyam shradhikkanam. Samayam valia pradhanamanu. Decorationum cake-inte karyavum munkootti chodikkuka. Ee vivaram ningalude koottukarkku ayachu kodukkamo?')

duo('ptd113', 'baby_shower', 'B', 'homestay', 'വളകാപ്പ് ആഘോഷങ്ങൾ ബോട്ട്-ഇൽ നടത്താമോ?', [('A', 'wide', 'ജോമോനേ, വളകാപ്പ് ആഘോഷങ്ങൾ ബോട്ട്-ഇൽ നടത്താമോ?'), ('V', 'V', 'ടീനേ, തീർച്ചയായും നടത്താം, പക്ഷേ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ആളുകളുടെ എണ്ണവും സൗകര്യങ്ങളും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.')],
 'സുരക്ഷിതമായി ആഘോഷിക്കാൻ\nവിവരങ്ങൾ ചോദിച്ചറിയൂ', topics.CTAS['party'][0], theme='faq',
 cap_ml='വളകാപ്പ് ആഘോഷങ്ങൾ ബോട്ട്-ഇൽ നടത്താമോ എന്ന് പലരും ചോദിക്കാറുണ്ട്. ആളുകളുടെ എണ്ണവും മറ്റ് സൗകര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഈ വീഡിയോ മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Many ask if baby shower celebrations can be held on a boat. Understand the guest limits and facilities. Get it in writing on WhatsApp. Share this video with others.',
 cap_mg='Valakapp aaghoshangal boat-il nadathamo ennu palarum chodikkaarundu. Alukalude ennavum matru soukaryangalum chodichu manassilakkanam. WhatsApp-il ezhuthi vanguka. Ee video mattullavarilekku ethikku.')
