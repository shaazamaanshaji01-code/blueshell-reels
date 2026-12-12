# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd062', 'proposal', 'A', 'canal', 'പ്രൊപ്പോസ് ചെയ്യാൻ ബോട്ടിൽ പറ്റുമോ?', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ.'), ('V', 'V', 'പ്രിയേ, ടൈമിംഗ് ഒക്കെ എങ്ങനെ സെറ്റ് ചെയ്യും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് സർപ്രൈസ് ടൈമിംഗ് ചോദിക്കാം.'), ('V', 'wide', 'സുരക്ഷിതമായി ഡെക്കിലൂടെ നടക്കുക.')],
 'ടൈമിംഗ് നോക്കുക\nസുരക്ഷിതമായിരിക്കുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ബോട്ടിൽ വെച്ച് പ്രൊപ്പോസ് ചെയ്യുമ്പോൾ സർപ്രൈസ് ടൈമിംഗ് വളരെ പ്രധാനമാണ്. ഓപ്പറേറ്ററോട് ചോദിച്ച് മനസ്സിലാക്കുക. ഈ യാത്ര ആഗ്രഹിക്കുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Timing is key when planning a proposal on a houseboat. Check with your operator. Share this with someone special.',
 cap_mg='Bottil vech propose cheyyumbol timing mukhyamanu. Operatorod chodhich manassilakkuka.')

duo('ptt063', 'reunion', 'A', 'jetty', '3 കാര്യം: ഒത്തുകൂടൽ യാത്ര.', [('A', 'wide', 'അജ്മലേ, കൂട്ടുകാർ ഒത്തുകൂടാൻ ബോട്ട് നോക്കുന്നു.'), ('V', 'V', 'ഫാത്തിമാ, ആളുകളുടെ എണ്ണം പ്രശ്നമാകുമോ?'), ('A', 'A', 'അംഗങ്ങളുടെ ലിമിറ്റ് ബോട്ട് നോക്കി മാറ്റം.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങുക.')],
 'ലിമിറ്റ് നോക്കുക\nവാട്സാപ്പ് ഉപയോഗിക്കുക', topics.CTAS['party'][0], theme='tip',
 cap_ml='കൂട്ടുകാരുമായി ഒത്തുകൂടൽ യാത്ര പോകുമ്പോൾ അംഗങ്ങളുടെ എണ്ണവും മറ്റ് കാര്യങ്ങളും ചോദിച്ചറിയണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these 3 things in mind for a reunion trip. Check guest limits and get details on WhatsApp. Share with friends.',
 cap_mg='Koottukarumayi othukkudal yatra pokumbol angangalude ennam chodhichariyanam.')

duo('ptd064', 'birthday', 'A', 'balcony', 'ബർത്ത്ഡേ കേക്ക് ഫ്രിഡ്ജിൽ വെക്കാമോ?', [('A', 'wide', 'വിവേക്, ബോട്ടിൽ കേക്ക് കൊണ്ടുവരുമ്പോൾ ഉള്ള സംശയം.'), ('V', 'V', 'അമ്മൂ, ഫ്രിഡ്ജ് സൗകര്യം എല്ലാ ബോട്ടിലും ഉണ്ടോ?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് ഫ്രിഡ്ജ് മാറും.'), ('V', 'wide', 'ചോദിച്ച് മനസ്സിലാക്കി വാട്സാപ്പിൽ ഇടുക.')],
 'ഫ്രിഡ്ജ് ചോദിക്കുക\nഉറപ്പ് വരുത്തുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബോട്ടിൽ കേക്ക് കൊണ്ടുപോകുന്നവർ ഫ്രിഡ്ജ് സൗകര്യത്തെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം. എല്ലാ ബോട്ടിലും ഒരേ പോലെ ആകണമെന്നില്ല. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Ask about fridge availability for birthday cakes beforehand. It varies by boat. Leave your thoughts below.',
 cap_mg='Bottil cake kondupokunnavar fridge soukaryathekkurichu chodhikkണം.')

duo('ptd065', 'anniversary', 'B', 'hotellobby', 'ആനിവേഴ്സറി സർപ്രൈസ് ടൈമിംഗ് തെറ്റിയാൽ?', [('A', 'wide', 'ജെയ്സൺ, ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'നീതൂ, സമയം തെറ്റിയാൽ മൂഡ് പോകില്ലേ?'), ('A', 'A', 'റൂട്ട് സമയം ഓപ്പറേറ്ററോട് ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സമയം ചോദിക്കുക\nസൂക്ഷ്മതയോടെ ഇരിക്കുക', topics.CTAS['party'][0], theme='new',
 cap_ml='ആനിവേഴ്സറി സർപ്രൈസ് ടൈമിംഗ് വളരെ പ്രധാനമാണ്. ബോട്ട് യാത്രയിലെ സമയക്രമം മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക. ഈ റീൽ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Timing is everything for an anniversary surprise. Check the cruise hours in advance. Send this to your partner.',
 cap_mg='Anniversary surprise timing mukhyamanu. Cruise hours munkootti chodhich manassilakkuka.')

