# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd066', 'summer_holiday', 'B', 'canal', 'സമ്മർ സീസണിൽ തിരക്ക് കൂടുമോ?', [('A', 'wide', 'സുനിലേ, അവധി ദിവസങ്ങളിൽ നല്ല തിരക്ക് ഉണ്ടാകാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി വെയ്ക്കുക.'), ('V', 'wide', 'വാട്സാപ്പ് വഴി വിവരങ്ങൾ ചോദിക്കുക.')],
 'മുൻകൂട്ടി ചോദിക്കുക\nഎഴുതി വാങ്ങി വെയ്ക്കുക', topics.CTAS['season'][0], theme='crm',
 cap_ml='സമ്മർ സീസണിൽ യാത്രാ തിരക്ക് കൂടുതലായിരിക്കും. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി വെയ്ക്കുക. ഈ വീഡിയോ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Summer season gets busy. Always get details in writing on WhatsApp. Send this to your friend who needs it.',
 cap_mg='Summer seasonil yatra thirakkam kooduthalayirikkum. Ella karyangalum WhatsAppil ezhuthi vangi veyyuka. Send this to your friend.')

duo('snd067', 'long_weekend', 'A', 'balcony', 'ലോങ് വീക്കൻഡിൽ റൂട്ട് മാറുമോ?', [('A', 'wide', 'വിവേക്, അവധി ദിവസങ്ങളിൽ തിരക്ക് കാരണം മാറ്റങ്ങൾ വരാം.'), ('V', 'V', 'അമ്മൂ, റൂട്ടും സമയവും മാറ്റാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിച്ചുറപ്പിക്കുക.'), ('V', 'wide', 'വ്യക്തമായ വിവരം വാട്സാപ്പിൽ വാങ്ങുക.')],
 'മാറ്റങ്ങൾ ശ്രദ്ധിക്കുക\nചോദിച്ച് മനസ്സിലാക്കുക', topics.CTAS['season'][0], theme='faq',
 cap_ml='ലോങ് വീക്കൻഡ് സമയത്ത് റൂട്ടിലും സമയത്തിലും മാറ്റങ്ങൾ വരാം. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചുറപ്പിക്കുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Long weekends can bring changes to routes and timings. Always check before you go. Send this to your friend.',
 cap_mg='Long weekend samayathu routilum samayathilum mattangal varam. Yatrakku munpu thanne ithu chodichurappikkuka. Send this to your friend.')
