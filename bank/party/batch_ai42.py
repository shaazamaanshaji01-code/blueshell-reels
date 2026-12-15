# party: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd180', 'baby_shower', 'A', 'jetty', 'ബേബി ഷോറിൽ ബോട്ടിൽ കേക്ക്', [('A', 'wide', 'അജ്മലേ, ബേബി ഷോർ ആഘോഷിക്കാൻ ബോട്ടിൽ കേക്ക് കൊണ്ടുവരാം?'), ('V', 'V', 'ഫാത്തിമാ, കൊണ്ടുവരാം. പക്ഷേ ഫ്രിഡ്ജ് ഉണ്ടോ ചോദിക്കൂ.'), ('A', 'A', 'ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉത്തരം നേടൂ.'), ('A', 'A', 'ഉത്തരം എങ്ങനെ ലഭിക്കും?'), ('V', 'V', 'രേഖാമൂലം ഉത്തരം കിട്ടിയാൽ മാത്രം കൊണ്ടുവരൂ.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ചോദിക്കും.')],
 'ചോദിച്ച് ഉറപ്പാക്കൂ.\nപിന്നെ കേക്ക്.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബേബി ഷോർ ആഘോഷത്തിന് ബോട്ടിൽ കേക്ക് കൊണ്ടുവരുന്നതിന് മുമ്പ് ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് ചോദിക്കൂ. വാട്സാപ്പിൽ ചോദിച്ച് രേഖാമൂലം ഉത്തരം നേടൂ. നിങ്ങളുടെ ബേബി ഷോർ പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='Before bringing a cake for a baby shower on a boat, ask if there is a fridge. Ask via WhatsApp and get a written answer. How is your baby shower plan?',
 cap_mg='Baby shower aagoshathinu boothil cake konduvranathinu mumbh fridge undo ennodu chodikkoo. Whatsappil chodiyya rekhaamoolam utharam nedoo. Ningalude baby shower plan engane aane?')

duo('ptd182', 'birthday', 'B', 'ferry', 'ബർത്ത്ഡേ സർപ്രൈസ്. ബോട്ടിൽ എങ്ങനെ?', [('A', 'wide', 'ടോണീ, സർപ്രൈസ് ബർത്ത്ഡേ. ബോട്ടിൽ എങ്ങനെ ചെയ്യും?'), ('V', 'V', 'മീരേ, ഓപ്പറേറ്റർ സർപ്രൈസ് ടൈമിംഗ് പ്ലാൻ ചെയ്യാമോ ചോദിക്കൂ.'), ('A', 'A', 'സർപ്രൈസ് ടൈമിംഗ് എങ്ങനെ സാധ്യമാകും?'), ('V', 'wide', 'റൂട്ടും സമയവും മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'എനിക്ക് ടൈമിംഗ് ഉറപ്പിക്കണം.'), ('V', 'V', 'വാട്സാപ്പിൽ ചോദിച്ച് രേഖാമൂലം ഉത്തരം നേടൂ.'), ('A', 'wide', 'ഞാൻ ടൈമിംഗ് ചോദിച്ചറിയാം.')],
 'ടൈമിംഗ് ചോദിക്കൂ.\nപിന്നെ സർപ്രൈസ്.', topics.CTAS['party'][0], theme='crm',
 cap_ml='സർപ്രൈസ് ബർത്ത്ഡേയ്ക്ക് ബോട്ടിൽ പോകുമ്പോൾ ടൈമിംഗ് ഉറപ്പാക്കണം. ഓപ്പറേറ്റർ സർപ്രൈസ് പ്ലാൻ ചെയ്യാമോ ചോദിക്കൂ. വാട്സാപ്പിൽ ചോദിച്ച് രേഖാമൂലം ഉത്തരം നേടൂ. സർപ്രൈസ് ആണോ? ഈ വീഡിയോ അയയ്ക്കൂ.',
 cap_en='When going on a boat for a surprise birthday, fix the timing. Ask if the operator can plan a surprise. Ask via WhatsApp and get a written answer. Is it a surprise? Send this video.',
 cap_mg='Surprise birthdayku boothil pokumbol timing urpakakkanam. Operator surprise plan cheyyaamo chodikkoo. Whatsappil chodiyya rekhaamoolam utharam nedoo. Surprise aano? Ee video ayyakku.')

duo('ptd183', 'anniversary', 'B', 'balcony', 'ആനിവേഴ്സറി. ബോട്ടിൽ എങ്ങനെ?', [('A', 'wide', 'വിവേക്, ആനിവേഴ്സറി ആഘോഷിക്കാൻ ബോട്ടിൽ എങ്ങനെ?'), ('V', 'V', 'അമ്മൂ, ഓപ്പറേറ്റർ എന്തൊക്കെ വരുന്നെന്ന് ചോദിക്കൂ.'), ('A', 'A', 'എന്തൊക്കെ വരുന്നെന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉത്തരം നേടൂ.'), ('A', 'A', 'എനിക്ക് എന്തൊക്കെ കൊണ്ട് പോകണം?'), ('V', 'V', 'നിങ്ങൾ കൊണ്ടുവരേണ്ടതും ചോദിക്കൂ.'), ('A', 'wide', 'ഞാൻ എല്ലാം ചോദിച്ചറിയാം.')],
 'എല്ലാം ചോദിക്കൂ.\nപിന്നെ ആഘോഷം.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി ആഘോഷിക്കാൻ ബോട്ടിൽ പോകുമ്പോൾ ഓപ്പറേറ്റർ എന്തൊക്കെ വരുന്നെന്ന് ചോദിക്കൂ. നിങ്ങൾ കൊണ്ടുവരേണ്ടതും ചോദിക്കൂ. വാട്സാപ്പിൽ ചോദിച്ച് ഉത്തരം നേടൂ. നിങ്ങളുടെ ആനിവേഴ്സറി ഏത് ദിവസമാണ്?',
 cap_en='When going on a boat to celebrate an anniversary, ask the operator what they provide. Ask what you need to bring too. Ask via WhatsApp and get an answer. Which day is your anniversary?',
 cap_mg='Aniversary aagoshikkkan boothil pokumbol operator ennokke varunne chodikkoo. Ngingal konduvaranhandathum chodikkoo. Whatsappil chodiyya utharam nedoo. Ningalude aniversary eth divasamaane?')

