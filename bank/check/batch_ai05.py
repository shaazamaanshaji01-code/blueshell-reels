# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd026', 'burned_before', 'B', 'jetty', 'അഡ്വാൻസ് കൊടുത്ത ശേഷം പണി കിട്ടിയോ?', [('A', 'wide', 'അജ്മലേ, അഡ്വാൻസ് കൊടുത്ത ശേഷം പണി കിട്ടിയോ?'), ('V', 'V', 'ഫാത്തിമാ, ഇനി ആവർത്തിക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('A', 'A', 'തുക നൽകേണ്ട രീതിയും രസീതും ചോദിക്കൂ.'), ('V', 'wide', 'സുരക്ഷിതമായ രീതിയിൽ മാത്രം പണം നൽകുക.')],
 'രസീത് വാങ്ങൂ\nസമാധാനത്തോടെ യാത്ര ചെയ്യൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് തുക നൽകും മുൻപ് ആർക്കാണ് പണം നൽകുന്നത് എന്ന് വ്യക്തത വരുത്തുക. ഒപ്പം കൃത്യമായ രസീതും ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. ഇത്തരം അനുഭവങ്ങൾ നിങ്ങൾക്ക് ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='Before paying the advance, make sure you know who you are paying and always ask for a proper receipt. Have you faced similar issues before?',
 cap_mg='അഡ്വാൻസ് തുക നൽകും മുൻപ് ആർക്കാണ് പണം നൽകുന്നത് എന്ന് വ്യക്തത വരുത്തുക. ഒപ്പം കൃത്യമായ രസീതും ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. ഇത്തരം അനുഭവങ്ങൾ നിങ്ങൾക്ക് ഉണ്ടായിട്ടുണ്ടോ?')

duo('ckd027', 'big_group_booking', 'B', 'veranda', 'കൂടുതൽ ആളുകൾ ഒപ്പം വരുന്നുണ്ടോ?', [('A', 'wide', 'ബാലാ, കൂടുതൽ ആളുകൾ ഒപ്പം വരുന്നുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, മുറികളുടെ എണ്ണം എങ്ങനെ നോക്കും?'), ('A', 'A', 'അധിക ആളുകളുടെ നിയമങ്ങൾ ചോദിച്ചറിയൂ.'), ('V', 'wide', 'ആളുകൾ കൂടുന്നതിന് അനുസരിച്ച് സംസാരിക്കുക.')],
 'വ്യക്തത വരുത്തൂ\nആയാസരഹിതമായി യാത്ര ചെയ്യൂ', topics.CTAS['check'][0], theme='new',
 cap_ml='വലിയ സംഘമായി യാത്ര പോകുമ്പോൾ മുറികളുടെ എണ്ണവും ആളുകളുടെ പരിധിയും വളരെ പ്രധാനമാണ്. അധികമായി ആളുകൾ വന്നാൽ എന്താണ് നിയമം എന്ന് ചോദിക്കണം. കൂട്ടമായി യാത്ര പോകുമ്പോൾ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When traveling with a large group, bedroom limits and extra person rules are very important. Always clarify these in advance. Send this to someone who needs to see it.',
 cap_mg='വലിയ സംഘമായി യാത്ര പോകുമ്പോൾ മുറികളുടെ എണ്ണവും ആളുകളുടെ പരിധിയും വളരെ പ്രധാനമാണ്. അധികമായി ആളുകൾ വന്നാൽ എന്താണ് നിയമം എന്ന് ചോദിക്കണം. കൂട്ടമായി യാത്ര പോകുമ്പോൾ ഇത് അയച്ചു കൊടുക്കൂ.')

duo('ckd029', 'online_booker', 'B', 'canal', 'ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി അറിയാമോ?', [('A', 'wide', 'സുനിലേ, ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി അറിയാമോ?'), ('V', 'V', 'പ്രിയേ, അവിടെ എത്തുമ്പോൾ ആരെ വിളിക്കും?'), ('A', 'A', 'കൃത്യമായ സ്ഥലവും കോൺടാക്റ്റും ചോദിക്കൂ.'), ('V', 'wide', 'അലച്ചിൽ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'സ്ഥലം ഉറപ്പാക്കൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='യാത്രയുടെ ദിവസം ബോർഡിംഗ് പോയിന്റ് എവിടെയാണെന്നും അന്ന് വിളിക്കേണ്ട വ്യക്തി ആരെയാണെന്നും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. അവസാന നിമിഷത്തെ ടെൻഷൻ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always confirm the exact boarding point and the contact person for the day in advance to avoid last-minute confusion. Send this to a friend who is planning a trip.',
 cap_mg='യാത്രയുടെ ദിവസം ബോർഡിംഗ് പോയിന്റ് എവിടെയാണെന്നും അന്ന് വിളിക്കേണ്ട വ്യക്തി ആരെയാണെന്നും മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം. അവസാന നിമിഷത്തെ ടെൻഷൻ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

duo('ckt030', 'first_booking', 'B', 'houseboat', '3 കാര്യം: ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ്!', [('A', 'wide', 'ബൈജൂ, 3 കാര്യം: ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ്!'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'വീഡിയോയും വാട്സാപ്പ് ഉറപ്പും ലൈഫ് ജാക്കറ്റും.'), ('V', 'wide', 'ഇവ ചോദിക്കാൻ ഒരിക്കലും മടിക്കരുത്.')],
 'ഈ മൂന്ന് കാര്യം\nശ്രദ്ധിക്കൂ കൂട്ടുകാരെ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഉറപ്പായും ചോദിച്ചിരിക്കണം. പുതിയ വീഡിയോ, വാട്സാപ്പ് ഉറപ്പ്, ലൈഫ് ജാക്കറ്റുകൾ എന്നിവയാണ് അവ. പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Here are three things to check before booking a boat: a recent video, written confirmation on WhatsApp, and life jackets for everyone. Send this to a friend starting a shop.',
 cap_mg='ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഉറപ്പായും ചോദിച്ചിരിക്കണം. പുതിയ വീഡിയോ, വാട്സാപ്പ് ഉറപ്പ്, ലൈഫ് ജാക്കറ്റുകൾ എന്നിവയാണ് അവ. പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.')

