# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd139', 'kids_small', 'B', 'houseboat', 'കുട്ടികൾക്ക് ബോട്ടിൽ സുരക്ഷിതമാണോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് ലൈഫ് ജാക്കറ്റ് വേണം. വയ്ക്കുന്നത് മാത്രം പോരാ.'), ('V', 'V', 'ലക്ഷ്മീ, അതെ, അവർക്ക് അനുയോജ്യമായ സൈസ് എടുക്കണം.'), ('A', 'A', 'എഡ്ജ്, മുകളിലത്തെ ഡെക്ക് ഇടങ്ങളിൽ ആളുകൾ നോക്കി നിൽക്കണം.'), ('V', 'wide', 'കുട്ടികൾക്കായി സൈസ് ചോദിക്കൂ, വാട്സാപ്പിൽ ഉറപ്പിക്കൂ.')],
 'കുട്ടികൾക്കായി സൈസ്\nചോദിക്കൂ, ഉറപ്പിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിലെ ഹൗസ്ബോട്ടിൽ കുട്ടികളെ കൊണ്ടുപോകുമ്പോൾ ലൈഫ് ജാക്കറ്റ് പ്രധാനമാണ്. അവർക്ക് അനുയോജ്യമായ സൈസ് ഉണ്ടോ എന്ന് മുമ്പ് ചോദിക്കുക. കുട്ടികൾക്ക് ഏറ്റവും സുരക്ഷിതമായ ഡെക്ക് ഏതാണ്?',
 cap_en='Safety for kids on Alappuzha houseboats starts with the right life jacket size. Always ask if child-sized jackets are available before you go. Which deck do you think is safest for kids?',
 cap_mg='Alappuzha houseboat trip-il kids-ku safe aano? Right size life jacket edukkalam. Munpu child size unda oru chodikkanam. Kids-ku safe a deck ethan?')

duo('fmd142', 'first_family_trip', 'A', 'sunset', 'ആദ്യമായി യാത്ര? സമയം മാറുമോ?', [('A', 'wide', 'ലിജോ, ക്രൂസിംഗ് സമയം, എസി സമയം ബോട്ടിനനുസരിച്ച് മാറും.'), ('V', 'V', 'രശ്മീ, അതെ, ചോദിക്കാൻ മടിക്കരുത്.'), ('A', 'A', 'ചെക്ക്-ഇൻ, ചെക്ക്-ഔട്ട് സമയം വാട്സാപ്പിൽ ഉറപ്പിക്കൂ.'), ('V', 'wide', 'സമയം മാറിയാൽ ബുദ്ധിമുട്ടില്ല, എഴുതിയിട്ടുണ്ട്.')],
 'സമയം\nവാട്സാപ്പിൽ ഉറപ്പിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആദ്യമായുള്ള ഹൗസ്ബോട്ട് യാത്രയിൽ സമയങ്ങൾ മാറാറുണ്ട്. ക്രൂസിംഗ്, എസി സമയം ചോദിച്ചറിയാം. ചെക്ക്-ഇൻ, ചെക്ക്-ഔട്ട് വാട്സാപ്പിൽ ഉറപ്പിക്കുക. നിങ്ങൾക്കും സമയം ഉറപ്പിക്കേണ്ടേ?',
 cap_en='Cruising and AC hours can change on your first houseboat trip. Ask about the schedule. Get check-in and check-out times in writing on WhatsApp. Should you confirm your time too?',
 cap_mg='Adhyama first houseboat trip-il time maaram. Cruising, AC time chodikkanam. Check-in, check-out time WhatsApp-il urappikkuk. Unnukkum time urappi kanam?')
