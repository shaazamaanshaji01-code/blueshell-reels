# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd183', 'seafood_lover', 'B', 'jetty', 'കരിമീൻ എല്ലാ ബോട്ടിലും\nകിട്ടുമെന്ന് കരുതുന്നുണ്ടോ?', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴ യാത്രയിൽ കരിമീൻ ഫ്രൈ നിർബന്ധമാണ്, അത് എല്ലാ ബോട്ടിലും കിട്ടില്ലേ?'), ('V', 'V', 'ഫാത്തിമാ, കരിമീൻ ലോക്കൽ ഫേവറിറ്റ് ആണ്, പക്ഷെ എല്ലാ മെനുവിലും ഇത് ഉണ്ടാകണമെന്നില്ല.'), ('A', 'A', 'അപ്പോൾ കരിമീൻ വേണമെന്ന് ഉണ്ടെങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ബുക്കിങ് സമയത്ത് കരിമീൻ മെനുവിൽ ഉണ്ടോ എന്ന് പ്രത്യേകം ചോദിക്കണം.'), ('V', 'V', 'ചിലപ്പോൾ നമുക്ക് ഇഷ്ടമുള്ള വിഭവങ്ങൾ മുൻകൂട്ടി ആവശ്യപ്പെടാൻ സാധിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ നേരത്തെ തന്നെ മെനു കൺഫേം ചെയ്യാം.')],
 'ഇഷ്ട വിഭവങ്ങൾ\nചോദിച്ചു ഉറപ്പിക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? എല്ലാ ബോട്ടിലും ഒരേ മെനു ആയിരിക്കില്ല എന്ന കാര്യം ഓർക്കുക. നിങ്ങൾക്ക് ആവശ്യമുള്ള വിഭവങ്ങൾ ഉണ്ടോ എന്ന് നേരത്തെ ചോദിക്കണം. കൂടുതൽ വിവരങ്ങൾക്കായി താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Want to try Karimeen on your Alleppey houseboat trip? Not all boats include it in their standard menu. Always confirm your preferences with the operator beforehand. Comment for more info.',
 cap_mg='Houseboat-il Karimeen kittumo? Ella boat-ilum menu vyathyasappettirikkum. Karimeen venamenkil mookooti chodikkaan marakkalle. Comment for more details.')

