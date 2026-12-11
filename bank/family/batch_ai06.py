# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd024', 'kids_small', 'B', 'houseboat', 'കുട്ടികൾക്ക് ലൈഫ് ജാക്കറ്റ് ബാധ്യതയോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് ബോട്ടിൽ കയറുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കേണ്ടത് അനിവാര്യമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാവർക്കും ഒരേ സൈസോ? ചെറിയവർക്ക് അത് ധരിക്കാൻ കഴിയുമോ?'), ('A', 'A', 'ഓരോ കുട്ടിക്കും അവരുടെ വയസ്സിനനുസരിച്ചുള്ള സൈസ് ഉണ്ടായിരിക്കണം. ഇത് എഴുത്ത് തിരിച്ചുപിടിക്കൂ.'), ('V', 'wide', 'സൈസ് മാത്രമല്ല, വിശദാംശങ്ങൾ വാട്ട്സാപ്പിൽ കിട്ടിയാൽ തന്നെ മതി.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്ക്\nഎഴുത്ത് തെളിവ് വേണം', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായുള്ള യാത്രയിൽ ലൈഫ് ജാക്കറ്റിന്റെ സൈസ് വളരെ പ്രധാനമാണ്. എല്ലാവർക്കും അനുയോജ്യമായ സൈസ് ഉണ്ടോ എന്ന് ചോദിക്കുക. വിശദാംശങ്ങൾ വാട്ട്സാപ്പിൽ എഴുത്ത് തിരിച്ചുപിടിക്കുന്നത് നല്ലത്.\nനിങ്ങളുടെ കുട്ടികൾക്ക് ഏത് സൈസ് വേണം?',
 cap_en="Life jacket size matters for kids on a boat. Ask if they have the correct size for your child's age. Get the details in writing on WhatsApp for clarity.\nWhat size does your child need?",
 cap_mg='Kuttikalum ayilya yaatrein life jacket in size moli pradhana. Avalarukku enna size adikkunnu etho ennum chodyickuk. Vidyamshrakal whatsappil ezuthu thirichupidikkuth nallath.\nNinjugude kuttikalukku etha size venam?')

duo('fmd025', 'elders_trip', 'B', 'jetty', 'വയസ്സായവർ ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടോ?', [('A', 'wide', 'അജ്മലേ, ജെറ്റിയിൽ നിന്നും ബോട്ടിലേക്ക് കയറുമ്പോൾ വയസ്സായവർക്ക് ബുദ്ധിമുട്ട് തോന്നാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, അതെ, ഗാപ്പ് ക്രോസ് ചെയ്യാൻ പേടിക്കാമല്ലോ? എങ്ങനെ ചെയ്യാം?'), ('A', 'A', 'കയറാൻ രണ്ടുപേർ സഹായം തരണമോ എന്ന് ചോദിക്കുക. ഇത് മുൻപ് നിശ്ചയിക്കൂ.'), ('V', 'wide', 'സഹായം വാഗ്ദാനം ചെയ്യുന്നത് എഴുത്ത് തിരിച്ചുപിടിച്ചാൽ മനസ്സിലാകും.')],
 'കയറാൻ സഹായം\nഎഴുത്ത് തിരിച്ചുപിടിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='വയസ്സായവർ ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ട് തോന്നാറുണ്ട്. ജെറ്റിയിൽ നിന്നും ബോട്ടിലേക്ക് കയറാൻ സഹായം വേണോ എന്ന് ചോദിക്കുക. ഇത് മുൻപ് നിശ്ചയിച്ചാൽ മനസ്സിലാകും.\nനിങ്ങളുടെ വയസ്സായവർക്ക് സഹായം വേണോ?',
 cap_en='Elders may find it hard to board the boat from the jetty. Ask if assistance is provided for boarding. Clarifying this in advance helps.\nDo your elders need help boarding?',
 cap_mg='Vayasyaavar bottil keraan buddhimutti thonnarund. Jettil ninnum bottilekkal keraan sahayam veno ennum chodyickuk. Itho murppu nishchayichaa manossilakum.\nNinjugude vayasyaavarkku sahayam veno?')

