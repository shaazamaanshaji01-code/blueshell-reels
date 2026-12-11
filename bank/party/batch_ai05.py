# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd024', 'birthday', 'A', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ.\nകേക്ക് ആര് തരും?', [('A', 'wide', 'ബൈജൂ, കേക്കും ഡെക്കറേഷനും ആര് ചെയ്യും?'), ('V', 'V', 'ലക്ഷ്മീ, ഇതൊക്കെ ബോട്ട്കാരോ ചോദിച്ചു നോക്കൂ.'), ('A', 'A', 'ചിലർ ഒരുക്കും, ബാക്കി നാം കൊണ്ടുവരണം.'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ ചോദിക്കുക.')],
 'ചോദ്യങ്ങൾ ചോദിക്കൂ,\nഉത്തരം നേടൂ.', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബോട്ടിൽ വെച്ച് പിറന്നാൾ ആഘോഷിക്കുമ്പോൾ എന്തൊക്കെ ലഭിക്കുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഡെക്കറേഷൻ കാര്യങ്ങൾ വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കാമോ?',
 cap_en='Ask clearly what can be arranged for a birthday celebration on the boat. Get all details confirmed in writing. Can you share this with your friends?',
 cap_mg='ബോട്ടിൽ ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ അറേഞ്ച് ചെയ്യും എന്ന് ചോദിക്കണം. വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.')

duo('ptd026', 'proposal', 'B', 'sunset', 'പ്രൊപ്പോസ് ചെയ്യാൻ\nമികച്ച സമയം ഏത്?', [('A', 'wide', 'ലിജോ, സൂര്യൻ അസ്തമിക്കുമ്പോൾ പ്രൊപ്പോസ് ചെയ്യാം.'), ('V', 'V', 'രശ്മീ, എന്നാൽ കാലാവസ്ഥ എപ്പോഴും ഒരുപോലെയാകില്ല.'), ('A', 'A', 'സുരക്ഷിതമായി ഡെക്കിൽ ഇരിക്കാൻ ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി സംസാരിക്കുക.')],
 'സുരക്ഷ പ്രധാനം,\nമനോഹരമാക്കൂ നിമിഷം.', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ട് യാത്രയിൽ പ്രൊപ്പോസ് പ്ലാൻ ചെയ്യുമ്പോൾ സുരക്ഷയ്ക്കാണ് മുൻഗണന നൽകേണ്ടത്. കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം പ്രിയപ്പെട്ടവർക്ക് അയച്ചു കൊടുക്കാമോ?',
 cap_en='Plan your proposal safely on the boat deck. Always check details with the operator. Share this with your special someone.',
 cap_mg='പ്രൊപ്പോസ് പ്ലാൻ ചെയ്യുമ്പോൾ ഡെക്കിലെ സുരക്ഷ വളരെ പ്രധാനമാണ്. കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് പ്രിയപ്പെട്ടവർക്ക് അയച്ചു കൊടുക്കൂ.')

duo('ptd027', 'baby_shower', 'B', 'homestay', 'വളകാപ്പ് ആഘോഷം\nസുരക്ഷിതമാണോ?', [('A', 'wide', 'ജോമോനേ, ഗർഭിണികൾ യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ടീനേ, ബോട്ടിലെ സുരക്ഷാ കാര്യങ്ങൾ അറിയാമോ?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്.'), ('V', 'wide', 'കുട്ടികൾ അരികിൽ പോകാതെ നോക്കുക.')],
 'സുരക്ഷ ഉറപ്പാക്കുക,\nസന്തോഷത്തോടെ ആഘോഷിക്കുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='വളകാപ്പ് പോലുള്ള ചടങ്ങുകൾ നടത്തുമ്പോൾ സുരക്ഷാ മുൻകരുതലുകൾ എടുക്കണം. ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഈ അറിവ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Take proper safety precautions during boat celebrations. Ensure life jackets are available. Send this useful tip to your friends.',
 cap_mg='ചടങ്ങുകൾ നടത്തുമ്പോൾ സുരക്ഷാ മുൻകരുതലുകൾ വളരെ പ്രധാനമാണ്. ലൈഫ് ജാക്കറ്റ് കാര്യങ്ങൾ ഉറപ്പാക്കുക. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

duo('ptd028', 'reunion', 'B', 'jetty', 'കൂട്ടുകാർ ഒത്തുകൂടുന്നു.\nആളുകൾ എത്രയാകാം?', [('A', 'wide', 'അജ്മലേ, കൂട്ടം വലുതാണെങ്കിൽ ബോട്ട് മാറുമോ?'), ('V', 'V', 'ഫാത്തിമാ, അംഗങ്ങളുടെ എണ്ണം ഓരോ ബോട്ടിനും വ്യത്യാസമാണ്.'), ('A', 'A', 'ആളുകളുടെ കണക്ക് കൃത്യമായി പറയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചു വാങ്ങുക.')],
 'അംഗങ്ങളുടെ എണ്ണം,\nആദ്യം നോക്കുക.', topics.CTAS['party'][0], theme='faq',
 cap_ml='കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ അംഗങ്ങളുടെ എണ്ണം ബോട്ടിന്റെ ശേഷിക്ക് അനുസരിച്ചായിരിക്കണം. ഇക്കാര്യം ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം ഗ്രൂപ്പിലേക്ക് അയക്കൂ.',
 cap_en='Check the guest capacity before planning a get-together on a boat. Confirm details on WhatsApp. Share this with your group.',
 cap_mg='ഗെറ്റ് ടുഗെതർ പ്ലാൻ ചെയ്യുമ്പോൾ അംഗങ്ങളുടെ എണ്ണം നോക്കണം. ബോട്ടിന്റെ ശേഷി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം വാട്സാപ്പ് ഗ്രൂപ്പിൽ ഇടൂ.')
