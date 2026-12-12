# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd094', 'hr_planner', 'A', 'office', 'ഡേയോ ഓവർനൈറ്റോ\nതീരുമാനിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ടീം യാത്രയ്ക്ക് ഡേയോ ഓവർനൈറ്റോ എന്ന് നോക്കണം.'), ('V', 'V', 'നേഹേ, ഇതിൽ ഏതാണ് നല്ലത് എന്ന് കൺഫ്യൂഷൻ ഉണ്ടോ?'), ('A', 'A', 'ആളുകളുടെ എണ്ണവും സമയവും അനുസരിച്ച് ഇത് ചോദിച്ചറിയാം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'ഡേയോ ഓവർനൈറ്റോ\nകൃത്യമായി ചോദിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ടീം യാത്രയ്ക്ക് ഡേയോ ഓവർനൈറ്റോ എന്ന് തീരുമാനിക്കുന്നത് എങ്ങനെയാണ്? ആളുകളുടെ എണ്ണം അനുസരിച്ച് ചോദിച്ചറിയൂ. വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.',
 cap_en='How to decide between a day trip or overnight for team outings? Ask based on headcount. Make sure to get details in writing on WhatsApp.',
 cap_mg='Team yathrakku day-o overnight-o ennu theerumanikkunnathu enganeyanu? Aalukalude ennam anusarichu chodichariyu. Vivarangal WhatsApp-il ezhuthi vanguka.')

duo('cpd096', 'client_hosting', 'A', 'hotellobby', 'ബോർഡിംഗ് പോയിന്റ്\nതെറ്റാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ക്ലയന്റ് യാത്രയിൽ ബോർഡിംഗ് പോയിന്റ് മാറിപ്പോകാറുണ്ടോ?'), ('V', 'V', 'നീതൂ, കൃത്യമായ സ്ഥലം നേരത്തെ അറിയാമോ?'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റും സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'കൃത്യസമയത്ത് എത്തിച്ചേരാൻ ഇത് സഹായിക്കും.')],
 'ബോർഡിംഗ് പോയിന്റ്\nഉറപ്പായും ചോദിക്കൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റ് യാത്രകളിൽ ബോർഡിംഗ് പോയിന്റ് മാറാതെ നോക്കുന്നത് എങ്ങനെ? കൃത്യമായ സ്ഥലവും സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഇത് യാത്ര സുഗമമാക്കും.',
 cap_en="How to ensure you don't miss the boarding point during client trips? Get the exact location and time in writing on WhatsApp.",
 cap_mg='Client yathrakalil boarding point maarathe nokkunnathu engane? Sthalamum samayavum WhatsApp-il ezhuthi vanguka.')

duo('cpd097', 'offsite_day', 'A', 'park', 'ഇൻവോイス വേണോ?\nഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അനന്തു, ഓഫ്സൈറ്റ് യാത്രയ്ക്ക് ഇൻവോイス ആവശ്യമാണോ?'), ('V', 'V', 'ഗായത്രീ, ഇക്കാര്യം ബുക്ക് ചെയ്യും മുൻപ് ചോദിക്കാറുണ്ടോ?'), ('A', 'A', 'ആവശ്യമായ വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്.')],
 'ഇൻവോイス വിവരം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['corp'][0], theme='faq',
 cap_ml='ഓഫ്സൈറ്റ് യാത്രയ്ക്ക് ഇൻവോイス ആവശ്യമുണ്ടോ? ബുക്ക് ചെയ്യും മുൻപ് ഇത് ചോദിച്ചറിയുക. വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.',
 cap_en='Do you need an invoice for offsite trips? Ask about this before booking and get the details in writing on WhatsApp.',
 cap_mg='Offsite yathrakku invoice avashyamundo? Book cheyyum munpu ithu chodichariyu. Vivarangal WhatsApp-il ezhuthi vanguka.')

duo('cpd098', 'award_trip', 'B', 'veranda', 'ആഹാര ആവശ്യങ്ങൾ\nപറയാറുണ്ടോ?', [('A', 'wide', 'ബാലാ, അവാർഡ് യാത്രയിൽ എല്ലാവരുടെയും ആഹാര ആവശ്യങ്ങൾ നോക്കാറുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, പ്രത്യേകം എന്തെങ്കിലും ആവശ്യങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'ഇക്കാര്യങ്ങൾ മുൻകൂട്ടി ചർച്ച ചെയ്ത് ഉറപ്പാക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.')],
 'ആഹാര ആവശ്യങ്ങൾ\nനേരത്തെ പറയൂ', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് യാത്രകളിൽ ആഹാര ആവശ്യങ്ങൾ എങ്ങനെ മുൻകൂട്ടി അറിയിക്കാം? എല്ലാവരുടെയും താൽപ്പര്യങ്ങൾ ചോദിച്ചറിയുക. വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en="How to inform food requirements in advance for award trips? Ask everyone's preferences and get details in writing on WhatsApp.",
 cap_mg='Award yathrakalil aahara avashyangal engane munkooti ariyikkam? Ellavarude thalpparyangal chodichariyu. WhatsApp-il ezhuthi vanguka.')

duo('cpd099', 'hr_planner', 'B', 'classroom', 'സെഷനുകൾ ഉണ്ടോ?\nഇത് ചോദിക്കൂ', [('A', 'wide', 'ആദർശേ, യാത്രയിൽ എന്തെങ്കിലും സെഷനുകളോ ആക്റ്റിവിറ്റികളോ ഉണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ഇതിനുള്ള സൗകര്യങ്ങൾ ബോട്ടിളിൽ ഉണ്ടോ?'), ('A', 'A', 'ആവശ്യമായ സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സെഷൻ വിവരങ്ങൾ\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['corp'][0], theme='new',
 cap_ml='യാത്രയിൽ സെഷനുകളും ആക്റ്റിവിറ്റികളും പ്ലാൻ ചെയ്യുന്നുണ്ടോ? ബോട്ടിളിലെ സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചറിയുക. വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Are there sessions or activities planned during the trip? Ask about the facilities in advance and get details in writing on WhatsApp.',
 cap_mg='Yathrayil sessionukalum activities-um plan cheyyunundo? Sookshmamayi chodichariyu. Vivarangal WhatsApp-il ezhuthi vanguka.')

