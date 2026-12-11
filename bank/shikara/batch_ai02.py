# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd007', 'budget_visitor', 'B', 'homestay', 'യാത്ര ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട\nചില കാര്യങ്ങൾ.', [('A', 'wide', 'ജോമോനേ, എത്ര നേരം യാത്ര കിട്ടുമെന്ന് അറിയാമോ?'), ('V', 'V', 'ടീനേ, ബോട്ട് മാറാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'ഓരോ ദിവസവും ഇത് വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.')],
 'എഴുതി വാങ്ങി സൂക്ഷിക്കുക\nസുരക്ഷിതമായി യാത്ര ചെയ്യുക', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='യാത്രാ വേളകളിൽ ഓരോ ദിവസവും വ്യവസ്ഥകൾ മാറാം. കൃത്യമായ വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കി വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എന്തിനാണ് പ്രധാനം? നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Conditions and durations can vary depending on the day. Always get the agreed details in writing via WhatsApp to avoid confusion. When is your next getaway planned?',
 cap_mg='Yatra velakalil varshangalaayi karyangal maram. Kruthyamaaya vivarangal chodichu manassilakki whatsappil ezhuthi vanguk.')

duo('skd008', 'sunset_seeker', 'B', 'sunset', 'ഏത് സമയത്താണ് കായലിൽ\nപോകേണ്ടത്?', [('A', 'wide', 'ലിജോ, വെയിൽ ഉള്ളപ്പോൾ പോകാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'രശ്മീ, ഏത് സമയമാണ് നല്ലത്?'), ('A', 'A', 'രാവിലെയും വൈകിട്ടുമാണ് നല്ല സമയം.'), ('V', 'wide', 'മികച്ച സമയം തിരഞ്ഞെടുക്കുക.')],
 'മികച്ച സമയം തിരഞ്ഞെടുക്കുക\nസൂര്യോദയവും ആസ്വദിക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='കായൽ യാത്രയ്ക്ക് ഏറ്റവും അനുയോജ്യമായ സമയം ഏതാണെന്ന് പലർക്കും സംശയമുണ്ട്. രാവിലെയും വൈകുന്നേരവുമാണ് സാധാരണയായി കൂടുതൽ ആളുകൾ തിരഞ്ഞെടുക്കുന്നത്. നിങ്ങളുടെ ഇഷ്ട സമയം ഏതാണ്?',
 cap_en='Choosing the right time of day makes a huge difference in your backwater experience. Mornings and evenings are usually preferred. Which time do you like most?',
 cap_mg='Kayal yatrakku ettavum anuyojyamaaya samayam ethennu palarkkum samshayamundu. Ravileyum vaikunneravuman nalla samayam.')

duo('skt009', 'elders_short', 'A', 'railway', '3 കാര്യം: ചെറിയ ബോട്ട്\nയാത്ര ചെയ്യുമ്പോൾ.', [('A', 'wide', 'ദിനേശേ, മുതിർന്നവർ കൂടെയുണ്ടോ?'), ('V', 'V', 'ഷീബേ, ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് അറിയാമോ?'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും ഉണ്ടോ?'), ('V', 'wide', 'ഇതെല്ലാം മുൻപ് ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സുരക്ഷ ഉറപ്പാക്കുക\nസന്തോഷത്തോടെ യാത്ര ചെയ്യുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='പ്രായമായവരുമായി ചെറിയ ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ. ബോർഡിങ് പോയിന്റും ലൈഫ് ജാക്കറ്റും ഉറപ്പാക്കുക. ഈ നുറുങ്ങുകൾ സഹായകരമായോ?',
 cap_en='Three essential things to check when planning a small boat trip with elders. Ensure proper boarding points and safety gear. Did you find these tips helpful?',
 cap_mg='Prayamullavarumayi cheriya bot yatra cheyyumbol arinjirikkenda pradhanapetta moonu karyangal. Boarding pointum life jacketum urappakkuka.')

duo('skd011', 'day_trip', 'B', 'balcony', 'നിങ്ങളുടെ കൂട്ടുകാർക്ക്\nഇത് അയച്ചു കൊടുക്കൂ.', [('A', 'wide', 'വിവേക്, ചെറിയ ബോട്ട് യാത്ര പോകാൻ പ്ലാൻ ഉണ്ടോ?'), ('V', 'V', 'അമ്മൂ, എവിടെ നിന്നാണ് തുടങ്ങേണ്ടത്?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് മുൻപ് ചോദിക്കണം.'), ('V', 'wide', 'യാത്ര സുരക്ഷിതമായി ആസ്വദിക്കാം.')],
 'സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='അടുത്തതായി ഒരു ചെറിയ ബോട്ട് യാത്ര പോകാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വിവരം ഉടൻ അയച്ചു കൊടുക്കൂ. ബോർഡിങ് പോയിന്റ് എവിടെയാണെന്ന് മുൻകൂട്ടി ചോദിക്കാൻ മറക്കരുത്.',
 cap_en='Send this directly to your friend who is planning a small boat trip soon. Never forget to confirm the boarding point in advance. Tag your travel buddy below.',
 cap_mg='Aduthayi oru cheriya bot yatra pokan thayarെടുkkunna ningalude suhruthinu ee vivaram udan ayachu kodukku. Boarding point evideyanenn munkootti chodikkuka.')

