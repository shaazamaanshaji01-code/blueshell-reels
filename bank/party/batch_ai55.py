# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd242', 'anniversary', 'B', 'sunset', 'ആനിവേഴ്സറി സൺസെറ്റ് സമയത്ത്\nആഘോഷിക്കാൻ പറ്റുമോ?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറി സൺസെറ്റ് സമയത്ത് ആഘോഷിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'രശ്മീ, പറ്റും, എന്നാൽ സമയം ഓപ്പറേറ്ററുമായി മുൻകൂട്ടി സംസാരിക്കണം.'), ('A', 'A', 'സർപ്രൈസ് ടൈമിംഗ് എങ്ങനെ സെറ്റ് ചെയ്യും?'), ('V', 'wide', 'ക്രൂയിസ് സമയവും സൺസെറ്റും കണക്കാക്കി സമയം പ്ലാൻ ചെയ്യാം.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും റൂട്ട് വ്യത്യാസപ്പെടാം.'), ('A', 'wide', 'ശരി, ഞാൻ ടൈമിംഗ് വാട്സാപ്പിൽ കൺഫേം ചെയ്യാം.')],
 'സൺസെറ്റ് സമയം\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി സൺസെറ്റ് കാഴ്ചകളോടെ ആഘോഷിക്കാൻ ആഗ്രഹിക്കുന്നുണ്ടോ? സമയം മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കുന്നത് വളരെ പ്രധാനമാണ്. ഈ വിവരം നിങ്ങളുടെ പങ്കാളിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want an anniversary celebration during sunset? Always check the timing with the operator. Send this to your partner.',
 cap_mg='Anniversary sunset time-il celebrate cheyyan agrahikkunundo? Timing mumbtee chodichu urappakkuka. Send this to your partner.')
