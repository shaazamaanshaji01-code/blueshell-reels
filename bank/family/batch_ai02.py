# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd008', 'elders_trip', 'A', 'home', 'വയസ്സായവരെയും കൂട്ടി \nബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടുമോ?', [('A', 'wide', 'അരുണേ, അച്ഛനെയും അമ്മയെയും കൂട്ടി ഹൗസ്ബോട്ട് ട്രിപ്പ് പോകാൻ പേടിയാണ്.'), ('V', 'V', 'സ്നേഹേ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് അവർക്ക് കടക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ബോട്ടിന്റെ എൻട്രി എങ്ങനെയാണെന്നും ഹെൽപ്പ് കിട്ടുമോ എന്നും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'മുറിയിലേക്കും ടോയ്\u200cലറ്റിലേക്കും സ്റ്റെപ്പുകൾ ഉണ്ടോ എന്നും നേരത്തെ ഉറപ്പാക്കാം.')],
 'സൗകര്യങ്ങൾ ചോദിച്ചറിയാം \nയാത്ര സുഖകരമാക്കാം', topics.CTAS['family'][0], theme='faq',
 cap_ml='പ്രായമായവർക്കൊപ്പം യാത്ര ചെയ്യുമ്പോൾ ബോട്ടിന്റെ എൻട്രി സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിലും ഇത് വ്യത്യസ്തമായിരിക്കും. വ്യക്തമായ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുന്നത് നന്നായിരിക്കും. ഇതിനെക്കുറിച്ച് നിങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='Check boarding facilities for elders before booking a houseboat. Entry styles and step heights vary by boat. Always get these details in writing. Do you ask about accessibility?',
 cap_mg='Vayassayavarkkoppam yathra cheyyumbol boat entry soukaryangal chothikkanam. Oro boatilum ithu vyathyasthamayirikkum. Details WhatsApp-il chodichu vanguka. Ningal ithu chothikkaraundo?')

duo('fmd009', 'joint_family', 'B', 'veranda', 'എല്ലാവർക്കും ഒന്നിച്ച് \nഒരേ ബോട്ടിൽ കയറണോ?', [('A', 'wide', 'ബാലാ, കുടുംബത്തിലെ എല്ലാവർക്കും കൂടി ഒരു ബോട്ടിൽ പോകാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ഗസ്റ്റ് ലിമിറ്റും ബെഡ്റൂമുകളുടെ എണ്ണവും ഓരോ ബോട്ടിനും വേറെയാണ്.'), ('A', 'A', 'റൂട്ടും എസി സമയവും എല്ലാം കൃത്യമായി വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'എല്ലാം എഴുതി വാങ്ങിയാൽ ലാസ്റ്റ് മിനിറ്റ് കൺഫ്യൂഷൻ ഒഴിവാക്കാം.')],
 'ഗസ്റ്റ് ലിമിറ്റും സൗകര്യങ്ങളും \nവാട്സാപ്പിൽ ചോദിക്കാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='കൂട്ടുകുടുംബമായി യാത്ര പോകുമ്പോൾ ബെഡ്റൂമുകളുടെ എണ്ണവും ഗസ്റ്റ് ലിമിറ്റും കൃത്യമായി ചോദിക്കണം. ഓരോ ബോട്ടിനും നിയമങ്ങൾ വ്യത്യസ്തമായിരിക്കും. എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കുക. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Check the guest limit and number of bedrooms when traveling with a large family. Rules vary by boat and operator. Get all details confirmed on WhatsApp. Do you double-check these details?',
 cap_mg='Joint family ayi yathra pokumbol bedrooms countum guest limitum krithyamayi chothikkanam. Oro boatilum rules vyathyasthamayirikkum. Ellam WhatsApp-il urappikkuka. Ningal ithu sredhikkarundo?')

duo('fmd010', 'first_family_trip', 'A', 'balcony', 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക് \nഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'വിവേക്, നാട്ടിൽ വരുമ്പോൾ ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ ഇക്ക പറഞ്ഞിട്ടുണ്ട്.'), ('V', 'V', 'അമ്മൂ, എങ്കിൽ റൂട്ടും ഭക്ഷണവും എസി സമയവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'ഓരോ ബോട്ടിലും ഓരോ രീതി ആയതുകൊണ്ട് വാട്സാപ്പിൽ ലിസ്റ്റായി ചോദിക്കാം.'), ('V', 'wide', 'ചെക്ക് ഇൻ സമയവും മറ്റും എഴുതി വാങ്ങുന്നത് എപ്പോഴും നല്ലതാണ്.')],
 'ഗൾഫിലുള്ള ഇക്കയ്ക്ക് \nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='നാട്ടിൽ വരുമ്പോൾ ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന പ്രവാസികൾക്കായി ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റൂട്ടും എസി സമയവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം. ഗൾഫിലുള്ള നിങ്ങളുടെ ഇക്കയ്ക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a family trip for your upcoming vacation? Make sure to clarify the route and AC timings beforehand. Send this video to your brother in the Gulf.',
 cap_mg='Nattil varumbol family trip plan cheyyunna pravasikalayi ee karyangal sredhikka. Route-um AC samayavum nerathe chothikkanam. Gulf-ilulla ningalude ikkakku ee video ayachu kodukkoo.')

duo('fmd011', 'kids_small', 'B', 'kitchen', 'കുട്ടികൾക്ക് ബോട്ടിലെ \nഭക്ഷണം കഴിക്കാൻ പറ്റുമോ?', [('A', 'wide', 'രാജേഷേ, ബോട്ടിലെ എരിവുള്ള ഭക്ഷണം കുട്ടികൾക്ക് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിന്ദൂ, കുട്ടികൾക്കായി എരിവ് കുറഞ്ഞ ഭക്ഷണം കിട്ടുമോ എന്ന് നേരത്തെ ചോദിക്കണം.'), ('A', 'A', 'ഭക്ഷണത്തിന്റെ മെനു ഓരോ ബോട്ടിലും ഓരോ ദിവസം മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'നിങ്ങളുടെ താല്പര്യം മുൻകൂട്ടി വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് പറയുന്നതാണ് നല്ലത്.')],
 'ഭക്ഷണ കാര്യങ്ങൾ \nനേരത്തെ ചോദിക്കാം', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികൾക്കായി എരിവ് കുറഞ്ഞ ഭക്ഷണം ലഭ്യമാണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം. മെനു ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. നിങ്ങളുടെ ആവശ്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി നൽകുക. കുട്ടികളുമായി പോകുമ്പോൾ നിങ്ങൾ ഇത് ചോദിക്കാറുണ്ടോ?',
 cap_en='Ask for mild food options for children in advance. Menus vary by boat and day. Send your preferences via WhatsApp to avoid last-minute issues. Do you check the menu for kids?',
 cap_mg='Kuttikalkkayi erivu kuranja bhakshanam labhyamano ennu munkootti chothikkanam. Menu oro boatilum vyathyasthamayirikkum. Ningalude avashyangal WhatsApp-il ezhuthi nalkuka. Ningal ithu chothikkarundo?')