duo('fdd184', 'veg_family', 'B', 'canal', 'വെജിറ്റേറിയൻ ഫാമിലിക്ക്\nബോട്ടിലെ ഭക്ഷണം എങ്ങനെയുണ്ടാകും?', [('A', 'wide', 'സുനിലേ, ഞങ്ങൾ വെജിറ്റേറിയൻ ആണ്, ഹൗസ്ബോട്ടിൽ ഞങ്ങൾക്ക് പറ്റിയ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'പ്രിയേ, തീർച്ചയായും, പക്ഷെ വെജ് മെനു മാത്രമായി വേണമെന്ന് നേരത്തെ പറയണം.'), ('A', 'A', 'മീൻ കറിക്ക് പകരം നല്ല വെജ് കറികൾ കിട്ടാൻ എന്താണ് വഴി?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുമ്പോൾ വെജ് ഓപ്ഷനുകൾ എന്തൊക്കെയാണെന്ന് ലിസ്റ്റ് ചോദിക്കുക.'), ('V', 'V', 'പലപ്പോഴും നോൺ വെജ് വിളമ്പുന്ന അതേ ബോട്ടിൽ വെജ് വിഭവങ്ങളും ഉണ്ടാകും.'), ('A', 'wide', 'എങ്കിൽ വെജ് മെനു എഴുതി ചോദിച്ചു വാങ്ങുന്നത് തന്നെ സുരക്ഷിതം.')],
 'വെജ് മെനു\nഎഴുതി വാങ്ങൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ വെജിറ്റേറിയൻ വിഭവങ്ങൾ മാത്രം മതിയോ? ബുക്കിങ് സമയത്ത് നിങ്ങളുടെ താല്പര്യം അറിയിച്ചാൽ വെജ് മെനു ഉറപ്പാക്കാം. ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക് ഇത് ഷെയർ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്കായി താഴെ പറയൂ.',
 cap_en='Are you a vegetarian planning an Alleppey houseboat stay? Make sure to request a veg-only menu at the time of booking to avoid surprises. Share this with your travel partner.',
 cap_mg='Veg family aano? Houseboat-il veg food mathram mathiyenkil mookooti parayanam. Menu WhatsApp-il chodichu urappikkaam. Share with your friends.')

duo('fdd185', 'kids_food', 'A', 'kitchen', 'കുട്ടികൾക്കും മുതിർന്നവർക്കും\nഎരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, കൂടെ കുട്ടികളും മുതിർന്നവരും ഉണ്ട്, അവർക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണം.'), ('V', 'V', 'ബിന്ദൂ, അത് സാധ്യമാണ്, പക്ഷെ ബോട്ടിലെ പാചകക്കാരനോട് ഇത് നേരത്തെ പറയണം.'), ('A', 'A', 'മെനുവിൽ മാറ്റം വരുത്താൻ നമുക്ക് അനുവാദമുണ്ടോ?'), ('V', 'wide', 'പലപ്പോഴും മൈൽഡ് ആയ വിഭവങ്ങൾ ആവശ്യപ്പെടാൻ സാധിക്കാറുണ്ട്.'), ('V', 'V', 'ബുക്കിങ് സമയത്ത് തന്നെ എരിവ് കുറഞ്ഞ വിഭവങ്ങൾ വേണമെന്ന് വാട്സാപ്പിൽ പറയുക.'), ('A', 'wide', 'അത് നന്നായി, എങ്കിൽ കുട്ടികൾക്കും സമാധാനമായി കഴിക്കാമല്ലോ.')],
 'മൈൽഡ് ഭക്ഷണം\nനേരത്തെ ആവശ്യപ്പെടൂ', topics.CTAS['food'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണം കുട്ടികൾക്കും മുതിർന്നവർക്കും എരിവ് കൂടുതലായിരിക്കുമോ? നിങ്ങൾക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെങ്കിൽ അത് നേരത്തെ അറിയിക്കാം. ആലപ്പുഴ ഹൗസ്ബോട്ട് വിശേഷങ്ങൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en='Traveling with kids or elders to Alleppey? You can request mild or less spicy food on your houseboat trip. Always communicate your needs during booking. Follow for more tips.',
 cap_mg='Kuttikalkkum muthirnnnavarkkum erivillatha food kittumo? Mild food venamenkil booking samayathu parayuka. Follow for more houseboat tips.')

duo('fdd187', 'seafood_lover', 'B', 'sunset', 'കടൽ വിഭവങ്ങൾ വേണോ?\nഇക്കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'ലിജോ, ഹൗസ്ബോട്ടിൽ വെറൈറ്റി സീഫുഡ് കിട്ടാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'രശ്മീ, നിങ്ങൾക്ക് പ്രത്യേക ഡിഷ് വേണമെങ്കിൽ അത് നേരത്തെ ഓർഡർ ചെയ്യാം.'), ('A', 'A', 'ബോട്ടിൽ കയറിയ ശേഷം പറഞ്ഞാൽ മതിയോ?'), ('V', 'wide', 'അല്ല, സാധനങ്ങൾ വാങ്ങുന്നതിന് മുൻപ് തന്നെ ഓപ്പറേറ്ററെ അറിയിക്കണം.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ ലഭ്യമാണെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക.'), ('A', 'wide', 'അപ്പോൾ നമുക്ക് ഇഷ്ടമുള്ള വിഭവങ്ങൾ പ്ലാൻ ചെയ്യാമെന്നർത്ഥം.')],
 'പ്രത്യേക ഡിഷുകൾ\nമുൻകൂട്ടി പറയൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഇഷ്ടമുള്ള സീഫുഡ് കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? പ്രത്യേക വിഭവങ്ങൾ വേണമെങ്കിൽ അത് നേരത്തെ തന്നെ അറിയിക്കണം. നിങ്ങളുടെ യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Craving special seafood on your Alleppey houseboat? Make sure to inform the operator about your specific choices before they stock up. Send this to your travel buddy!',
 cap_mg='Special seafood venamenkil mookooti parayanam. Booking samayathu thanne list chodikkuka. Send this to your friend planning a trip.')
