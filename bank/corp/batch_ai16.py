# corp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd070', 'hr_planner', 'B', 'office', 'ടീം ട്രിപ്പിൽ സമയം വൈകാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ടീം ട്രിപ്പിന് എല്ലാവരും കൃത്യസമയത്ത് എത്താൻ എന്താ വഴി?'), ('V', 'V', 'നേഹേ, എല്ലാവർക്കും കൃത്യമായ റിപ്പോർട്ടിംഗ് ടൈം കൊടുക്കാറുണ്ടോ?'), ('A', 'A', 'ഇല്ല, ഏകദേശം സമയം പറയുകയാണ് പതിവ്.'), ('V', 'wide', 'കൃത്യമായ ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് ടൈമും മുൻകൂട്ടി നൽകണം.')],
 'റിപ്പോർട്ടിംഗ് സമയം\nനേരത്തെ തീരുമാനിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ എല്ലാവരും കൃത്യസമയത്ത് എത്താൻ കൃത്യമായ റിപ്പോർട്ടിംഗ് ടൈമും ബോർഡിംഗ് പോയിന്റും മുൻകൂട്ടി നൽകുക. ഓരോ ബോട്ടിനും സമയക്രമങ്ങൾ വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='When planning a team outing, convey exact reporting time and boarding location to everyone in advance. Timing details vary by boat. Share your queries in comments.',
 cap_mg='Team outing plan cheyyumpol ellavarum krithya samayath ethan boarding pointum reporting timum munkootti nalkuka. Samayangalk maattam varam. Comment cheyyu.')

duo('cpd072', 'client_hosting', 'B', 'houseboat', 'ക്ലയന്റിന് ബില്ല് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ക്ലയന്റ് ട്രിപ്പിന് ഇൻവോയ്സ് കിട്ടുമോ എന്ന് ചോദിക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ബുക്കിംഗിന് മുൻപ് ഇൻവോയ്സ് കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചോ?'), ('A', 'A', 'ഇല്ല, നേരിട്ട് വന്ന ശേഷം ചോദിക്കാമെന്നാണ് വിചാരിച്ചത്.'), ('V', 'wide', 'ഇൻവോയ്സ് വേണമെങ്കിൽ അത് മുൻകൂട്ടി ചോദിച്ച് ഉറപ്പാക്കണം.')],
 'ഇൻവോയ്സ് കാര്യങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='കോർപ്പറേറ്റ് അല്ലെങ്കിൽ ക്ലയന്റ് യാത്രകളിൽ കമ്പനി ആവശ്യത്തിനുള്ള ഇൻവോയ്സ് വിവരങ്ങൾ മുൻകൂട്ടി വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. വ്യവസ്ഥകൾ ഓരോ ബോട്ടിലും വ്യത്യസ്തമാണ്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure invoice requirements for client trips are clarified in writing on WhatsApp prior to booking. Terms vary per boat. Comment for details.',
 cap_mg='Corporate client yathrakalil invoice karyangal munkootti WhatsAppil choodhichu urappakkuka. Vyavasthakal maaralam. Kooduthal ariyan comment cheyyu.')

duo('cpd075', 'hr_planner', 'B', 'hotellobby', 'ഏകദിന ട്രിപ്പാണോ അതോ രാപ്പാർപ്പോ?', [('A', 'wide', 'ജെയ്സൺ, ടീം ട്രിപ്പിന് ഡേ ക്രൂയിസ് വേണോ ഓവർനൈറ്റ് വേണോ?'), ('V', 'V', 'നീതൂ, ടീമിന്റെ ലക്ഷ്യവും സമയവും അനുസരിച്ച് തീരുമാനിച്ചോ?'), ('A', 'A', 'ഇല്ല, അത് ആലോചിക്കാതെയാണ് ബോട്ട് തിരയുന്നത്.'), ('V', 'wide', 'ഡേ ക്രൂയിസ് ആണോ ഓവർനൈറ്റ് ആണോ എന്ന് ആദ്യം തീരുമാനിക്കണം.')],
 'ട്രിപ്പ് രീതി\nആദ്യം തീരുമാനിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ടീം ഔട്ടിംഗ് ആസൂത്രണം ചെയ്യുമ്പോൾ ഡേ ക്രൂയിസ് വേണമെന്നോ അതോ ഓവർനൈറ്റ് വേണമെന്നോ ആദ്യം ഉറപ്പിക്കുക. ക്രൂയിസിംഗ് സമയങ്ങൾ വ്യത്യസ്തമായിരിക്കും. അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Decide first whether your team outing requires a day cruise or an overnight stay. Cruising hours vary by boat. Comment to know more.',
 cap_mg='Team outing plan cheyyumpol day cruise venamo overnight venamo enn thirumanikkuka. Cruising hours maaram. Ariyan comment cheyyu.')
