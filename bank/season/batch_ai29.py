# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd132', 'monsoon_lover', 'B', 'houseboat', 'മഴക്കാലത്ത് മഴ പെയ്യുമോ എന്ന്\nഎങ്ങനെ മുൻകൂട്ടി അറിയും?', [('A', 'wide', 'ബൈജൂ, മഴക്കാലത്ത് മഴ പെയ്യുമോ എന്ന പേടി.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെ മുൻകൂട്ടി അറിയാൻ പറ്റും?'), ('A', 'A', 'ഐഎംഡി പ്രവചനം നോക്കണമെന്ന് അറിയാമോ?'), ('V', 'wide', 'യാത്ര പോകും മുൻപ് കാലാവസ്ഥ നോക്കൂ.')],
 'കാലാവസ്ഥ അറിയാൻ\nഐഎംഡി നോക്കൂ', topics.CTAS['season'][1], theme='faq',
 cap_ml='മഴക്കാലത്ത് യാത്ര ചെയ്യുമ്പോൾ കാലാവസ്ഥ നോക്കാൻ മറക്കരുത്. ഐഎംഡി പ്രവചനം നോക്കി യാത്ര പ്ലാൻ ചെയ്യാം. മഴക്കാല യാത്രയെക്കുറിച്ച് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check IMD forecast before planning monsoon trips. Stay updated on weather changes always. Send this to a friend who loves the monsoon.',
 cap_mg='Mazhakkalathu yathra cheyumbol kalavastha nokkan marakkarut. IMD pravachanam nokki yathra plan cheyam. Send this to a friend who loves the monsoon.')

duo('snd133', 'winter_visitor', 'A', 'jetty', 'നൂറു അടിയിലേറെ നീളമുള്ള\nചുണ്ടൻ വള്ളങ്ങളെക്കുറിച്ച് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, ചുണ്ടൻ വള്ളങ്ങളുടെ നീളം എത്രയാണ്?'), ('V', 'V', 'ഫാത്തിമാ, അത് നൂറു അടിയിലേറെയാണോ?'), ('A', 'A', 'അതെ, വള്ളങ്ങളുടെ വലിപ്പം അതാണ്.'), ('V', 'wide', 'വള്ളംകളി കാണുമ്പോൾ ഇത് ശ്രദ്ധിക്കൂ.')],
 'ചുണ്ടൻ വള്ളങ്ങൾ\nനൂറു അടി നീളം', topics.CTAS['season'][0], theme='new',
 cap_ml='ചുണ്ടൻ വള്ളങ്ങളുടെ വലിപ്പവും പ്രത്യേകതകളും അറിയാമോ? വള്ളംകളി കാണുമ്പോൾ ഇക്കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Did you know about the length of snake boats? Notice these details during boat races. Share this interesting fact with others.',
 cap_mg='Chundan vallangalude valippavum prathyekathangalum arinjamo? Vallamkali kanumbol ikkaryangal shraddikoo. Share this interesting fact with others.')

duo('snd134', 'festival_seeker', 'B', 'canal', 'നെഹ്റു ട്രോഫി വള്ളംകളി തീയതി\nഎല്ലാ വർഷവും ഒരേ ദിവസമാണോ?', [('A', 'wide', 'സുനിലേ, വള്ളംകളി തീയതി മാറുമോ എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, ചില വർഷങ്ങളിൽ തീയതി മാറാറുണ്ടോ?'), ('A', 'A', 'ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് പതിവ്.'), ('V', 'wide', 'എന്നാൽ ചില വർഷങ്ങളിൽ തീയതി മാറും.')],
 'പ്രഖ്യാപിച്ച തീയതി\nഎപ്പോഴും പരിശോധിക്കൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി തീയതി ചില വർഷങ്ങളിൽ മാറാറുണ്ട്. യാത്ര പോകും മുൻപ് പ്രഖ്യാപിച്ച തീയതി പരിശോധിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Nehru Trophy boat race dates can change in some years. Always check the announced dates before planning. Send this to a friend who loves boat races.',
 cap_mg='Nehru Trophy vallamkali theeyathi chila varshangalil mararundu. Yathra pogum munpu prakhyapitha theeyathi parisodhikuka. Send this to a friend who loves boat races.')

