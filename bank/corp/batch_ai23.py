# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd100', 'hr_planner', 'B', 'office', 'ടീം ഔട്ടിംഗ് ഡേയോ ഓവർനൈറ്റോ?', [('A', 'wide', 'രാഹുലേ, ഡേയോ ഓവർനൈറ്റോ എന്ന് തീരുമാനിക്കണം.'), ('V', 'V', 'നേഹേ, അത് എങ്ങനെ മുൻകൂട്ടി അറിയാം?'), ('A', 'A', 'സമയം വ്യത്യാസപ്പെടാം, ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ യാത്ര എളുപ്പമാക്കും.')],
 'കൃത്യമായ തീരുമാനം\nയാത്ര സുഖകരമാക്കും', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ടീം ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ഡേയോ ഓവർനൈറ്റോ എന്ന് ആദ്യം തീരുമാനിക്കുക. സമയം മാറാൻ സാധ്യതയുണ്ട്. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Decide if the team outing is day or overnight. Times can vary, so always confirm in advance. Send this to someone who needs it.',
 cap_mg='팀 ഔട്ടിംഗ് പ്ലാൻ ചെയ്യുമ്പോൾ ഡേയോ ഓവർനൈറ്റോ എന്ന് ആദ്യം തീരുമാനിക്കുക. സമയം മാറാൻ സാധ്യതയുണ്ട്. Send this to someone who needs it.')

duo('cpd102', 'client_hosting', 'A', 'houseboat', 'ക്ലയന്റ് യാത്രയിൽ ആഹാര ആവശ്യങ്ങൾ?', [('A', 'wide', 'ബൈജൂ, ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി പറയണം.'), ('V', 'V', 'ലക്ഷ്മീ, മെനു ഓരോ ബോട്ടിലും മാറുமோ?'), ('A', 'A', 'ചോദിച്ചു വാങ്ങി വാട്സാപ്പിൽ ഉറപ്പിക്കുക.'), ('V', 'wide', 'വ്യക്തത ഉണ്ടാകുന്നത് നല്ലതാണ്.')],
 'ആഹാര കാര്യത്തിൽ\nവ്യക്തത വേണം', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റ് യാത്രയിൽ ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി ചർച്ച ചെയ്യുക. മെനു ഓരോ ബോട്ടിലും മാറാറുണ്ട്. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Discuss food needs in advance for client trips. Menus vary by boat. Send this to someone who needs it.',
 cap_mg='ക്ലയന്റ് യാത്രയിൽ ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി ചർച്ച ചെയ്യുക. മെനു ഓരോ ബോട്ടിലും മാറാറുണ്ട്. Send this to someone who needs it.')

duo('cpd103', 'offsite_day', 'A', 'hotellobby', 'സെഷനുകൾ ഉണ്ടോയെന്ന് ചോദിക്കാറുണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, യാത്രയിൽ സെഷനുകളോ ആക്റ്റിവിറ്റിയോ ഉണ്ടോ?'), ('V', 'V', 'നീതൂ, അത് എങ്ങനെ മുൻകൂട്ടി അറിയിക്കും?'), ('A', 'A', 'ആവശ്യങ്ങൾ ബോട്ട് അധികാരികളോട് പറയുക.'), ('V', 'wide', 'എല്ലാം മുൻകൂട്ടി പ്ലാൻ ചെയ്യുക.')],
 'സെഷനുകൾ ഉണ്ടെങ്കിൽ\nമുൻകൂട്ടി പറയുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ഓഫ്സൈറ്റ് യാത്രയിൽ സെഷനുകളോ ആക്റ്റിവിറ്റികളോ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി സംസാരിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Discuss any sessions or activities in advance for offsite trips. Send this to someone who needs it.',
 cap_mg='ഓഫ്സൈറ്റ് യാത്രയിൽ സെഷനുകളോ ആക്റ്റിവിറ്റികളോ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി സംസാരിക്കുക. Send this to someone who needs it.')

duo('cpd105', 'hr_planner', 'B', 'office', 'ഇൻവോイス ആവശ്യമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി യാത്രയ്ക്ക് ഇൻവോイス ആവശ്യമുണ്ടോ?'), ('V', 'V', 'നേഹേ, എപ്പോൾ ഇത് ചോദിക്കണം?'), ('A', 'A', 'ആദ്യം തന്നെ ചോദിച്ചു വാട്സാപ്പിൽ വാങ്ങുക.'), ('V', 'wide', 'കടലാസ് പണികൾ എളുപ്പമാകും.')],
 'ഇൻവോイス വിവരം\nആദ്യം തന്നെ ചോദിക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='കമ്പനി യാത്രയ്ക്ക് ഇൻവോイス ആവശ്യമുണ്ടെങ്കിൽ ബുക്കിംഗ് സമയത്ത് തന്നെ ചോദിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Ask for an invoice at the time of booking if needed for company trips. Send this to someone who needs it.',
 cap_mg='കമ്പനി യാത്രയ്ക്ക് ഇൻവോイス ആവശ്യമുണ്ടെങ്കിൽ ബുക്കിംഗ് സമയത്ത് തന്നെ ചോദിക്കുക. Send this to someone who needs it.')

duo('cpt106', 'startup_team', 'B', 'veranda', '3 കാര്യം: ബോർഡിംഗ് പോയിന്റ്', [('A', 'wide', 'ബാലാ, കൃത്യമായ ബോർഡിംഗ് പോയിന്റ് അറിയാമോ?'), ('V', 'V', 'ശാന്തേ, എവിടെയാണ് റിപ്പോർട്ട് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ബോട്ട് അനുസരിച്ച് സ്ഥലം മാറാം.'), ('V', 'wide', 'റിപ്പോർട്ടിംഗ് സമയം ഉറപ്പാക്കുക.')],
 'ബോർഡിംഗ് പോയിന്റ്\nകൃത്യമായി മനസ്സിലാക്കുക', topics.CTAS['corp'][0], theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പ് യാത്രയ്ക്ക് ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും വളരെ പ്രധാനമാണ്. ഇത് ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെടാം. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Boarding points and reporting times are crucial for startup trips and vary by boat. Send this to someone who needs it.',
 cap_mg='സ്റ്റാർട്ടപ്പ് യാത്രയ്ക്ക് ബോർഡിംഗ് പോയിന്റും റിപ്പോർട്ടിംഗ് സമയവും വളരെ പ്രധാനമാണ്. Send this to someone who needs it.')