duo('fmd026', 'non_swimmers', 'B', 'canal', 'അറിയാത്തവർ ഒപ്പം കയറുമ്പോൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'സുനിലേ, നിങ്ങൾക്ക് നീന്തൽ അറിയില്ലേ? ബോട്ടിലെ ഓപ്പൺ ഡെക്കിൽ കിടക്കുമ്പോൾ സുരക്ഷ വേണം.'), ('V', 'V', 'പ്രിയേ, അതെ, ലൈഫ് ജാക്കറ്റ് ധരിക്കുന്നത് പതിവായിട്ടും ബാധ്യതയോ?'), ('A', 'A', 'അതെ, ഓപ്പൺ ഡെക്കിൽ നിൽക്കുമ്പോഴും കിടക്കുമ്പോഴും ലൈഫ് ജാക്കറ്റ് ധരിച്ചിരിക്കണം.'), ('V', 'wide', 'ഇത് ഒരു നിർബന്ധമാണ്. സുരക്ഷയ്ക്കായി ഇത് പാലിക്കുക.')],
 'ഓപ്പൺ ഡെക്കിൽ\nലൈഫ് ജാക്കറ്റ് ധരിച്ചിരിക്കണം', topics.CTAS['family'][0], theme='new',
 cap_ml='നീന്തൽ അറിയാത്തവർ ബോട്ടിലെ ഓപ്പൺ ഡെക്കിൽ കിടക്കുമ്പോഴും സുരക്ഷ വേണം. ലൈഫ് ജാക്കറ്റ് ധരിക്കുന്നത് നിർബന്ധമാണ്. ഇത് പാലിച്ചാൽ സുരക്ഷിതമായിരിക്കും.\nനിങ്ങൾക്ക് നീന്തൽ അറിയില്ലേ?',
 cap_en='Non-swimmers need safety even on the open deck of a houseboat. Wearing a life jacket is mandatory. Follow this rule for safety.\nCan you swim?',
 cap_mg='Neenthala ariyaathavar bottile open deckil kidakkumppoolum suraksha venam. Life jacket idikkuntho nirbandhamaanu. Itho paalichaa surakshita maayirikum.\nNinjugukku neenthala ariyilla?')

duo('fmd029', 'kids_small', 'A', 'balcony', 'കുട്ടികൾക്ക് ലൈഫ് ജാക്കറ്റ് വേണോ? അതെ!', [('A', 'wide', 'വിവേക്, കുട്ടികൾക്ക് ബോട്ടിൽ കയറുമ്പോൾ ലൈഫ് ജാക്കറ്റ് ധരിക്കുന്നത് അനിവാര്യമാണ്.'), ('V', 'V', 'അമ്മൂ, അതെ, എല്ലാ സൈസിലുമുള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടാകണോ?'), ('A', 'A', 'അതെ, കുട്ടികളുടെ വയസ്സിനനുസരിച്ചുള്ള സൈസ് ഉണ്ടായിരിക്കണം. ഇത് ചോദിക്കുക.'), ('V', 'wide', 'സൈസ് അനുയോജ്യമായിരിക്കണം. ഇത് എഴുത്ത് തിരിച്ചുപിടിക്കൂ.')],
 'കുട്ടികളുടെ സൈസ്\nവ്യക്തമായി ചോദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='കുട്ടികളുടെ സുരക്ഷയ്ക്ക് ലൈഫ് ജാക്കറ്റിന്റെ സൈസ് വളരെ പ്രധാനമാണ്. എല്ലാ സൈസിലുമുള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടോ എന്ന് ചോദിക്കുക. ഇത് എഴുത്ത് തിരിച്ചുപിടിച്ചാൽ മനസ്സിലാകും.\nഇത് നിങ്ങളുടെ കുട്ടികൾക്കുള്ളത്. അയച്ചു കൊടുക്കൂ.',
 cap_en="Life jacket size is crucial for kids' safety. Ask if they have life jackets in all sizes. Get the details in writing.\nThis is for your kids. Send it to them.",
 cap_mg='Kuttikalude surakshayil life jacket in size moli pradhana. Ellaa sizeilum oru life jacket adikkunnu etho ennum chodyickuk. Itho ezuthu thirichupidichaalum manossilakum.\nItho ninjugude kuttikalukullath. Ayachu kodukku.')
