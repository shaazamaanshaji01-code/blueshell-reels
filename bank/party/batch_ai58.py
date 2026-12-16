# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd257', 'birthday', 'B', 'hotellobby', 'ബർത്ത്ഡേ കേക്ക് ബോട്ടിൽ എടുക്കുമോ?', [('A', 'wide', 'ജെയ്സൺ, ബർത്ത്ഡേ കേക്ക് ബോട്ടിൽ അനുവദിക്കുമോ?'), ('V', 'V', 'നീതൂ, പല ബോട്ടുകളിലും അതിനുള്ള സൗകര്യം ഉണ്ടാകാറുണ്ട്.'), ('A', 'A', 'നമ്മൾ തന്നെ കൊണ്ടുവരണോ?'), ('V', 'wide', 'അതെ, കേക്ക് നമ്മൾ കരുതേണ്ടി വരും.'), ('V', 'V', 'എങ്കിലും ഒരേസമയം ജീവനക്കാരുമായി സംസാരിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഫോണിൽ ചോദിച്ച് ഉറപ്പാക്കാം.')],
 'കേക്ക് കരുതുക.\nനേരത്തെ ചോദിക്കുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബർത്ത്ഡേ കേക്ക് ബോട്ടിൽ കൊണ്ടുപോകാൻ പറ്റുമോ? യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Can you bring a birthday cake onto the boat? Ask and understand before the trip.',
 cap_mg='Birthday cake boat-il kondupokan pattumo? Yatrakku munpu chodichu manassilakkoo.')

