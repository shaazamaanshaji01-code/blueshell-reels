# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd083', 'hr_planner', 'B', 'office', 'ടീം ഔട്ടിംഗ്:\nആളുകളുടെ എണ്ണം കൃത്യമാണോ?', [('A', 'wide', 'രാഹുലേ, ആളുകൾ കൂടുന്നത് ബോട്ടിൽ പ്രശ്നമാണ്.'), ('V', 'V', 'നേഹേ, എണ്ണം എങ്ങനെ മുൻകൂട്ടി പറയും?'), ('A', 'A', 'കൃത്യമായ ഹെഡ്കൗണ്ട് ലിസ്റ്റ് നൽകുക.'), ('V', 'wide', 'വ്യക്തതയോടെ കാര്യങ്ങൾ പ്ലാൻ ചെയ്യൂ.')],
 'കൃത്യമായ എണ്ണം\nനൽകുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ഇത് ബോട്ട് യാത്ര സുഗമമാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ അടുത്ത ഔട്ടിംഗിന് ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Team outing headcount is important for a smooth boat trip. Always confirm the exact number of people before planning. Does your team follow this?',
 cap_mg='Team outing plan cheyyumbol aalukalude ennam romba important aanu. Boat trip smooth aakkan ithu sahayamakkum. Ningal ithu sradhikkarundo?')

duo('cpd085', 'client_hosting', 'B', 'hotellobby', 'ക്ലയന്റ് യാത്ര:\nസിംഗിൾ കോൺടാക്റ്റ് ഉണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ആരാണ് കാര്യങ്ങൾ നോക്കുന്നത്?'), ('V', 'V', 'നീതൂ, പലരും വിളിച്ചാൽ ആശയക്കുഴപ്പമല്ലേ?'), ('A', 'A', 'ഒരാളെ മാത്രം കോൺടാക്റ്റ് ആയി വെക്കുക.'), ('V', 'wide', 'സംശയങ്ങൾ വേഗം തീർക്കാം.')],
 'ഒരാളെ മാത്രം\nകോൺടാക്റ്റ് ആക്കുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ക്ലയന്റുമൊത്തുള്ള യാത്രയിൽ ഒരാളെ മാത്രം കോൺടാക്റ്റ് ആയി വെക്കുന്നത് ആശയക്കുഴപ്പം ഒഴിവാക്കും. ഇത് കാര്യങ്ങൾ എളുപ്പമാക്കും. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Having a single contact person for client trips avoids confusion and makes things smooth. Do you follow this practice?',
 cap_mg='Clientumothulla yathrayil oraala mathram contact aayi vekkunnathu confusion ozhivaakkum. Ithu karyangal eluppamaakkum. Ningal ithu sradhikkarundo?')

duo('cpd088', 'hr_planner', 'A', 'office', 'ഡേയോ ഓവർനൈറ്റോ?\nഎങ്ങനെ തീരുമാനിക്കും?', [('A', 'wide', 'രാഹുലേ, ടീമിന് ഏതാണ് നല്ലതെന്ന് നോക്കണം.'), ('V', 'V', 'നേഹേ, സമയം എത്രയെന്ന് അറിയാമോ?'), ('A', 'A', 'യാത്രയുടെ സമയം കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ നേടുക.')],
 'സമയം കൃത്യമായി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഡേ ട്രിപ്പ് വേണോ ഓവർനൈറ്റ് വേണോ എന്ന് ടീമിന്റെ സൗകര്യത്തിനനുസരിച്ച് തീരുമാനിക്കുക. സമയ വിവരങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങൾ എങ്ങനെയാണ് ഇത് പ്ലാൻ ചെയ്യാറുള്ളത്?',
 cap_en='Decide between day trip or overnight based on team convenience. Always confirm timing details clearly in writing. How do you plan this?',
 cap_mg='Day trip veno overnight veno ennu teaminte saukaryathinanusarichu തീരുമാനikkuka. Timing vivarangal crithyamayi chodichu manassilakkukka. Ningal engane plan cheyyarundu?')
