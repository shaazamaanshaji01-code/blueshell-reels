# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd137', 'office_friends', 'A', 'office', 'ഓഫീസ് യാത്രയിൽ റൂം തികയാതെ വരുമോ?', [('A', 'wide', 'രാഹുലേ, വലിയ സംഘമായി പോകുമ്പോൾ റൂമുകൾ പോരാതെ വരാം.'), ('V', 'V', 'നേഹേ, ഒരു ബോട്ടിൽ എത്ര റൂം ഉണ്ടാകും?'), ('A', 'A', 'ആളുകളുടെ എണ്ണത്തിനനുസരിച്ച് ബോട്ട് മാറും.'), ('V', 'wide', 'കൈവശമുള്ള റൂം വിവരം ചോദിച്ചറിയുക.')],
 'റൂം വിവരങ്ങൾ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['group'][0], theme='new',
 cap_ml='ഓഫീസ് കൂട്ടായ്മയിൽ യാത്ര പോകുമ്പോൾ റൂമുകളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. എത്ര പേർക്ക് താമസിക്കാം എന്ന് കൃത്യമായി ചോദിക്കുക.',
 cap_en='Room counts matter a lot for office group trips. Ask clearly how many people can stay in each boat.',
 cap_mg='Office koottaymayil yatra pokumbol roomkalude ennam valiya pradhanamanu. Ethra perkku thamasikkam ennu krithyamayi chodikkuka.')

duo('grd141', 'college_friends', 'B', 'park', 'കൂട്ടുകാർക്കായി ഈ വിവരം അയക്കൂ', [('A', 'wide', 'അനന്തു, ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുന്നവരുണ്ടോ?'), ('V', 'V', 'ഗായത്രീ, ഇതൊന്ന് അവർക്ക് അയച്ചു കൊടുക്കൂ.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് അറിഞ്ഞിരിക്കേണ്ടത്.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കൂ.')],
 'യാത്ര പോകുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഗ്രൂപ്പ് യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ. യാത്രയ്ക്ക് മുൻപ് അറിയേണ്ട കാര്യങ്ങൾ ഇതാണ്.',
 cap_en='Send this video to your friends who are planning a group trip. Help them know what to check beforehand.',
 cap_mg='Group yatra plan cheyyunna ningalude koottukarkku ee vivaram ayachu kodukku. Yatrayil ariyenda karyangal ithanu.')

