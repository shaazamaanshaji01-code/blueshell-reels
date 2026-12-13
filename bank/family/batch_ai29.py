# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd132', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുമായി ഹൗസ്ബോട്ട് സുരക്ഷിതമാണോ?', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾ ബോട്ടിൽ കയറുമ്പോൾ പേടിയാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, എങ്ങനെയാണ് സുരക്ഷ ഉറപ്പാക്കുന്നത്?'), ('A', 'A', 'കുട്ടികളുടെ സൈസ് ലൈഫ് ജാക്കറ്റ് ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'മുകളിലെ ഡെക്കിൽ കുട്ടികളെ ശ്രദ്ധയോടെ ഒപ്പം നിർത്തുക.')],
 'സുരക്ഷിത യാത്രയ്ക്ക്\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട സുരക്ഷാ കാര്യങ്ങൾ. ലൈഫ് ജാക്കറ്റും മറ്റു വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പുവരുത്തുക. നിങ്ങളുടെ അടുത്ത കുടുംബ യാത്രയ്ക്ക് ഈ വിവരം ഉപകാരപ്പെടുമോ?',
 cap_en='Important safety tips when traveling with kids on an Alleppey houseboat. Always check for kids size life jackets and details on WhatsApp. Would this help your next family trip?',
 cap_mg='Kuttikalumayi Alleppey houseboat-il pokumbol sradhikkenda karyangal. Life jacketum mattu vivarangalum WhatsApp-il chodichu urappu varuthuka. Ningalude adutha family trip-inu ithu upayogappetumo?')

duo('fmd133', 'elders_trip', 'A', 'jetty', 'അമ്മച്ചി അപ്പച്ചന് ബോർഡിങ് എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, പ്രായമായവർ ബോട്ടിൽ കയറുമ്പോൾ ബുദ്ധിമുട്ടാകാറുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗാപ് ശ്രദ്ധിക്കാറുണ്ടോ?'), ('A', 'A', 'കയറാൻ സഹായിക്കുന്ന വഴികൾ മുൻകൂട്ടി ചോദിക്കുക.'), ('V', 'wide', 'മുതിർന്നവരുടെ സൗകര്യം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ.')],
 'പ്രായമായവരുടെ യാത്രയ്ക്ക്\nഇത് ശ്രദ്ധിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='പ്രായമായവരെയും കൂട്ടി ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ജെട്ടിയും ബോട്ടുമായുള്ള ഗാപ്പും കയറാനുള്ള സൗകര്യങ്ങളും ചോദിക്കുക. മുതിർന്നവരുടെ സുഖകരമായ യാത്രയ്ക്കായി ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to check for elders boarding an Alleppey houseboat including the gap between jetty and boat. Share this with someone planning an elder-friendly trip.',
 cap_mg='Prayamullavareyum kootti houseboat yatra cheyyumbol jettiyum boatum thammilulla gapum kayaranulla saukaryangalum chodikkuka. Muthirandavarude sukhakaramaaya yatrakkai ithu ayachu kodukku.')

duo('fmd134', 'kids_small', 'A', 'kitchen', 'കുട്ടികൾക്ക് സ്പൈസി ഫുഡ് ആണോ?', [('A', 'wide', 'രാജേഷേ, ബോബിലെ ഭക്ഷണം കുട്ടികൾക്ക് കഴിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിന്ദൂ, എരിവില്ലാത്ത ഭക്ഷണം ലഭിക്കുമോ?'), ('A', 'A', 'കുട്ടികൾക്കായുള്ള പ്രത്യേക ഭക്ഷണം മുൻകൂട്ടി പറയുക.'), ('V', 'wide', 'മെനു വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'കുട്ടികളുടെ ഭക്ഷണത്തിനായി\nഇത് മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എരിവില്ലാത്ത ഭക്ഷണം ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. മെനു വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങി ഉറപ്പിക്കൂ. ഈ വിവരം മാതാപിതാക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask in advance if mild food is available for kids on an Alleppey houseboat. Get the menu details on WhatsApp. Send this to parents who might need it.',
 cap_mg='Kuttikalumayi houseboat-il pokumbol erivillatha bhakshanam labhikkumo ennu munkootti chodikkuka. Menu vivarangalum WhatsApp-il vangi urappikku. Ee vivaram mathapithakkalkku ayachu kodukku.')
