# check: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd039', 'burned_before', 'A', 'jetty', 'യറ്റം കിട്ടാൻ എഴുത്ത് വേണം.', [('A', 'wide', 'അജ്മലേ, മഴ വന്നാൽ പണം തിരികെ കിട്ടുമോ എന്ന് എഴുതി എടുക്കൂ.'), ('V', 'V', 'ഫാത്തിമാ, എന്തുകൊണ്ട്? അത് അവരുടെ പ്രശ്നം അല്ലേ?'), ('A', 'A', 'ഇല്ല, കാലാവസ്ഥ ക്യാൻസൽ റൂൾ എഴുതി എടുക്കണം.'), ('V', 'wide', 'എഴുതിയില്ലെങ്കിൽ പേടി, എഴുതിയാൽ ശാന്തി.')],
 'റൂൾ എഴുതി എടുക്കൂ.\nമഴ പേടിയല്ല.', topics.CTAS['check'][0], theme='crm',
 cap_ml='മഴ വന്നാൽ ബുക്കിംഗ് ക്യാൻസൽ ആകുമോ എന്ന് റൂൾ എഴുതി എടുക്കുക. കാലാവസ്ഥ കാരണം ക്യാൻസൽ ആകുമ്പോൾ പണം തിരികെ കിട്ടും എന്ന് വ്യക്തമാക്കണം. നിങ്ങളുടെ റൂൾ എഴുതി എടുത്തിട്ടുണ്ട് അല്ലേ?',
 cap_en='Get a written rule on what happens if rain cancels your booking. It should be clear if you get a refund due to weather. Have you written down your weather cancellation rule?',
 cap_mg='Maja vannaa booking cancel aakumo ezhuthu rule edukku. Kaalavastha karaanam cancel aakumppole panna thirike kitthum ezhuthi makkathu. Ninge rule ezhuthi eduthittundo alle?')

duo('ckt040', 'big_group_booking', 'B', 'canal', '3 കാര്യം: കൂട്ടത്തിന്!', [('A', 'wide', 'സുനിലേ, കൂട്ടമായി പോകുമ്പോൾ അധികം ആളുകൾക്ക് എന്താണ് അനുവദിക്കുന്നത്?'), ('V', 'V', 'പ്രിയേ, എന്തുകൊണ്ട്? എല്ലാവരും ഒപ്പം വരുന്നില്ലേ?'), ('A', 'A', 'അധികം ആളുകൾക്ക് വേറേ അനുവദിക്കൽ വേണം.'), ('V', 'wide', 'എഴുതി എടുക്കൂ, പിന്നെ പേടി ഇല്ല.')],
 'അധികം ആളുകൾ.\nഎഴുതി എടുക്കൂ.', topics.CTAS['check'][0], theme='tip',
 cap_ml='കൂട്ടമായി യാത്ര പോകുമ്പോൾ അധികം ആളുകൾക്ക് എന്താണ് അനുവദിക്കുന്നത് എന്ന് ചോദിക്കുക. ഇത് ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ ഗ്രൂപ്പിന്റെ വിശദാംശങ്ങൾ എഴുതി എടുക്കുന്നുണ്ടോ?',
 cap_en="When traveling in a group, ask about the policy for extra guests. This varies by boat. Have you written down your group's details?",
 cap_mg='Koottamaai yaathra pokumppole adhikam aalukalkil enthanu anuvadhikkunna ezhuthi chodiku. Ithu oru boatilum vyathyasappedam. Ninge group-itu visadamshangal ezhuthi edukkundo?')

duo('ckd041', 'far_away_booker', 'A', 'railway', 'ബോർഡിംഗ് പോയിന്റ് എവിടെ?', [('A', 'wide', 'ദിനേശേ, ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി അറിയാമോ?'), ('V', 'V', 'ഷീബേ, എന്തുകൊണ്ട്? നാട്ടുകാർ അറിയും അല്ലേ?'), ('A', 'A', 'അതെ, പക്ഷേ കൃത്യമായ സ്ഥലം ചോദിക്കൂ.'), ('V', 'wide', 'കോൺടാക്ട് നമ്പർ എഴുതി എടുക്കൂ.')],
 'സ്ഥലം + നമ്പർ.\nഎഴുതി എടുക്കൂ.', topics.CTAS['check'][0], theme='faq',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ കൃത്യമായ ബോർഡിംഗ് പോയിന്റ് ചോദിക്കുക. അന്നേ ദിവസം കോൺടാക്ട് ചെയ്യാൻ പറ്റുന്ന ആളുടെ നമ്പറും എഴുതി എടുക്കുക. നിങ്ങൾക്ക് ബോർഡിംഗ് സ്ഥലം അറിയാമോ?',
 cap_en='When booking a boat, ask for the exact boarding point. Also, write down the contact number of the person to reach out to on that day. Do you know your boarding point?',
 cap_mg='Boat booking ilentha kruthamaai boarding point chodiku. Annay divasam contact cheyunna pattunna aaluku numberum ezhuthi edukku. Ninge boarding sthalam ariyamo?')
