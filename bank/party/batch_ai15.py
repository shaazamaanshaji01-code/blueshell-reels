# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd067', 'anniversary', 'A', 'veranda', 'ആനിവേഴ്സറി കേക്ക്,\nഎവിടെ വെക്കും?', [('A', 'wide', 'ബാലാ, കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ് ഉണ്ടോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലും ഉണ്ടാകുമോ?'), ('A', 'A', 'മുൻകൂട്ടി ചോദിച്ചറിയണം.'), ('V', 'wide', 'വിവരങ്ങൾ എഴുതി വാങ്ങുക.')],
 'കേക്ക് സൂക്ഷിക്കാൻ,\nശ്രദ്ധ വേണം.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. വാട്സാപ്പിൽ മറുപടി വാങ്ങി ഉറപ്പാക്കുക. സുരക്ഷിതമായ ആഘോഷങ്ങൾ.',
 cap_en='Ask in advance if there is a fridge to store the anniversary cake. Get confirmation on WhatsApp. Have a safe celebration.',
 cap_mg='ആനിവേഴ്സറി കേക്ക് വെക്കാൻ ഫ്രിഡ്ജ് ഉണ്ടോ എന്ന് ചോദിക്കുക. വാട്സാപ്പിൽ ഉറപ്പാക്കുക. സന്തോഷത്തോടെ ആഘോഷിക്കൂ.')

duo('ptd069', 'baby_shower', 'A', 'homestay', 'വളകാപ്പ് ചടങ്ങ്,\nആളുകൾ എത്രയാകാം?', [('A', 'wide', 'ജോമോനേ, എത്ര പേർക്ക് വരാം?'), ('V', 'V', 'ടീനേ, ബോട്ടിലെ അംഗപരിധി അറിയാമോ?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'അംഗസംഖ്യ,\nമുൻകൂട്ടി പറയുക.', topics.CTAS['party'][0], theme='crm',
 cap_ml='വളകാപ്പ് ചടങ്ങുകൾക്കായി ബോട്ടിൽ എത്ര പേർക്ക് കയറാം എന്ന് ചോദിക്കുക. അംഗപരിധി ഓരോ ബോട്ടിനും മാറും. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Ask how many people can board the boat for the ceremony. Guest limits vary by boat. Get it in writing on WhatsApp.',
 cap_mg='വളകാപ്പ് ചടങ്ങിന് എത്ര പേർക്ക് കയറാം എന്ന് ചോദിക്കുക. അംഗപരിധി ഓരോ ബോട്ടിനും മാറും. വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')

duo('ptd070', 'reunion', 'B', 'canal', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ,\nറൂട്ട് എങ്ങനെ?', [('A', 'wide', 'സുനിലേ, റൂട്ട് എപ്പോഴും ഒരേപോലെയാണോ?'), ('V', 'V', 'പ്രിയേ, സ്ഥലങ്ങൾ മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'യാത്രാ റൂട്ട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി വാങ്ങി ഉറപ്പാക്കുക.')],
 'റൂട്ട് മാറാം,\nചോദിച്ചറിയുക.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഒത്തുകൂടൽ യാത്രയുടെ റൂട്ട് ഓരോ ദിവസവും മാറാം. കൃത്യമായ റൂട്ട് ഓപ്പറേറ്ററോട് ചോദിക്കുക. വാട്സാപ്പിൽ മറുപടി വാങ്ങി സൂക്ഷിക്കുക.',
 cap_en='The route for a reunion trip can vary. Ask the operator for the exact route. Keep the confirmation on WhatsApp.',
 cap_mg='ഒത്തുകൂടൽ യാത്രയുടെ റൂട്ട് മാറാം. കൃത്യമായ റൂട്ട് ചോദിച്ചു മനസിലാക്കുക. വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')

duo('ptt071', 'birthday', 'B', 'hotellobby', '3 കാര്യം:\nബർത്ത്ഡേ ആഘോഷം', [('A', 'wide', 'ജെയ്സൺ, ഡെക്കറേഷൻ ആരാണ് ചെയ്യുന്നത്?'), ('V', 'V', 'നീതൂ, കേക്കിന് ഫ്രിഡ്ജ് ഉണ്ടോ?'), ('A', 'A', 'സമയം എങ്ങനെ ക്രമീകരിക്കും?'), ('V', 'wide', 'എല്ലാം ചോദിച്ചു ഉറപ്പാക്കുക.')],
 'മൂന്ന് കാര്യങ്ങൾ,\nശ്രദ്ധിക്കുക.', topics.CTAS['party'][0], theme='tip',
 cap_ml='ബർത്ത്ഡേ ആഘോഷം പ്ലാൻ ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഡെക്കറേഷൻ, കേക്ക് സൂക്ഷിക്കാൻ ഫ്രിഡ്ജ്, സമയം എന്നിവ ചോദിക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.',
 cap_en='Keep three things in mind when planning a birthday celebration. Ask about decoration, fridge for the cake, and timing. Get it in writing on WhatsApp.',
 cap_mg='ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. ഡെക്കറേഷൻ, ഫ്രിഡ്ജ്, സമയം എന്നിവ ചോദിക്കുക. വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')

