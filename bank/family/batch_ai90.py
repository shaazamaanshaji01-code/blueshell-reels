# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd372', 'joint_family', 'B', 'houseboat', 'വലിയ ഫാമിലിക്ക് ഒരു ഹൗസ്ബോട്ടിൽ\nഎത്ര പേർക്ക് പോകാം?', [('A', 'wide', 'ബൈജൂ, ഞങ്ങൾ ഒരു വലിയ കുടുംബമാണ്, എല്ലാവർക്കും കൂടി ഒരു ബോട്ടിൽ പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ ബോട്ടിനും അനുവദിച്ചിട്ടുള്ള ഗസ്റ്റ് ലിമിറ്റ് വ്യത്യസ്തമായിരിക്കും.'), ('A', 'A', 'ബെഡ്റൂമുകളുടെ എണ്ണം നോക്കിയാണോ ആളുകളെ കയറ്റുന്നത്?'), ('V', 'wide', 'അതെ, ബെഡ്റൂമുകളുടെ എണ്ണവും ബോട്ടിലെ സൗകര്യങ്ങളും മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'യാത്ര ചെയ്യുന്നവരുടെ എണ്ണം പറഞ്ഞ് ഏത് ബോട്ടാണ് അനുയോജ്യമെന്ന് വാട്സ്ആപ്പിൽ ചോദിക്കൂ.'), ('A', 'wide', 'എങ്കിൽ എല്ലാവരുടെയും എണ്ണം കൃത്യമായി പറഞ്ഞു ചോദിക്കാം.')],
 'ഗസ്റ്റ് ലിമിറ്റ്\nചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='വലിയ കുടുംബവുമായി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ഓരോ ബോട്ടിനും ഗസ്റ്റ് ലിമിറ്റും ബെഡ്റൂമുകളുടെ എണ്ണവും വ്യത്യസ്തമായിരിക്കും. നിങ്ങളുടെ ഗ്രൂപ്പിന് അനുയോജ്യമായ ബോട്ട് ഏതെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Planning an Alleppey houseboat trip with a large family? Guest limits and bedroom counts vary by boat. Ask which boat fits your group size. Any questions?',
 cap_mg='Valiya kudumbathumayi Alleppey houseboat yathra plan cheyyukayaano? Oro boatinum guest limittum bedroomukalude ennavum vyathyasthamaayirikkum. Ningalude groopinuyojyamaaya boat ethhennu chodichu manassilaakkuka. Doubts chodikkoo.')
