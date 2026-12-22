# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd342', 'elders_trip', 'A', 'jetty', 'അമ്മച്ചിക്ക് ബോട്ടിൽ കയറാൻ സഹായം വേണോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിക്ക് ബോട്ടിൽ കയറാൻ സഹായം വേണോ?'), ('V', 'V', 'ഫാത്തിമാ, അതെ. ജെറ്റിയിൽ നിന്ന് ബോട്ടിലേക്കുള്ള ദൂരം ചോദിക്കണം.'), ('A', 'A', 'സ്വയം കയറാൻ പറ്റുമോ?'), ('V', 'wide', 'സ്റ്റെപ്സും ഘാപിനും സഹായം വേണ്ടിയിരിക്കുന്നു എന്ന് എഴുതിക്കണം.'), ('A', 'A', 'അതെങ്കിൽ എങ്ങനെ?'), ('V', 'V', 'ബോട്ടിന്റെ ഉള്ളിൽ ടോയ്ലറ്റും ശയ്യാപെടും എളുപ്പത്തിൽ എത്താൻ പറ്റുമോ എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'അതെ, പ്രായമായവർക്ക് ഇത് വളരെ പ്രധാനം.'), ('A', 'wide', 'അമ്മച്ചിക്കെടുത്തു ചോദിക്കാം.')],
 'അമ്മച്ചിക്കെടുത്തു\nചോദിക്കാം', topics.CTAS['family'][0], theme='faq',
 cap_ml='പ്രായമായവർ യാത്ര ചെയ്യുമ്പോൾ ബോർഡിംഗ് എളുപ്പമാണോ എന്ന് ചോദിക്കണം. ടോയ്ലറ്റും ബെഡ്റൂമും എളുപ്പത്തിൽ എത്താൻ പറ്റുമോ? അമ്മച്ചിയെ ചോദിക്കൂ.',
 cap_en='When elders travel, ask if boarding is easy. Can they easily reach the toilet and bedroom? Ask for your mom.',
 cap_mg='Praayamaavara yardra cheyumppole boarding ellappamaano chodikkanam. Toiletum bedroomum ellappathil eththaan pattumo? Ammacheyey chodikku.')
