# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd108', 'kids_small', 'A', 'houseboat', 'കുട്ടികളും അമ്മയും? സുരക്ഷിതമാണോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികളെ ബോട്ടിൽ കയറ്റാൻ പേടിക്കേണ്ട വലിയ കാര്യം ഒന്ന് ഉണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്താ അത്? എസി അല്ലെ?'), ('A', 'A', 'അല്ല. കിഡ്സ് സൈസ് ലൈഫ് ജാക്കറ്റ് ആണ് വേണ്ടത്. അത് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാവർക്കും ഒരേ സൈസ് ആണോ? അല്ല, വ്യത്യസ്തം.')],
 'ഇത് ചോദിക്കാൻ മിടുക്കം!\nഅമ്മമാര്ക്ക് അയക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി അലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ, കിഡ്സ് സൈസ് ലൈഫ് ജാക്കറ്റ് ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. ഇത് വഴി കുട്ടികൾക്ക് സുരക്ഷിതമായി യാത്ര ചെയ്യാം. നിങ്ങളുടെ കുട്ടികൾക്ക് ഏത് സൈസ് വേണം?',
 cap_en='Planning a houseboat trip in Alleppey with kids? Ask in advance for kid-sized life jackets. This ensures a safe journey for your little ones. What size do your kids need?',
 cap_mg='Alleppey houseboat trip with kids? Ask for kid-sized life jackets in advance. This ensures a safe journey for your little ones. What size do your kids need?')

duo('fmd109', 'elders_trip', 'A', 'jetty', 'അമ്മച്ചി ബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടോ?', [('A', 'wide', 'അജ്മലേ, ജെറ്റിയിൽ നിന്ന് ബോട്ടിലേക്കുള്ള വ്യത്യാസം അമ്മച്ചിക്ക് ബുദ്ധിമുട്ടാകാം.'), ('V', 'V', 'ഫാത്തിമാ, അതെ, അത് എങ്ങനെ പരിഹരിക്കാം?'), ('A', 'A', 'ബോർഡിംഗ് സമയത്ത് സഹായം വാഗ്ദാനം ചെയ്യണമെന്ന് ചോദിക്കുക.'), ('V', 'wide', 'ഇത് വാട്സാപ്പിൽ മെസ്സേജ് ചെയ്ത് ഉറപ്പാക്കൂ.')],
 'സഹായം ചോദിക്കൂ,\nപേടിക്കേണ്ട.', topics.CTAS['family'][0], theme='crm',
 cap_ml='വയസ്സായവരെയും കൂട്ടി അലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ, ജെറ്റിയിൽ നിന്ന് ബോട്ടിലേക്കുള്ള വ്യത്യാസം ശ്രദ്ധിക്കുക. ബോർഡിംഗ് സമയത്ത് സഹായം വാഗ്ദാനം ചെയ്യണമെന്ന് ചോദിക്കുക. ഇത് വഴി അമ്മച്ചിക്ക് സുരക്ഷിതമായി കയറാം. നിങ്ങളുടെ ബോർഡിംഗ് പ്ലാൻ എന്താണ്?',
 cap_en='When taking elders on a houseboat trip in Alleppey, pay attention to the gap between the jetty and the boat. Ask for assistance during boarding. This ensures a safe boarding for your mother. What is your boarding plan?',
 cap_mg='When taking elders on a houseboat trip in Alleppey, pay attention to the gap between the jetty and the boat. Ask for assistance during boarding. This ensures a safe boarding for your mother. What is your boarding plan?')

