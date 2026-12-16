# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd200', 'elders_trip', 'A', 'jetty', 'പ്രായമായവർക്ക് ബോട്ടിന്റെ ഗ്യാപ്\nകടക്കാൻ ബുദ്ധിമുട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിയെയും കൂട്ടി ഹൗസ്ബോട്ടിൽ വരണം എന്നുണ്ട്, കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് പ്രായമായവർക്ക് ചിലപ്പോൾ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'അവർക്ക് സഹായം കിട്ടുമോ?'), ('V', 'wide', 'ബോർഡിംഗ് എളുപ്പമാക്കാൻ റാംപ് സൗകര്യമുള്ള ബോട്ടുകൾ ചോദിച്ചു നോക്കണം.'), ('V', 'V', 'ബാത്ത്റൂമും ബെഡ്റൂമും അവർക്ക് ഉപയോഗിക്കാൻ എളുപ്പമാണോ എന്നും വാട്സാപ്പിൽ ചോദിക്കൂ.'), ('A', 'wide', 'ശരിയാണ്, എളുപ്പത്തിൽ കയറാൻ പറ്റുന്ന ബോട്ട് തന്നെ നോക്കാം.')],
 'പ്രായമായവർക്ക് യാത്ര\nഎളുപ്പമാക്കാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ പ്രായമായവർക്ക് കയറാൻ ബുദ്ധിമുട്ടുണ്ടാകുമോ? ബോർഡിംഗ് സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും ഉപകാരപ്പെടും.',
 cap_en='Is it difficult for elders to board a houseboat? Check for boarding assistance and ramp facilities. Please share this with your family.',
 cap_mg='Ammaachikkum appachanum boarding easy aano? Boarding facility-ye patti munnkootty chodikkoo. Share this with your friends.')

duo('fmd202', 'first_family_trip', 'B', 'balcony', 'ഡേ ക്രൂയിസ് മതിയോ\nഅതോ രാത്രി താമസിക്കണോ?', [('A', 'wide', 'വിവേക്, കുടുംബത്തോടൊപ്പം അലപ്പുഴയിൽ ഡേ ക്രൂയിസ് മതിയോ അതോ താമസിക്കണോ?'), ('V', 'V', 'അമ്മൂ, കുട്ടികളും പ്രായമായവരും ഉണ്ടെങ്കിൽ അവരുടെ സൗകര്യം കൂടി നോക്കി തീരുമാനിക്കണം.'), ('A', 'A', 'സമയം എങ്ങനെയാകും?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയം വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'എസി പ്രവർത്തിക്കുന്ന സമയവും റൂട്ടും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'എല്ലാവരുടെയും സൗകര്യം നോക്കി ഞാൻ വാട്സാപ്പിൽ ചോദിക്കാം.')],
 'സൗകര്യങ്ങൾ നോക്കി\nയാത്ര പ്ലാൻ ചെയ്യൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ഡേ ക്രൂയിസ് വേണോ അതോ ഓവർനൈറ്റ് വേണോ എന്ന് തീരുമാനിക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. എസി സമയവും മറ്റും മുൻകൂട്ടി ചോദിക്കുക. കൂടുതൽ അറിയാൻ ഫാമിലി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Day cruise or overnight stay for the family? Always confirm the AC hours and check-out times on WhatsApp. Comment FAMILY for more tips.',
 cap_mg='Family-ku day cruise aano overnight aano? AC hours-um timings-um munnkootty chodikkanam. Kooduthal ariyan FAMILY ennu comment cheyyoo.')

duo('fmd203', 'non_swimmers', 'B', 'canal', 'നീന്തൽ അറിയില്ലെങ്കിൽ\nഹൗസ്ബോട്ട് സുരക്ഷിതമാണോ?', [('A', 'wide', 'സുനിലേ, നീന്തൽ അറിയില്ലാത്തവർ ഹൗസ്ബോട്ടിൽ കയറുമ്പോൾ പേടിക്കണോ?'), ('V', 'V', 'പ്രിയേ, പേടിക്കേണ്ടതില്ല, പക്ഷെ ഓപ്പൺ ഡെക്കിൽ ഇറങ്ങുമ്പോൾ ലൈഫ് ജാക്കറ്റ് നിർബന്ധമാണ്.'), ('A', 'A', 'എല്ലാവർക്കും ജാക്കറ്റ് കിട്ടുമോ?'), ('V', 'wide', 'തീർച്ചയായും! എല്ലാവർക്കും ഉള്ള ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'കുട്ടികൾ ഓരങ്ങളിൽ നിൽക്കുമ്പോൾ മുതിർന്നവർ കൂടെയുണ്ടാകണം.'), ('A', 'wide', 'ജാക്കറ്റ് ഉണ്ടെങ്കിൽ ധൈര്യമായി യാത്ര ചെയ്യാമല്ലോ.')],
 'ലൈഫ് ജാക്കറ്റ് ഉണ്ടെങ്കിൽ\nയാത്ര സുരക്ഷിതം', topics.CTAS['family'][0], theme='faq',
 cap_ml='നീന്തൽ അറിയാത്തവർക്കും ഹൗസ്ബോട്ട് യാത്ര ആസ്വദിക്കാം. ലൈഫ് ജാക്കറ്റുകൾ ധരിക്കാൻ മറക്കരുത്. ഈ വീഡിയോ യാത്ര പോകാൻ ആഗ്രഹിക്കുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is a houseboat safe for non-swimmers? Yes, but always wear a life jacket on open decks. Share this with your travel partner.',
 cap_mg='Neenthal ariyoillengil houseboat safe aano? Open deck-il life jacket nirbandhamanu. Share this with your friends.')
