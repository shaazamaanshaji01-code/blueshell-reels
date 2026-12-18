# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd248', 'first_family_trip', 'B', 'balcony', 'ഡേ ക്രൂയിസ് മതിയോ\nഅതോ ഓവർനൈറ്റ് വേണോ?', [('A', 'wide', 'വിവേക്, ആദ്യമായി ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യുകയാണ്, ഏതാണ് കൂടുതൽ നല്ലത്?'), ('V', 'V', 'അമ്മൂ, നിങ്ങളുടെ സമയവും താൽപ്പര്യവും അനുസരിച്ച് ഇത് തീരുമാനിക്കാം.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ഡേ ക്രൂയിസ് വൈകുന്നേരം കഴിയും, ഓവർനൈറ്റ് ആണെങ്കിൽ ബോട്ടിൽ താമസിക്കാം.'), ('V', 'V', 'ചെക്ക് ഇൻ സമയവും ക്രൂയിസിംഗ് സമയവും ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'എങ്കിൽ ബോട്ട് ഓപ്പറേറ്ററോട് കൃത്യം സമയം ചോദിച്ചിട്ട് തീരുമാനിക്കാം.')],
 'സമയക്രമം ചോദിച്ചു\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='അല്ലപ്പഴയിൽ ഡേ ക്രൂയിസ് വേണോ അതോ രാത്രി താമസം വേണോ? ഓരോ ബോട്ടിന്റെയും സമയക്രമം ചോദിച്ചു മനസ്സിലാക്കി പ്ലാൻ ചെയ്യൂ. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Should you choose a day cruise or overnight stay in Alleppey? Ask for the exact check-in and check-out times before deciding. Comment for info.',
 cap_mg='Day cruise aano overnight aano nallathu? Check-in, check-out timings chodikkanam. Details-nu comment cheyyu.')