duo('snt135', 'summer_holiday', 'B', 'sunset', '3 കാര്യം:\nതിരക്കുള്ള സീസൺ യാത്ര', [('A', 'wide', 'ലിജോ, സീസൺ ദിവസങ്ങളിൽ യാത്ര ചെയ്യാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'രശ്മീ, എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ചറിയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'എല്ലാ വിവരവും\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് യാത്ര ചെയ്യുമ്പോൾ ചില പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കുക. ഈ വിവരം എല്ലാവർക്കും അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three things in mind during season trips. Always get routes and timings in writing on WhatsApp. Send this to a friend planning a trip.',
 cap_mg='Season samayathu yathra cheyumbol chila pradhana karyangal shraddikanam. Routeum samayum WhatsAppil chodichu urappakuka. Send this to a friend planning a trip.')

duo('snd136', 'long_weekend', 'B', 'homestay', 'ഓണം സീസണിൽ യാത്രാ സമയം\nമാറാൻ സാധ്യതയുണ്ടോ?', [('A', 'wide', 'ജോമോനേ, ഓണം ദിവസങ്ങളിൽ തിരക്ക് കൂടുമോ?'), ('V', 'V', 'ടീനേ, യാത്രാ സമയങ്ങളും റൂട്ടും മാറുമോ?'), ('A', 'A', 'തിരക്കുള്ള ദിവസങ്ങളിൽ മാറ്റങ്ങൾ വരാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് ഇതെല്ലാം ചോദിക്കുക.')],
 'മാറ്റങ്ങൾ മുൻകൂട്ടി\nചോദിച്ചറിയുക', topics.CTAS['season'][1], theme='faq',
 cap_ml='ഓണം പോലുള്ള വിശേഷ ദിവസങ്ങളിൽ യാത്രാ സമയങ്ങളും റൂട്ടും മാറാൻ സാധ്യതയുണ്ട്. യാത്രയ്ക്ക് മുൻപ് ഇക്കാര്യങ്ങൾ ചോദിച്ചറിയുക. ഈ വിവരം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='Timings and routes can change during Onam season. Always ask about these details before your trip. Send this to a friend traveling soon.',
 cap_mg='Onam polulla vishesha divasangalil yathra samayangalum routeum maran sadhyathayundu. Yathraykku munpu ikkaryangal chodichariyuka. Send this to a friend traveling soon.')

duo('snd137', 'monsoon_lover', 'A', 'balcony', 'ആഗസ്റ്റ് മാസത്തിലെ നെഹ്റു ട്രോഫി\nഎപ്പോഴാണ് നടക്കാറുള്ളത്?', [('A', 'wide', 'വിവേക്, ആഗസ്റ്റിൽ എപ്പോഴാണ് വള്ളംകളി?'), ('V', 'V', 'അമ്മൂ, കൃത്യമായ തീയതി അറിയാമോ?'), ('A', 'A', 'ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് പതിവ്.'), ('V', 'wide', 'എങ്കിലും ഔദ്യോഗിക തീയതി നോക്കണം.')],
 'ഔദ്യോഗിക തീയതി\nഎപ്പോഴും നോക്കുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ആഗസ്റ്റ് രണ്ടാം ശനിയാഴ്ചയാണ് നെഹ്റു ട്രോഫി വള്ളംകളി സാധാരണ നടക്കാറുള്ളത്. ഔദ്യോഗിക പ്രഖ്യാപനം എപ്പോഴും പരിശോധിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Nehru Trophy is usually held on the second Saturday of August. Always check the official announcement. Send this to a friend who loves boat races.',
 cap_mg='August randam saniyayathanu Nehru Trophy vallamkali sadharana nadakarullathu. ഔദ്യോഗിക prakhyapanam eppozhum parisodhikuka. Send this to a friend who loves boat races.')
