# school: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd106', 'college_rep', 'B', 'office', 'Students-ne deck-il engane nokkanam?', [('A', 'wide', 'രാഹുലേ, കോളേജ് ട്രിപ്പിൽ ഡെക്കിൽ കുട്ടികളെ നോക്കാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'നേഹേ, അതെ, എല്ലാവരും ഒരേസമയം മുകളിൽ നിൽക്കാറുണ്ട്.'), ('A', 'A', 'ടീച്ചേഴ്സ് അല്ലെങ്കിൽ സംഘാടകർ ഒപ്പം ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'നിയന്ത്രണം വിടാതെ ശ്രദ്ധയോടെ നടക്കുക.')],
 'ശ്രദ്ധ വേണം\nയാത്ര സേഫ് ആക്കാം', topics.CTAS['school'][0], theme='crm',
 cap_ml='കോളേജ് ട്രിപ്പുകളിൽ ഡെക്കിലെ തിരക്ക് നിയന്ത്രിക്കുക പ്രധാനം. കുട്ടികളുടെ സുരക്ഷ ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കുക. സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Managing students on the deck during college trips is important. Keep an eye on everyone. Send this to your travel group.',
 cap_mg='College trip-il deck-il kuttikale engane supervise cheyyanam? Ithu shradhikkuka. ee reel friend-nu ayachukodukku.')

duo('scd107', 'pta_planner', 'A', 'office', '3 കാര്യം: പിടിഎ ട്രിപ്പ് പ്ലാൻ', [('A', 'wide', 'രാഹുലേ, പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹേ, എണ്ണം, സുരക്ഷ, ബോർഡിങ് പോയിന്റ് എന്നിവ പ്രധാനമാണ്.'), ('A', 'A', 'എല്ലാം കൃത്യമായി വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ഏകോപനം കൃത്യമായാൽ യാത്ര സുഖകരമാകും.')],
 'കൃത്യമായ പ്ലാനിങ്\nവിജയകരമായ യാത്ര', topics.CTAS['school'][0], theme='new',
 cap_ml='പിടിഎ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ പ്രധാന വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക. വിവരങ്ങൾ അറിയാൻ ഈ റീൽ സഹായിക്കും.',
 cap_en='Keep all details in writing on WhatsApp when planning a PTA trip. Share this helpful information.',
 cap_mg='PTA trip plan cheyumbol details WhatsApp-il get cheyyuka. Ithu ellarkkum upayogappadum.')

duo('scd110', 'college_rep', 'B', 'balcony', 'കോളേജ് ട്രിപ്പിൽ ഇത് അറിയണം', [('A', 'wide', 'വിവേക്, കോളേജ് ട്രിപ്പ് ബുക്ക് ചെയ്യുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, എസിയും ക്രൂസിങ് സമയവും ഓരോ ബോട്ടിനും വ്യത്യാസമാണ്.'), ('A', 'A', 'എല്ലാം എഴുതി വാങ്ങി ഉറപ്പാക്കുക.'), ('V', 'wide', 'വ്യക്തത ഉണ്ടായാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'എഴുതി വാങ്ങുക\nവിശ്വാസത്തോടെ യാത്ര ചെയ്യാം', topics.CTAS['school'][0], theme='new',
 cap_ml='കോളേജ് ട്രിപ്പുകൾക്കായി ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ കാര്യങ്ങൾ എഴുതി വാങ്ങി സൂക്ഷിക്കുക. യാത്ര ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Get all trip details in writing when booking for a college trip. Send this reel to your college friend who is planning a trip.',
 cap_mg='College trip book cheyumbol ella details-um written aayittu edukkuka. Trip plan cheyyunna koottukaranu ee reel ayachukodukku.')

