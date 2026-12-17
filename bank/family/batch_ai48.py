# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd211', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ\nസുരക്ഷിതമായി പോകാൻ പറ്റുമോ?', [('A', 'wide', 'ബൈജൂ, അല്ലേപ്പിയിൽ കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ പേടിയുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, പേടി വേണ്ട, പക്ഷെ കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'A', 'ചെറിയ കുട്ടികൾക്കുള്ള സൈസ് അവിടെ കിട്ടുമോ?'), ('V', 'wide', 'എല്ലാ ബോട്ടിലും കാണില്ല, അതുകൊണ്ട് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ചോദിക്കണം.'), ('V', 'V', 'പിന്നെ മുകളിലത്തെ ഡെക്കിലും വശങ്ങളിലും കുട്ടികളെ തനിച്ച് വിടരുത്.'), ('A', 'wide', 'ശരിയാണ്, വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് കൺഫേം ചെയ്യാം.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്ക്\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='അല്ലേപ്പി ഹൗസ്ബോട്ട് യാത്രയിൽ കുട്ടികളുടെ സുരക്ഷയ്ക്ക് മുൻഗണന നൽകാം. കുട്ടികൾക്കുള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കാൻ ബുക്കിംഗിന് മുൻപ് ചോദിക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കാമോ?',
 cap_en='Keep kids safe on Alleppey houseboat trips. Always ask for child-sized life jackets and ensure adult supervision. What are your concerns about traveling with kids?',
 cap_mg='Alleppey houseboat yathrayil kuttikalude safety urappakkuka. Child sized life jackets undennu chodhichu manassilakkuka. Ningalude doubts comment cheyyumo?')

duo('fmd212', 'elders_trip', 'A', 'jetty', 'പ്രായമായവർക്ക് ജെട്ടിയിൽ നിന്ന്\nബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'അജ്മലേ, വീട്ടിലെ പ്രായമായവരെ കൂട്ടി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് ശ്രദ്ധിച്ചാൽ മതിയാകും.'), ('A', 'A', 'അവർക്ക് കയറാൻ ആരെങ്കിലും സഹായിക്കുമോ?'), ('V', 'wide', 'കയറാൻ എളുപ്പമുള്ള വഴിയുണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കണം.'), ('V', 'V', 'ബാത്ത്റൂം ആക്സസും ബെഡ്റൂം സൗകര്യവും അവർക്ക് അനുയോജ്യമാണോ എന്നും നോക്കാം.'), ('A', 'wide', 'അത് ശരിയാണ്, ഇക്കാര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കാം.')],
 'പ്രായമായവരുടെ യാത്ര\nകൂടുതൽ സുഖകരമാക്കാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='അല്ലേപ്പി ഹൗസ്ബോട്ട് യാത്ര പ്രായമായവർക്കും ആസ്വദിക്കാം. ബോർഡിംഗ് സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുന്നത് യാത്ര എളുപ്പമാക്കും. നിങ്ങൾ വീട്ടിലെ മുതിർന്നവരെയും കൂട്ടി വരുന്നുണ്ടോ?',
 cap_en='Make Alleppey houseboat trips easy for elders. Ask about boarding facilities and room access in writing before you arrive. Planning a trip with parents?',
 cap_mg='Elders-umayi Alleppey houseboat yathra plan cheyyunno? Boarding facilities-ne patti munkootti chodhichu urappakkuka. Ningal family aayi varunundo?')
