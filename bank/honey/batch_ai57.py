# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd263', 'newly_married', 'A', 'houseboat', 'ഹണിമൂണിന് ഷെയറിങ് ബോട്ട്\nവേണ്ടേ? 3 കാര്യം', [('A', 'wide', 'ബൈജൂ, ഹണിമൂൺ യാത്രയ്ക്ക് ഹൗസ്ബോട്ട് എടുക്കുമ്പോൾ ഷെയറിങ് ബോട്ട് ബുക്ക് ചെയ്യാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഹണിമൂൺ യാത്രയിൽ രണ്ടുപേർക്ക് മാത്രമുള്ള പ്രൈവറ്റ് ബോട്ടാണ് കൂടുതൽ നല്ലത്.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'ഷെയറിങ് ബോട്ടിൽ മറ്റ് യാത്രക്കാരും ഒപ്പമുണ്ടാകും. പ്രൈവസി കുറവായിരിക്കും.'), ('V', 'V', 'ഡൈനിംഗ് ഏരിയയും കാഴ്ചകൾ കാണുന്ന സ്ഥലവും എല്ലാവരും ഒന്നിച്ച് ഉപയോഗിക്കേണ്ടി വരും.'), ('A', 'wide', 'എന്നാൽ പിന്നെ പ്രൈവറ്റ് ബോട്ട് തന്നെ ബുക്ക് ചെയ്യാം.')],
 'സ്വകാര്യത വേണമെങ്കിൽ\nപ്രൈവറ്റ് ബോട്ട് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പ്രൈവസി വളരെ പ്രധാനമാണ്. ഷെയറിങ് ബോട്ട് ആണോ പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന് ബുക്ക് ചെയ്യും മുൻപ് ചോദിച്ച് അറിയുക. നിങ്ങളുടെ ഹണിമൂൺ യാത്രയിലെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Privacy is key when planning an Alleppey houseboat trip for a honeymoon. Always ask if it is a private or shared boat before booking. What doubts do you have about backwater trips?',
 cap_mg='Alappuzha houseboat honeymoon yathra plan cheyyumpol privacy valare pradhanamanu. Sharing boat aano private boat aano enn chodhichu ariyu. Ningalude doubt enthanu?')

