# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd243', 'summer_holiday', 'A', 'home', 'ഗൾഫ് സ്കൂൾ അവധിക്ക് \nനാട്ടിൽ വരുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അരുണേ, കുട്ടികളുടെ സ്കൂൾ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ ഹൗസ്ബോട്ട് പോകണം.'), ('V', 'V', 'സ്നേഹേ, ഏപ്രിൽ മെയ് മാസങ്ങളിൽ നല്ല ചൂടായിരിക്കും, എസി ആവശ്യമായി വരും.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും മുഴുവൻ സമയവും എസി വർക്ക് ചെയ്യുമോ?'), ('V', 'wide', 'ഇല്ല, മിക്ക ബോട്ടുകളിലും എസി പ്രവർത്തിക്കുന്നതിന് കൃത്യമായ സമയമുണ്ട്.'), ('V', 'V', 'കുട്ടികൾ ഉള്ളതുകൊണ്ട് ലൈഫ് ജാക്കറ്റുകളുടെ ലഭ്യതയും ചോദിച്ചു ഉറപ്പാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, എസി സമയവും സുരക്ഷയും വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'ഫാമിലി യാത്രകളിൽ \nസുരക്ഷയും സൗകര്യവും പ്രധാനം', topics.CTAS['season'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്നും അവധിക്ക് എത്തുന്നവർ ഹൗസ്ബോട്ടിലെ എസി സമയത്തെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം. കുട്ടികളുടെ സുരക്ഷയും ഉറപ്പാക്കൂ. സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en="Families coming from Gulf for holidays should check AC timings in houseboats. Ensure kids' safety too. Ask your doubts.",
 cap_mg='Gulf-il ninnu varunnavar houseboat AC timings chodichu ariyanam. Kuttikalude safety-um urappakkuka. Ask your doubts.')

