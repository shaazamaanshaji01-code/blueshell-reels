# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd044', 'birthday', 'A', 'houseboat', 'ബർത്ത്ഡേ ആഘോഷം,\nഡെക്കറേഷൻ ആര് ചെയ്യും?', [('A', 'wide', 'ബൈജൂ, ഡെക്കറേഷനും കേക്കും ആര് തരുമെന്ന് ചോദിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ട്കാര് ചെയ്ത് തരുമോ?'), ('A', 'A', 'ഓരോ ബോട്ട്കാരും വ്യത്യസ്ത രീതിയിലാണ് ചെയ്യുന്നത്.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കി എഴുതി വാങ്ങുക.')],
 'കൃത്യമായി ചോദിക്കുക,\nഎഴുതി വാങ്ങുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബർത്ത്ഡേ ആഘോഷിക്കുമ്പോൾ ഡെക്കറേഷന്റെ കാര്യങ്ങൾ ബോട്ട്കാരോട് ചോദിച്ച് മനസ്സിലാക്കണം. എതൊക്കെ അവർ ചെയ്തു തരുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ കൂട്ടുകാരിൽ ആരെങ്കിലും അടുത്ത മാസം ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Ask about birthday decorations and what the operator provides. Get all arrangements confirmed in writing on WhatsApp. Do you know someone planning a birthday soon?',
 cap_mg='Birthday aagoshikkumbol decorationine patti boatkaarod chodich manassilakkanam. Whatsaappil ezhuthi vaangan marakkaruth. Ningalude koottukaaril aarenkilum birthday plan ചെയ്യുന്നുണ്ടോ?')
