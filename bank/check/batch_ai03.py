# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd014', 'first_booking', 'A', 'balcony', 'ഫോട്ടോ കണ്ട് മാത്രം\nബോട്ട് ബുക്ക് ചെയ്യല്ലേ!', [('A', 'wide', 'വിവേക്, ആദ്യമായി പോകുമ്പോൾ ഫോട്ടോ മാത്രം കണ്ട് മുൻകൂണം കൊടുക്കരുത്.'), ('V', 'V', 'അമ്മൂ, അതിന് പകരം എന്താണ് ചോദിക്കേണ്ടത്?'), ('A', 'A', 'ബോട്ടിലെ ഇപ്പോഴത്തെ അവസ്ഥ വ്യക്തമാക്കുന്ന പുതിയ വീഡിയോ അയക്കാൻ പറയണം.'), ('V', 'wide', 'യഥാർത്ഥ ബോട്ടിന്റെ വീഡിയോ കണ്ട് ഉറപ്പാക്കുന്നത് അബദ്ധം ഒഴിവാക്കും.')],
 'വീഡിയോ ചോദിച്ച്\nമാത്രം ബുക്ക് ചെയ്യൂ!', topics.CTAS['check'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഫോട്ടോകൾ മാത്രം കാണരുത്. ഇപ്പോഴത്തെ വ്യക്തമായ വീഡിയോ അയച്ചുതരാൻ ആവശ്യപ്പെടാം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en="Don't rely only on photos before booking a houseboat. Always ask for a recent video of the boat. Share this with your friends.",
 cap_mg='Houseboat book cheyyunnathinu munp photos mathram kaanaruthu. Ippozhathe vyakthamaya video aavashyappaduka. Ithu mattullavarkkum share cheyyu.')

duo('ckd015', 'big_group_booking', 'A', 'home', 'അധിക ആളുകൾ\nകൂടെ വരുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, കൂട്ടത്തോടെ പോകുമ്പോൾ കൂടുതൽ ആളുകൾ വന്നാൽ പ്രശ്നമാകുമോ?'), ('V', 'V', 'സ്നേഹേ, മുറികളുടെ എണ്ണവും പരമാവധി ആളുകളുടെ പരിധിയും ആദ്യം ചോദിക്കണം.'), ('A', 'A', 'അധിക ആളുകൾക്ക് കയറാൻ അനുവാദമുണ്ടോ എന്ന് നേരത്തെ വ്യക്തമാക്കണം.'), ('V', 'wide', 'ആളുകളുടെ എണ്ണം വ്യക്തമാക്കിയാൽ യാത്ര സമാധാനമുള്ളതാകും.')],
 'ആളുകളുടെ എണ്ണം\nനേരത്തെ പറയൂ!', topics.CTAS['check'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പായി യാത്ര പോകുമ്പോൾ മുറികളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും മുൻകൂട്ടി ചോദിച്ചറിയണം. അധിക ആളുകളുടെ വിവരങ്ങൾ വ്യക്തമാക്കുന്നത് സൗകര്യപ്രദമാണ്. ഈ വിഷയം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='When traveling in a group, check the room count and maximum guest limits beforehand. Confirm extra person rules early. Share this helpful info.',
 cap_mg='Valiya group aayi yaathra pokumbol murikalude ennavum aalukalude parishadhiyum munkootti chodikkuk. Extra person rules vyakthamakkuka. Ithu share cheyyoo.')

duo('ckd016', 'far_away_booker', 'B', 'railway', 'മോശം കാലാവസ്ഥ വന്നാൽ\nപണം തിരികെ കിട്ടുമോ?', [('A', 'wide', 'ദിനേശേ, ദൂരെ നിന്ന് വരുമ്പോൾ മഴ പെയ്താൽ ബുക്കിംഗ് റദ്ദാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഷീബേ, റദ്ദാക്കൽ നിയമങ്ങൾ ബുക്കിംഗിന് മുൻപ് ചോദിച്ചിരുന്നോ?'), ('A', 'A', 'മോശം കാലാവസ്ഥ വന്നാൽ പണം തിരികെ തരുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'റദ്ദാക്കൽ നിബന്ധനകൾ അറിയുന്നത് യാത്ര കൂടുതൽ സുരക്ഷിതമാക്കും.')],
 'റദ്ദാക്കൽ നിയമങ്ങൾ\nനേരത്തെ അറിയൂ!', topics.CTAS['check'][0], theme='crm',
 cap_ml='മഴയോ മോശം കാലാവസ്ഥയോ കാരണം യാത്ര റദ്ദാക്കേണ്ടി വന്നാൽ റീഫണ്ട് കിട്ടുമോ എന്ന് മുൻകൂട്ടി അറിയണം. കൃത്യമായ നിബന്ധനകൾ ചോദിച്ചു മനസ്സിലാക്കൂ. നാട്ടിൽ നിന്നും വരാൻ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Always ask about cancellation and refund rules for bad weather before paying. Plan your backwater trip without stress. Send this to a friend planning a trip.',
 cap_mg='Mazhayo mosham kalavasthayo kaaranam yaathra cancel aayaal refund kittumo ennariyuka. Niyamangal chodichu manassilaakkoo. Yaathra plan cheyyunna koottukaaranu ithu ayachu kodukkoo.')
