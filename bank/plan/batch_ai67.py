# plan: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld341', 'airport_arrival', 'A', 'office', 'യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ \nഈ 3 കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'രാഹുലേ, ആലപ്പുഴയിലേക്ക് വരുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ലഗ്ഗേജ് വെക്കാനുള്ള സൗകര്യം, യാത്രാ സമയം, പിന്നെ താമസ സൗകര്യം എന്നിവ നോക്കണം.'), ('A', 'A', 'ബോട്ടിന് മുൻപോ ശേഷമോ ഒരു സ്റ്റേ ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'യാത്രയുടെ ക്ഷീണം മാറ്റാൻ ബോട്ടിന് മുൻപോ ശേഷമോ ഒരു റൂം എടുക്കുന്നത് നന്നായിരിക്കും.'), ('V', 'V', 'പ്രത്യേകിച്ച് എയർപോർട്ടിൽ നിന്നോ ദൂരെ നിന്നോ വരുന്നവർക്ക് ഇത് ഉപകരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എന്നാൽ മാത്രമേ നല്ല രീതിയിൽ കായൽ യാത്ര ആസ്വദിക്കാൻ പറ്റൂ.')],
 'യാത്ര പ്ലാൻ \nശരിയായി ചെയ്യൂ', topics.CTAS['plan'][0], theme='new',
 cap_ml='ആലപ്പുഴ യാത്രയ്ക്ക് എത്തുന്ന വഴി കൃത്യമായി പ്ലാൻ ചെയ്യുക. ലഗ്ഗേജ് സൗകര്യങ്ങളും സ്റ്റേയും മുൻകൂട്ടി തീരുമാനിക്കാം. കൂടുതൽ അറിയാൻ പ്ലാൻ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Plan your travel to Alleppey carefully. Consider storage for luggage and nearby stays. Comment PLAN for more.',
 cap_mg='Alleppey yathra plan cheyyumbol luggage saukaryavum stay-yum munnukooti thirumanikkoo. Kooduthal ariyan PLAN ennu comment cheyyu.')

