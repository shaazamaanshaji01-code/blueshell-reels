# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd092', 'hr_planner', 'A', 'office', 'ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ\nആളുകളുടെ എണ്ണം കൃത്യമാണോ?\nഅറിയിക്കാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ടീം ഔട്ടിംഗ് ഡേയോ ഓവർനൈറ്റോ?'), ('V', 'V', 'നേഹേ, ആളുകളുടെ എണ്ണം നോക്കാറുണ്ടോ?'), ('A', 'A', 'റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി വാങ്ങുക.')],
 'കൃത്യമായ വിവരം\nവാങ്ങുക.', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ആളുകളുടെ എണ്ണം കൃത്യമായി നോക്കണം. റൂട്ടും മറ്റ് വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.',
 cap_en='Check team count before planning the outing. Always get route details and timings confirmed on WhatsApp.',
 cap_mg='Team outing plan cheyyumbo aaludede ennam nokkanam. Route details whatsappil chodichu urappikkuka.')

duo('cpd093', 'startup_team', 'A', 'hotellobby', 'സ്റ്റാർട്ടപ്പ് യാത്രയ്ക്ക്\nബോർഡിംഗ് പോയിന്റ്\nതെറ്റാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ബോർഡിംഗ് പോയിന്റ് എവിടെയാണ്?'), ('V', 'V', 'നീതൂ, എല്ലാവരും ഒരേ സമയം എത്തുമോ?'), ('A', 'A', 'റിപ്പോർട്ടിംഗ് സമയം ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'കൃത്യസമയത്ത് എത്തിച്ചേരുക.')],
 'കൃത്യസമയത്ത്\nഎത്തുക.', topics.CTAS['corp'][0], theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പ് യാത്രയിൽ ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Know the exact boarding point and reporting time for startup trips. Avoid last-minute confusion.',
 cap_mg='Startup yathrayil boarding pointum reporting timum kurchu chodhichu manassilakkuka.')
