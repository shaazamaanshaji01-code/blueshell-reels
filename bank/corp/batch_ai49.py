# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd208', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റിന് വേണ്ടി ബോട്ട്\nബുക്ക് ചെയ്യുമ്പോൾ ഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ജെയ്സൺ, പുറത്തുനിന്ന് വരുന്ന ക്ലയന്റിന് വേണ്ടി ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് നോക്കുന്നുണ്ട്.'), ('V', 'V', 'നീതൂ, ക്ലയന്റ് ഹോസ്റ്റിംഗ് ആണെങ്കിൽ ബോർഡിംഗ് പോയിന്റും സമയവും വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'ബോട്ട് എവിടെ നിന്നാണ് എടുക്കേണ്ടതെന്ന് നമുക്ക് തീരുമാനിക്കാമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും നിശ്ചിത ബോർഡിംഗ് പോയിന്റ് ഉണ്ടാകും, അത് കൃത്യമായി ചോദിക്കണം.'), ('V', 'V', 'ക്ലയന്റ് എത്തുന്ന സമയം അനുസരിച്ച് ക്രൂയിസിംഗ് സമയം അഡ്ജസ്റ്റ് ചെയ്യാൻ പറ്റുമോ എന്ന് നോക്കൂ.'), ('A', 'wide', 'എങ്കിൽ ബോർഡിംഗ് ലൊക്കേഷൻ ഇപ്പോൾ തന്നെ ചോദിച്ചു വാങ്ങാം.')],
 'ബോർഡിംഗ് പോയിന്റ്\nനേരത്തെ ചോദിക്കണം', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റിനെ ആലപ്പുഴയിൽ സ്വീകരിക്കുമ്പോൾ ഹൗസ്ബോട്ട് ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി അറിഞ്ഞിരിക്കണം. ഓരോ ബോട്ടിനും ഇത് വ്യത്യസ്തമായിരിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് CORPORATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Hosting a client in Alleppey? Confirm the boarding point and reporting time beforehand for a smooth experience. Ask for details on WhatsApp.',
 cap_mg='Clientine host cheyyumpol Alleppey houseboat boarding point krithyamayi ariyanam. Oro bottinum ithu vyathyasathamaayirikkum. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

duo('cpd211', 'hr_planner', 'B', 'canal', 'ടീം ഔട്ടിംഗിൽ ആളുകളുടെ\nഎണ്ണം മാറുന്നുണ്ടോ?', [('A', 'wide', 'സുനിലേ, ടീം ഔട്ടിംഗിന് വരുമ്പോൾ അവസാന നിമിഷം ആളുകളുടെ എണ്ണം കൂടിയാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും, ഓരോ ബോട്ടിനും അനുവദനീയമായ ഗസ്റ്റ് ലിമിറ്റ് ഉണ്ട്.'), ('A', 'A', 'ലിമിറ്റിൽ കൂടുതൽ ആളുകൾ കയറാൻ പാടില്ലേ?'), ('V', 'wide', 'ഇല്ല, സുരക്ഷാ കാരണങ്ങളാൽ കൂടുതൽ ആളുകളെ കയറ്റാൻ കഴിയില്ല.'), ('V', 'V', 'കുട്ടികൾ ഉണ്ടെങ്കിൽ അവരുടെ എണ്ണവും മുൻകൂട്ടി അറിയിക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'എങ്കിൽ കൃത്യമായ എണ്ണം ഉറപ്പാക്കിയിട്ട് തന്നെ ബുക്ക് ചെയ്യാം.')],
 'കൃത്യമായ എണ്ണം\nമുൻകൂട്ടി പറയുക', topics.CTAS['corp'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ഗസ്റ്റ് ലിമിറ്റ് വളരെ പ്രധാനമാണ്. അവസാന നിമിഷം ആളുകളുടെ എണ്ണം മാറുന്നത് ബുദ്ധിമുട്ടാകും. കൂടുതൽ അറിയാൻ CORPORATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Guest limits are strict for houseboats in Alleppey. Always confirm the final headcount in advance to ensure safety and comfort. Comment CORPORATE for more info.',
 cap_mg='Alleppey houseboat yathrayil guest limit krithyamayi parayanam. Last minuteil aalukal koodunnathu budhimuttaakum. Kooduthal ariyan CORPORATE ennu comment cheyyu.')

