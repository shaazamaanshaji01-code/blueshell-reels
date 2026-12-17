# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd213', 'kids_small', 'B', 'houseboat', 'കുട്ടികളുമായി ഹൗസ്\u200cബോട്ട്\nയാത്ര സേഫ് ആണോ?', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴയിൽ കുട്ടികളെയും കൊണ്ട് ഹൗസ്\u200cബോട്ട് യാത്ര പോകുന്നത് പേടിയുള്ള കാര്യമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഒരിക്കലുമല്ല, പക്ഷേ ബുക്കിംഗിന് മുൻപ് ചില കാര്യങ്ങൾ ഉറപ്പാക്കണം.'), ('A', 'A', 'പ്രധാനമായും എന്തൊക്കെയാണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'കുട്ടികൾക്ക് പാകമാകുന്ന ചെറിയ സൈസ് ലൈഫ് ജാക്കറ്റുകൾ ബോട്ടിൽ ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'പിന്നെ കുട്ടികൾ മുകളിലത്തെ ഡെക്കിലോ ബോട്ടിന്റെ വശങ്ങളിലോ നിൽക്കുമ്പോൾ എപ്പോഴും കൂടെയുണ്ടാകണം.'), ('A', 'wide', 'ശരിയാണ്, സേഫ്റ്റി ആദ്യം നോക്കിയിട്ട് ബാക്കി കാര്യങ്ങൾ ചോദിക്കാം.')],
 'കുട്ടികളുടെ ലൈഫ് ജാക്കറ്റ്\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര കുട്ടികൾക്കൊപ്പം ആഘോഷമാക്കാം. കുട്ടികളുടെ സുരക്ഷയ്ക്കായി ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ഉറപ്പാക്കുക. യാത്രയിൽ കുട്ടികളെ ശ്രദ്ധിക്കാൻ മറക്കരുത്.',
 cap_en='Planning an Alleppey houseboat trip with kids? Ensure child-sized life jackets are available before booking. Always supervise children on decks.',
 cap_mg='Kuttikalumayi Alleppey houseboat yathra plan cheyyunundo? Safety karyangal nerathe chodichu manassilaakkuka. Kuttikalkku life jacket undennu urappaakkuka.')

duo('fmd214', 'elders_trip', 'B', 'jetty', 'അമ്മച്ചിക്കും അപ്പച്ചനും\nബോട്ടിൽ കയറാൻ എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, പ്രായമായവരെയും കൂട്ടി ആലപ്പുഴയിൽ വരുമ്പോൾ അവർക്ക് ബോട്ടിലേക്ക് കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് കടക്കാൻ ചിലപ്പോൾ അവർക്ക് സഹായം വേണ്ടിവരും.'), ('A', 'A', 'അതറിയാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ബോർഡിംഗ് സമയത്ത് സ്റ്റെപ്പുകൾ ഉണ്ടോ എന്നും അവർക്ക് കയറാൻ എളുപ്പമാണോ എന്നും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'V', 'അതുപോലെ ടോയ്\u200cലറ്റും ബെഡ്\u200cറൂമും അവർക്ക് ആക്സസ് ചെയ്യാൻ എളുപ്പമുള്ളതാണോ എന്നും ഉറപ്പാക്കുക.'), ('A', 'wide', 'എന്നാൽ ഇതുകൂടി ചോദിച്ചിട്ട് വേണം ഇനി യാത്ര പ്ലാൻ ചെയ്യാൻ.')],
 'കയറാനുള്ള സൗകര്യം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവർക്കൊപ്പം ആലപ്പുഴ ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ബോർഡിംഗ് സൗകര്യങ്ങൾ ചോദിച്ചറിയുക. ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള അകലം അവർക്ക് ബുദ്ധിമുട്ടാകരുത്. വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങൂ.',
 cap_en='Is boarding a houseboat easy for elders? Check the boarding facilities and gap between jetty and boat before booking your Alleppey trip. Ask for details on WhatsApp.',
 cap_mg='Ammachikkum appachanum boatil kayaran eluppamaano? Boarding facilities enganeyaanennu nerathe chodichu manassilaakkuka. WhatsApp-il ellam urappu varuthuka.')
