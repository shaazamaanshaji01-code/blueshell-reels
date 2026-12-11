# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd028', 'first_timer_route', 'A', 'houseboat', 'എല്ലാ ബോട്ടും ഒരേ വഴിയിലാണോ?', [('A', 'wide', 'ബൈജൂ, റൂട്ടുകൾ എപ്പോഴും ഒരേപോലെ ആയിരിക്കില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, പിന്നെ എങ്ങനെയ야ണ് വഴി തീരുമാനിക്കുന്നത്?'), ('A', 'A', 'ബോട്ടും സീസണും അനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'wide', 'ഏത് വഴി പോകുമെന്ന് ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'റൂട്ട് ചോദിക്കുക\nവാട്സാപ്പിൽ ഉറപ്പാക്കുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ടുകൾ ഓരോ ബോട്ടിനും വ്യത്യസ്തമായിരിക്കും. ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാന കായലാണോ തോടുകളാണോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കാൻ മറക്കരുത്.',
 cap_en='Houseboat routes are never fixed. Always ask the operator about the exact areas covered before planning. Share this with someone who needs to know.',
 cap_mg='ഹൗസ്ബോട്ട് റൂട്ടുകൾ ഫിക്സഡ് അല്ല. യാത്രയ്ക്ക് മുൻപ് ഏത് റൂട്ടാണെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

duo('rtd030', 'village_life', 'A', 'veranda', 'നാട്ടിൻപുറം കാണാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ബാലാ, ചെറിയ തോടുകളിലൂടെയാണ് യാത്ര വേണ്ടത്.'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടും തോടുകളിലേക്ക് പോകുമോ?'), ('A', 'A', 'ബോട്ടിന്റെ വലിപ്പവും ജലനിരപ്പും നോക്കിയാണ്.'), ('V', 'wide', 'റൂട്ട് വിവരങ്ങൾ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക.')],
 'നാട്ടിൻപുറം കാണാൻ\nതോടുകളിലൂടെയുള്ള റൂട്ട് നോക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='ഗ്രാമവാസികളുടെ ജീവിതം കാണാൻ ചെറിയ തോടുകളിലെ റൂട്ട് സഹായിക്കും. വലിയ ബോട്ടുകൾ ചില തോടുകളിൽ കയറണമെന്നില്ല. ഈ വിവരം എല്ലാവരിലേക്കും എത്തിക്കൂ.',
 cap_en='To see village life closely, narrow canal routes are best. Check route details with your operator. Send this reel to someone who loves village views.',
 cap_mg='നാട്ടിൻപുറം കാണാൻ തോടുകളിലെ റൂട്ടാണ് നല്ലത്. റൂട്ട് വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('rtd031', 'photo_route', 'A', 'sunset', 'നല്ല ഫോട്ടോ കിട്ടാൻ ഏത് വഴി?', [('A', 'wide', 'ലിജോ, സൂര്യൻ മറയുന്ന കാഴ്ചയാണ് പലരുടെയും ആഗ്രഹം.'), ('V', 'V', 'രശ്മീ, അതിന് എവിടെയാണ് നിൽക്കേണ്ടത്?'), ('A', 'A', 'വെമ്പനാട് കായലിലെ കാഴ്ചകൾ അതിമനോഹരമാണ്.'), ('V', 'wide', 'റൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ചോദിക്കുക.')],
 'നല്ല കാഴ്ചകൾക്കായി\nറൂട്ട് മുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='മനോഹരമായ ഫോട്ടോകൾ എടുക്കാൻ പ്രധാന കായൽ പരപ്പും സൂര്യാസ്തമയ സമയവും സഹായിക്കും. ബോട്ട് എവിടെയാണ് നിർത്തുന്നതെന്ന് ചോദിച്ചറിയുക. ഈ വിവരം ഷെയർ ചെയ്യൂ.',
 cap_en='For great photos and sunset views, lake routes are ideal. Always confirm stopping points in writing. Share this with a photography lover.',
 cap_mg='ഫോട്ടോകൾക്ക് കായൽ റൂട്ടുകൾ നല്ലതാണ്. ബോട്ട് എവിടെ നിർത്തുമെന്ന് ചോദിക്കുക. ഇത് ഫോട്ടോഗ്രാഫി ഇഷ്ടപ്പെടുന്ന സുഹൃത്തിന് അയക്കൂ.')

duo('rtd032', 'short_time', 'B', 'jetty', 'സമയം കുറവാണെങ്കിൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അജ്മലേ, ഒരു ദിവസത്തെ യാത്രയ്ക്ക് റൂട്ട് പ്രധാനമാണ്.'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാം കാണാൻ സാധിക്കുമോ?'), ('A', 'A', 'സമയം അനുസരിച്ച് റൂട്ടിൽ മാറ്റങ്ങൾ വരാം.'), ('V', 'wide', 'ഏത് ഏരിയ കവർ ചെയ്യുമെന്ന് ചോദിക്കുക.')],
 'കുറഞ്ഞ സമയത്ത്\nറൂട്ട് കൃത്യമായി ചോദിക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='സമയം കുറവുള്ളപ്പോൾ എല്ലാ സ്ഥലങ്ങളും കാണാൻ കഴിഞ്ഞെന്ന് വരില്ല. പ്രധാനപ്പെട്ട റൂട്ട് മാത്രം തിരഞ്ഞെടുക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='When time is short, plan your route wisely. Ask the operator which specific areas can be covered. Send this to a busy friend.',
 cap_mg='സമയം കുറയുമ്പോൾ റൂട്ട് കൃത്യമായി പ്ലാൻ ചെയ്യുക. ഏതെല്ലാം സ്ഥലങ്ങൾ കാണാൻ പറ്റുമെന്ന് ചോദിക്കുക. ഇത് തിരക്കുള്ള സുഹൃത്തിന് അയക്കൂ.')

duo('rtd033', 'lake_vs_canal', 'B', 'houseboat', 'റൂട്ട് മാറാൻ കാരണം എന്താണ്?', [('A', 'wide', 'ബൈജൂ, ജലനിരപ്പും സീസണും റൂട്ടിനെ ബാധിക്കാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, അതുകൊണ്ട് റൂട്ട് എപ്പോഴും ഒന്നാണോ?'), ('A', 'A', 'അല്ല, ദിവസവും സാഹചര്യങ്ങൾ മാറാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ റൂട്ട് എഴുതി വാങ്ങുക.')],
 'റൂട്ട് വ്യത്യാസപ്പെടാം\nഎഴുതി വാങ്ങി സൂക്ഷിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='സീസണും ജലനിരപ്പും അനുസരിച്ച് ഹൗസ്ബോട്ട് റൂട്ടുകൾ മാറാം. എന്ത് തന്നെയായാലും റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഈ വിവരം ഷെയർ ചെയ്യുക.',
 cap_en='Routes can change based on water levels and seasons. Always get your confirmed route in writing. Share this helpful tip with others.',
 cap_mg='സീസൺ അനുസരിച്ച് റൂട്ട് മാറാം. വാട്സാപ്പിൽ റൂട്ട് എഴുതി വാങ്ങാൻ മറക്കരുത്. ഇത് എല്ലാവർക്കും ഷെയർ ചെയ്യൂ.')
