# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd224', 'joint_family', 'A', 'balcony', 'ഫാമിലിക്ക് ഡേ ക്രൂയിസ്\nആണോ അതോ ഓവർനൈറ്റ്?', [('A', 'wide', 'വിവേക്, കുടുംബത്തോടൊപ്പം ആലപ്പുഴയിൽ ഡേ ക്രൂയിസ് എടുക്കുന്നതാണോ താമസിക്കുന്നതാണോ നല്ലത്?'), ('V', 'V', 'അമ്മൂ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് ഇത് തീരുമാനിക്കാം.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ഡേ ക്രൂയിസിൽ വൈകുന്നേരം വരെ യാത്ര ചെയ്യാം, താമസത്തിന് സൗകര്യം കാണില്ല.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും ക്രൂയിസിംഗ് സമയം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഫാമിലിയോട് ചോദിച്ചിട്ട് തീരുമാനിക്കാം.')],
 'യാത്രയുടെ സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഡേ ക്രൂയിസ് വേണോ ഓവർനൈറ്റ് വേണോ? ഓരോന്നിന്റെയും സമയക്രമം ചോദിച്ചു മനസ്സിലാക്കി തീരുമാനമെടുക്കൂ. നിങ്ങൾക്ക് ഏതാണ് ഇഷ്ടം?',
 cap_en='Day cruise or overnight stay in an Alleppey houseboat? Decide after checking the cruising hours for each. Which one do you prefer?',
 cap_mg='Alleppey houseboat yathrayil day cruise veno overnight veno? Oronninteyum samayakramam chodichu manassilakki theerumanamedukkoo. Ningalkku ethannu ishtam?')
