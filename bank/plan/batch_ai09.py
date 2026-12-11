# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld042', 'train_arrival', 'B', 'railway', 'ട്രെയിൻ സമയം തെറ്റിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ദിനേശേ, ആലപ്പുഴ റെയിൽവേ സ്റ്റേഷനിൽ എത്തുമ്പോൾ'), ('V', 'V', 'ഷീബേ, ട്രെയിൻ വൈകിയാൽ ബോട്ടിൽ കയറാൻ പറ്റുമോ?'), ('A', 'A', 'സമയം വ്യത്യാസപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക.', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ആലപ്പുഴ സ്റ്റേഷനിൽ ട്രെയിൻ എത്തിച്ചേരുന്ന സമയം മാറാം. ബോട്ട് യാത്രയ്ക്കുള്ള വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക. ഈ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Train arrival at Alappuzha station can vary. Always get your boat details in writing on WhatsApp. Send this to a friend planning a trip.',
 cap_mg='Alappuzha stationil train ethumbol samayam maram. Boat yathrakkulla vivarangal whatsappil chodichurappikkuka. ee trip plan cheyyunna koottukaranu ayachukodukku.')

duo('plt046', 'airport_arrival', 'A', 'houseboat', '3 കാര്യം: യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ', [('A', 'wide', 'ബൈജൂ, എയർപോർട്ട് വഴി ആലപ്പുഴയിലേക്ക് വരുമ്പോൾ'), ('V', 'V', 'ലക്ഷ്മീ, ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ എന്തൊക്കെ?'), ('A', 'A', 'റൂട്ടും എസി സമയവും ഓരോ ബോട്ട് അനുസരിച്ചാണ്.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും കൃത്യമായി ചോദിച്ചറിയുക.')],
 'കൃത്യമായി\nചോദിച്ചറിയുക.', topics.CTAS['plan'][0], theme='tip',
 cap_ml='എയർപോർട്ട് വഴി ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. റൂട്ടും എസി സമയവും ചോദിച്ചറിയുക. ഈ യാത്ര ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to keep in mind when planning your Alappuzha trip via airport. Always check route and AC hours. Send this to a friend travelling soon.',
 cap_mg='Airport vazhi Alappuzha yathra plan cheyyumbol 3 karyam sradhikkuka. Route-um AC samayam chodichariyuka. ee yathra cheyyunna koottukaranu ayachukodukku.')

