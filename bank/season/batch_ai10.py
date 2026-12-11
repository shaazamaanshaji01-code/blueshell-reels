# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd047', 'monsoon_lover', 'A', 'canal', 'മഴക്കാലത്ത് മഴ ഉറപ്പാണോ?', [('A', 'wide', 'സുനിലേ, മഴക്കാലത്ത് മഴ എപ്പോൾ വേണമെങ്കിലും പെയ്യാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എല്ലാ ദിവസവും മഴ പെയ്യുമോ?'), ('A', 'A', 'ഐഎംഡി പ്രവചനം നോക്കുക.'), ('V', 'wide', 'കൃത്യമായ വിവരം മുൻകൂട്ടി അറിയുക.')],
 'കാലാവസ്ഥ അറിയുക\nയാത്ര പ്ലാൻ ചെയ്യുക', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് മഴയുടെ കാര്യത്തിൽ വ്യക്തത വേണം. ഐഎംഡി പ്രവചനം നോക്കുന്നത് എപ്പോഴും നല്ലതാണ്. സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Check weather forecasts during the monsoon season. Always be prepared before your trip. Send this reel to someone who needs it.',
 cap_mg='Mazhakkalathu mazhayude karyathil vyakthatha venam. IMD pravachanam nokkuvathu nallathaanu. Send this reel to your friend.')

duo('snd048', 'winter_visitor', 'A', 'houseboat', 'സീസണിൽ സമയം മാറുമോ?', [('A', 'wide', 'ബൈജൂ, തിരക്കുളള സീസണിൽ പല കാര്യങ്ങളും മാറാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെയാണ് സാധാരണ മാറുന്നത്?'), ('A', 'A', 'റൂട്ടും സമയവും ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിച്ചുറപ്പുകൂടുക.')],
 'എഴുതി വാടുക\nസമയം ചോദിക്കുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='സീസൺ സമയത്ത് യാത്രാ റൂട്ടും സമയവും മാറാറുണ്ട്. ബോട്ട് അനുസരിച്ച് വ്യത്യാസങ്ങൾ ഉണ്ടാകാം. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കാമോ?',
 cap_en='Season times can change routes and timings. Get everything in writing. Send this reel to a friend who is planning a trip.',
 cap_mg='Season samayathu yathra routum samayavum maararundu. Boat anusarichu vyathyasangal undakam. Send this reel to your friend.')

duo('snd049', 'festival_seeker', 'A', 'jetty', '3 കാര്യം: വള്ളംകളി യാത്ര', [('A', 'wide', 'അജ്മലേ, വള്ളംകളി ദിവസങ്ങളിൽ വലിയ തിരക്ക് ഉണ്ടാകാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, തീയതികൾ എപ്പോഴും ഒരേ പോലെയാണോ?'), ('A', 'A', 'ചില വർഷങ്ങളിൽ തീയതി മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ഔദ്യോഗിക അറിയിപ്പ് നോക്കുക.')],
 'തീയതി പരിശോധിക്കുക\nമുൻകൂട്ടി അറിയുക', topics.CTAS['season'][0], theme='new',
 cap_ml='വള്ളംകളി ദിവസങ്ങളിൽ തീയതി മാറാൻ സാധ്യതയുണ്ട്. ഔദ്യോഗിക വിവരങ്ങൾ നോക്കി മനസ്സിലാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Boat race dates can change in some years. Always check official announcements. Share this video with someone planning a visit.',
 cap_mg='Vallamkali divasangalil theeyathi maran sadhyathayundu. ഔദ്യോഗിക vivarangal nokki manasilakkuka. Share this with your friends.')

duo('snd050', 'summer_holiday', 'B', 'homestay', 'സമ്മർ സീസണിൽ എസി സമയം?', [('A', 'wide', 'ജോമോനേ, എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലാ ബോടിലും ഒരേ പോലെയാണോ?'), ('V', 'V', 'ടീനേ, അങ്ങനെയാണോ ആളുകൾ കരുതാറുള്ളത്?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'വിവരങ്ങൾ ചോദിക്കുക\nവ്യക്തത വരുത്തുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='സമ്മർ സീസണിൽ എസി സമയം ഓരോ ബോട്ട് അനുസരിച്ചും മാറും. കൃത്യമായ വിവരം വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC timings vary by boat. Always ask and get it in writing. Send this reel to someone who needs to know this.',
 cap_mg='Summer seasonil AC samayam oru boat anusarichum maarum. Kuthyaya vivaram WhatsAppil chodichu vanguka. Send this to your friend.')

duo('snd051', 'long_weekend', 'A', 'sunset', 'ലോങ് വീക്കൻഡിൽ തിരക്കാണോ?', [('A', 'wide', 'ലിജോ, അവധി ദിവസങ്ങളിൽ യാത്ര ചെയ്യാൻ എല്ലാവരും ആഗ്രഹിക്കാറുണ്ട്.'), ('V', 'V', 'രശ്മീ, ആ സമയത്ത് തിരക്ക് കൂടുമോ?'), ('A', 'A', 'റൂട്ടും സമയവും പലപ്പോഴും മാറിയേക്കാം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങുക.')],
 'തിരക്ക് അറിയുക\nയാത്ര സുരക്ഷിതമാക്കുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='ലോങ് വീക്കൻഡുകളിൽ തിരക്ക് കൂടുതലായിരിക്കാം. റൂട്ടും സമയവും മാറാറുണ്ടോ എന്ന് പരിശോധിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Long weekends can get very busy. Check for any changes in routes and timings. Send this reel to your travel partner.',
 cap_mg='Long weekendukalil thirakku kooduthalayirikkam. Routum samayavum mararundu enn parishodhikkuka. Send this to your friend.')

duo('snd052', 'monsoon_lover', 'B', 'balcony', 'മഴക്കാല യാത്രയിലെ പ്രധാന കാര്യം', [('A', 'wide', 'വിവേക്, മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ കാലാവസ്ഥ പ്രധാനമാണ്.'), ('V', 'V', 'അമ്മൂ, എങ്ങനെയാണ് ഇത് മനസ്സിലാക്കുന്നത്?'), ('A', 'A', 'ഐഎംഡി പ്രവചനം നോക്കുക.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് വിവരങ്ങൾ തേടുക.')],
 'കാലാവസ്ഥ നോക്കുക\nതയ്യാറെടുപ്പുകൾ നടത്തുക', topics.CTAS['season'][1], theme='new',
 cap_ml='മഴക്കാല യാത്രയ്ക്ക് മുൻപ് കാലാവസ്ഥ നിരീക്ഷിക്കുക. ഐഎംഡി വിവരങ്ങൾ നോക്കുന്നത് നല്ലതാണ്. ഈ റീൽ നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check weather details before a monsoon trip. Using IMD forecasts helps. Send this reel to your travel friend.',
 cap_mg='Mazhakkala yathraykku munpu kalavastha nireeshikkuka. IMD vivarangal nokkuvathu nallathaanu. Send this reel to your friend.')

