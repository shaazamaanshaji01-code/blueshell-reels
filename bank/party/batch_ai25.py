# party: written by a free AI (openrouter / meta/muse-ember-1.1:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd109', 'birthday', 'B', 'houseboat', 'ബർത്ത്ഡേ ബോട്ടിൽ ചെയ്യാമോ? ഇതാണ് സത്യം', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, കേക്ക്, ഡെക്കറേഷൻ എല്ലാം അവിടെ കിട്ടുമോ?'), ('A', 'A', 'ഡെക്കറേഷനും കേക്കും ആര് ചെയ്യും, നമ്മൾ എന്ത് കൊണ്ടുവരണം എന്ന് ആദ്യം ചോദിക്കണം'), ('V', 'wide', 'ചോദിച്ച് എഴുതി വാങ്ങിയാൽ ആഘോഷം സേഫ്')],
 'ചോദിച്ച് എഴുതി വാങ്ങൂ\nസർപ്രൈസ് തെറ്റില്ല', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ബാക്ക്വാട്ടറിൽ ഹൗസ്ബോട്ടിൽ ബർത്ത്ഡേ ആഘോഷിക്കാൻ പലരും ചോദിക്കാറുണ്ട്. ഡെക്കറേഷൻ, കേക്ക്, സർപ്രൈസ് ടൈമിംഗ് ഇതെല്ലാം ബോട്ട് അനുസരിച്ച് മാറും, അതുകൊണ്ട് എന്തൊക്കെ ചെയ്യാൻ പറ്റും എന്ന് മുൻകൂട്ടി ചോദിച്ച് വാട്ട്സ്ആപ്പിൽ എഴുതി വാങ്ങൂ. നിങ്ങൾ ആദ്യം ചോദിക്കുന്ന കാര്യം ഏതാണ്?',
 cap_en='Many people ask if a birthday can be celebrated on a houseboat in Alleppey backwaters. Decoration, cake and surprise timing vary by boat, so ask what can be arranged and get it in writing on WhatsApp. What will you ask first?',
 cap_mg='Alappuzha backwatersil houseboatil birthday celebrate cheyyamo ennu palarum chodikkunnu. Decoration, cake, surprise timing ellam boat anusarichu maarum, athukondu enthokke cheyyan pattum ennu munkootti chodichu WhatsAppil ezhuthi vaangu. Ningal aadyam chodikkunna karyam ethanu?')