duo('hnd265', 'nri_couple', 'A', 'sunset', 'വൈകുന്നേരം ബോട്ട്\nഎവിടെയായിരിക്കും എന്ന് ചോദിച്ചോ?', [('A', 'wide', 'ലിജോ, ഹൗസ്ബോട്ട് യാത്രയിൽ സൂര്യാസ്തമയം കാണാൻ ബോട്ട് കായലിന് നടുവിൽ ഉണ്ടാകുമോ?'), ('V', 'V', 'രശ്മീ, വൈകുന്നേരം ബോട്ട് നിർത്തിയിടുന്ന സ്ഥലം ഓരോ ഓപ്പറേറ്റർക്കും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'കാഴ്ച കിട്ടുന്ന സ്ഥലത്താണോ ബോട്ട് നിർത്തുക?'), ('V', 'wide', 'ചില ബോട്ടുകൾ കായലോരത്തും മറ്റ് ചിലത് നിശ്ചലമായ വഴികളിലുമാണ് നിർത്തുന്നത്.'), ('V', 'V', 'പോകുന്ന വഴിയിൽ സൂര്യാസ്തമയം കാണാൻ പറ്റുമോ എന്ന് ബുക്കിങ്ങിന് മുൻപ് വാട്സാപ്പിൽ ചോദിക്കുക.'), ('A', 'wide', 'അത് മുൻകൂട്ടി എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും.')],
 'സൂര്യാസ്തമയ സ്ഥലം\nവാട്സാപ്പിൽ അറിയൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ വൈകുന്നേരത്തെ സൂര്യാസ്തമയം പ്രധാന കാഴ്ചയാണ്. ബോട്ട് എവിടെയാണ് നിർത്തുക എന്നും റൂട്ട് എങ്ങനെയാണെന്നും മുൻകൂട്ടി ചോദിച്ച് അറിയുക. ഇത്തരം കാര്യങ്ങൾ വ്യക്തമായി ചോദിക്കാറുണ്ടോ?',
 cap_en='Sunset views are a highlight on an Alleppey houseboat trip. Ask the operator in advance where the boat anchors in the evening. Do you usually clarify details on WhatsApp?',
 cap_mg='Alleppey houseboat yathrayil evening sunset pradhanamanu. Boat evideyanu nirthuka enn mumbaye chodhichu ariyu. Ningal ithokke chodhikkaarundo?')

duo('hnd266', 'surprise_planner', 'A', 'homestay', 'ഹണിമൂൺ ബോട്ടിൽ കേക്കും\nഅലങ്കാരവും കിട്ടുമോ?', [('A', 'wide', 'ജോമോനേ, ഹണിമൂൺ യാത്രയിൽ ബോട്ടിൽ കേക്ക് സർപ്രൈസ് ഒരുക്കാൻ സാധിക്കുമോ?'), ('V', 'V', 'ടീനേ, ചില ബോട്ട് ഓപ്പറേറ്റർമാർ കേക്കും പൂക്കളുടെ അലങ്കാരങ്ങളും ചെയ്തു നൽകാറുണ്ട്.'), ('A', 'A', 'അത് എല്ലാ ബോട്ടിലും ഒരുപോലെ കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, അത് ഓരോ ഓപ്പറേറ്ററുടെ സേവനത്തിനനുസരിച്ച് മാറ്റമുണ്ടാകും.'), ('V', 'V', 'കേക്ക് അവർ തരുമോ എന്ന് വാട്സാപ്പിൽ ചോദിച്ച് സന്ദേശമായി വാങ്ങി വെക്കണം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ സർപ്രൈസ് കാര്യം വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'സർപ്രൈസ് കാര്യങ്ങൾ\nഎഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ഹണിമൂൺ യാത്രയിൽ കേക്കോ പൂക്കളുടെ അലങ്കാരമോ വേണമെങ്കിൽ അത് നേരത്തെ ചോദിക്കണം. ഓപ്പറേറ്റർ അത് നൽകുമോ എന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങുക. ഇത്തരം സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='If you want a cake or floral decoration on your Alleppey houseboat honeymoon, confirm it early. Get written confirmation from the operator on WhatsApp. Are you planning a surprise trip?',
 cap_mg='Alleppey houseboat honeymoon yathrayil cake floral decoration chodhichu urappaakku. Operator athu nalkumo enn WhatsApp-il ezhuthi vaangoo. Ningal surprise plan cheyyundo?')

duo('hnd268', 'newly_married', 'A', 'jetty', 'ഹണിമൂൺ യാത്രയ്ക്ക്\nഹൗസ്ബോട്ട് ആണോ തിരയുന്നത്?', [('A', 'wide', 'അജ്മലേ, ഹണിമൂണിന് ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, പ്രൈവറ്റ് ബോട്ട് ആണോ എന്ന് ഉറപ്പാക്കുകയാണ് ആദ്യം ചെയ്യേണ്ടത്.'), ('A', 'A', 'കൂടെ ആരെങ്കിലും ഉണ്ടാകുമോ എന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'രണ്ടുപേർക്ക് മാത്രമുള്ള ബോട്ടാണോ അതോ ഷെയറിങ് ബോട്ടാണോ എന്ന് ചോദിക്കുക.'), ('V', 'V', 'റൂമിന്റെ പുതിയ വീഡിയോയും എസി പ്രവർത്തിക്കുന്ന സമയവും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഇത് ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കാം.')],
 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ!', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ഹണിമൂണിനായി പ്ലാൻ ചെയ്യുമ്പോൾ പ്രൈവസിയും എസി സമയവും വാട്സാപ്പിൽ ചോദിക്കണം. ഈ വിവരങ്ങൾ ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning an Alleppey houseboat trip for a honeymoon, always confirm privacy and AC hours on WhatsApp. Share this helpful reel with a friend planning their honeymoon!',
 cap_mg='Alleppey houseboat honeymoon plan cheyyumpol privacy AC time WhatsApp-il chodhichu urappaakku. Ee reel honeymoon plan cheyyunna koottukaaranu ayachu kodukkoo.')

duo('hnt269', 'surprise_planner', 'A', 'canal', '3 കാര്യം:\nഹണിമൂൺ ബോട്ട് ബുക്കിങ്ങിൽ', [('A', 'wide', 'സുനിലേ, ഹണിമൂൺ ബോട്ട് യാത്ര ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഏതാണ്?'), ('V', 'V', 'പ്രിയേ, ഒന്ന്, രണ്ടുപേർക്ക് മാത്രമുള്ള പ്രൈവറ്റ് ബോട്ട് ആണെന്ന് ഉറപ്പ് വരുത്തുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, കേക്കോ അലങ്കാരങ്ങളോ സർപ്രൈസ് ആയി വേണമെങ്കിൽ അത് നേരത്തെ വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'V', 'മൂന്ന്, മുറിയുടെ സമീപകാലത്തെ പുതിയ വീഡിയോ അയച്ചുവാങ്ങി ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഈ 3 കാര്യങ്ങളും ഞാൻ വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തമാക്കാം.')],
 'ബുക്കിങ്ങിന് മുൻപ്\nവാട്സാപ്പിൽ ഉറപ്പാക്കൂ', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ പ്രൈവസി, അലങ്കാരങ്ങൾ, റൂം വീഡിയോ എന്നിവ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. ഹണിമൂൺ യാത്രയിൽ നിങ്ങൾ എന്തിനാണ് കൂടുതൽ പ്രാധാന്യം നൽകുന്നത്?',
 cap_en='When booking an Alleppey houseboat, confirm privacy, decorations, and room videos on WhatsApp. What is most important to you on a honeymoon trip?',
 cap_mg='Alleppey houseboat book cheyyumpol privacy, decorations, room video enniva WhatsApp-il chodhichu vaangoo. Ningal enthaanu pradhana karayamayi nokkunnath?')

