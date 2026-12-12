# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd092', 'anniversary', 'A', 'sunset', 'ആനിവേഴ്സറി സർപ്രൈസ് ടൈമിംഗ്\nതെറ്റിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ലിജോ, സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ സമയം വളരെ പ്രധാനമാണ്.'), ('V', 'V', 'രശ്മീ, ടൈമിംഗ് തെറ്റിയാൽ ആ സന്തോഷം കിട്ടില്ല.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് കൃത്യമായ സമയം സംസാരിച്ചു വെക്കുക.'), ('V', 'wide', 'യാത്ര തുടങ്ങും മുൻപ് തന്നെ എല്ലാം ക്രമീകരിക്കുക.')],
 'കൃത്യമായ സമയം\nവാട്സാപ്പിൽ ഉറപ്പിക്കുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ കൃത്യമായ സമയം പാലിക്കാൻ ശ്രദ്ധിക്കണം. ചെറിയ പാളിച്ചകൾ പോലും സന്തോഷം കെടുത്താം. ഓപ്പറേറ്ററോട് സംസാരിച്ച് വ്യക്തത വരുത്തുക. ഈ ചെറിയ കാര്യം ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Timing is everything when planning an anniversary surprise on a boat. Small delays can ruin the moment. Discuss the schedule clearly with the operator. Do you keep this in mind?',
 cap_mg='Anniversary surprise plan cheyumbol timing romba important aanu. Small delays moment spoil cheyyam. Operator-koodi timing discuss cheyyuka. ithu sradhikkarundo?')

duo('ptd093', 'proposal', 'A', 'canal', 'ബോട്ടിൽ പ്രൊപ്പോസ് ചെയ്യാൻ\nആദ്യമായി അറിയേണ്ടത്?', [('A', 'wide', 'സുനിലേ, മനോഹരമായ നിമിഷം ആഗ്രഹിക്കാത്തവരായി ആരാണ് ഉള്ളത്?'), ('V', 'V', 'പ്രിയേ, എന്നാൽ ബോട്ടിലെ സാഹചര്യങ്ങൾ മനസ്സിലാക്കണം.'), ('A', 'A', 'ഗസ്റ്റ് ലിമിറ്റും സമയവും ഓപ്പറേറ്ററോട് ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'മുൻകൂട്ടി ചോദിക്കുക\nഎല്ലാ വിവരവും നേടുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർ ചില കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം. ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യസ്തമാണ്. കൃത്യമായ വിവരങ്ങൾ ചോദിച്ച് മനസ്സിലാക്കുക. സുഹൃത്തുക്കൾക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Those wanting to propose on a boat should know a few basic things first. Rules differ for each boat. Ask for clear details beforehand. Share this with your friends.',
 cap_mg='Boat-il vechu propose cheyyan agrahikkunnavar chila karyangal arinjirikkanam. Oru boat-inteyum rules vyathyastham aanu. details chodichu manassilakkuka. friends-inu share cheyyu.')
