# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd237', 'far_away_booker', 'A', 'balcony', 'മഴ പെയ്താൽ ബുക്കിംഗ് പോകുമോ?', [('A', 'wide', 'വിവേക്, യാത്രയുടെ ദിവസം മഴ പെയ്താൽ ബുക്കിംഗ് ക്യാൻസൽ ആകുമോ?'), ('V', 'V', 'അമ്മൂ, അത് ഓരോ ബോട്ടിന്റെയും നയങ്ങളെ ആശ്രയിച്ചിരിക്കും.'), ('A', 'A', 'മഴ പെയ്താൽ പണം തിരികെ കിട്ടുമോ?'), ('V', 'wide', 'മോശം കാലാവസ്ഥ വന്നാൽ ക്യാൻസലേഷൻ റൂൾ എന്താണെന്ന് മുമ്പേ ചോദിക്കണം.'), ('V', 'V', 'ഈ നിയമങ്ങൾ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഇനി മുതൽ ഈ കാര്യങ്ങൾ വ്യക്തമായി ചോദിച്ചറിയാം.')],
 'ക്യാൻസലേഷൻ റൂൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='മഴ പെയ്താൽ അല്ലെങ്കിൽ മോശം കാലാവസ്ഥ വന്നാൽ ബുക്കിംഗിന്റെ സ്ഥിതി എന്താകും? ക്യാൻസലേഷൻ റൂൾ എന്താണെന്ന് ബുക്ക് ചെയ്യും മുൻപ് ചോദിച്ചറിയുക. ഈ ചെറിയ കാര്യം ശ്രദ്ധിച്ചാൽ വലിയ ടെൻഷൻ ഒഴിവാക്കാം. നിങ്ങളുടെ യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What happens to your booking if it rains or weather turns bad? Always check the cancellation rules before booking your houseboat. Send this tip to your travel partner.',
 cap_mg='Mazha peythaal booking cancel aakumo? Cancellation rule enthaanu ennu munpe chodikkuka. Trip plan cheyyunna friend-inu ithu send cheyyoo.')