duo('fmd111', 'first_family_trip', 'B', 'sunset', 'ഗൾഫിൽ നിന്ന് വരുന്നവർക്ക് യാത്ര ദിവസം', [('A', 'wide', 'ലിജോ, ഗൾഫിൽ നിന്ന് എത്തുന്ന കുടുംബങ്ങൾക്ക് യാത്ര ദിവസം തിരഞ്ഞെടുക്കാൻ ബുദ്ധിമുട്ടുണ്ട്.'), ('V', 'V', 'രശ്മീ, അതെ, എങ്ങനെ തിരഞ്ഞെടുക്കാം?'), ('A', 'A', 'ഫെറി സമയം, ബോട്ട് ലഭ്യത മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'ഇത് വഴി യാത്ര സൗകര്യപൂർവ്വം ചെയ്യാം.')],
 'സമയം ചോദിക്കൂ,\nപേടിക്കേണ്ട.', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് അലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് വരുന്ന കുടുംബങ്ങൾക്ക്, യാത്ര ദിവസം തിരഞ്ഞെടുക്കാൻ ബുദ്ധിമുട്ടുണ്ട്. ഫെറി സമയം, ബോട്ട് ലഭ്യത മുൻകൂട്ടി ചോദിക്കുക. ഇത് വഴി യാത്ര സൗകര്യപൂർവ്വം ചെയ്യാം. നിങ്ങളുടെ യാത്ര ദിവസം ഏതാണ്?',
 cap_en='For families coming from the Gulf for a houseboat trip in Alleppey, choosing the travel day can be difficult. Ask in advance about ferry times and boat availability. This ensures a convenient journey. What is your travel day?',
 cap_mg='For families coming from the Gulf for a houseboat trip in Alleppey, choosing the travel day can be difficult. Ask in advance about ferry times and boat availability. This ensures a convenient journey. What is your travel day?')

duo('fmd112', 'non_swimmers', 'A', 'houseboat', 'നീന്തൽ അറിയാത്തവർ ഡെക്കിലാണോ?', [('A', 'wide', 'ബൈജൂ, നീന്തൽ അറിയാത്തവർക്ക് ഓപ്പൺ ഡെക്കിൽ സുരക്ഷിതമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അതെ, എങ്ങനെ സുരക്ഷിതമാക്കാം?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് ധരിക്കണം എന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'ഇത് വഴി സുരക്ഷിതമായി ഡെക്കിൽ ഇരിക്കാം.')],
 'ജാക്കറ്റ് ധരിക്കൂ,\nസുരക്ഷിതം.', topics.CTAS['family'][0], theme='faq',
 cap_ml='നീന്തൽ അറിയാത്തവർക്ക് അലപ്പുഴയിലെ ഹൗസ്ബോട്ട് യാത്രയിൽ ഓപ്പൺ ഡെക്കിൽ സുരക്ഷിതമാണോ? ലൈഫ് ജാക്കറ്റ് ധരിക്കണം എന്ന് ഉറപ്പാക്കുക. ഇത് വഴി സുരക്ഷിതമായി ഡെക്കിൽ ഇരിക്കാം. നിങ്ങളുടെ കുടുംബത്തിൽ നീന്തൽ അറിയാത്തവർ ഉണ്ടോ?',
 cap_en='Is it safe for non-swimmers to be on the open deck during a houseboat trip in Alleppey? Ensure they wear life jackets. This ensures a safe stay on the deck. Are there any non-swimmers in your family?',
 cap_mg='Is it safe for non-swimmers to be on the open deck during a houseboat trip in Alleppey? Ensure they wear life jackets. This ensures a safe stay on the deck. Are there any non-swimmers in your family?')

duo('fmd113', 'kids_small', 'B', 'jetty', 'കുട്ടികൾക്ക് ബോട്ടിൽ കയറാൻ പറ്റുമോ?', [('A', 'wide', 'അജ്മലേ, കുട്ടികളെ ബോട്ടിൽ കയറ്റുമ്പോൾ ശ്രദ്ധിക്കേണ്ട വലിയ കാര്യം ഒന്ന് ഉണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, എന്താ അത്? എസി അല്ലെ?'), ('A', 'A', 'അല്ല. ജെറ്റിയിൽ നിന്ന് ബോട്ടിലേക്കുള്ള വ്യത്യാസം ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'ഇത് വഴി കുട്ടികൾക്ക് സുരക്ഷിതമായി കയറാം.')],
 'വ്യത്യാസം ശ്രദ്ധിക്കൂ,\nപേടിക്കേണ്ട.', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുട്ടികളെ അലപ്പുഴയിലെ ഹൗസ്ബോട്ടിൽ കയറ്റുമ്പോൾ, ജെറ്റിയിൽ നിന്ന് ബോട്ടിലേക്കുള്ള വ്യത്യാസം ശ്രദ്ധിക്കുക. ഇത് വഴി കുട്ടികൾക്ക് സുരക്ഷിതമായി കയറാം. നിങ്ങളുടെ കുട്ടികൾക്ക് ബോട്ടിൽ കയറാൻ പറ്റുമോ?',
 cap_en='When taking kids on a houseboat in Alleppey, pay attention to the gap between the jetty and the boat. This ensures a safe boarding for your kids. Can your kids board the boat safely?',
 cap_mg='When taking kids on a houseboat in Alleppey, pay attention to the gap between the jetty and the boat. This ensures a safe boarding for your kids. Can your kids board the boat safely?')
