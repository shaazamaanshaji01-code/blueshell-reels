# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd365', 'joint_family', 'B', 'veranda', 'കുടുംബത്തിന് ഏതാണ് നല്ലത്:\nഡേ ക്രൂയിസോ താമസത്തോ?', [('A', 'wide', 'ബാലാ, മുഴുവൻ കുടുംബത്തിനും ഡേ ക്രൂയിസാണോ രാത്രി താമസമാണോ നല്ലത്?'), ('V', 'V', 'ശാന്തേ, കുടുംബാംഗങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ചാണ് അത് തീരുമാനിക്കേണ്ടത്.'), ('A', 'A', 'രണ്ടും തമ്മിൽ പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'സമയവും റൂട്ടും എസി ഉപയോഗിക്കുന്ന മണിക്കൂറുകളും ബോട്ടുകൾ തോറും മാറും.'), ('A', 'A', 'ഏതാണ് കൂടുതൽ അനുയോധ്യമെന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ചെക്ക് ഇൻ, ചെക്ക് ഔട്ട് സമയങ്ങളും ഭക്ഷണവും വാട്സ്ആപ്പിൽ ചോദിച്ച് താരതമ്യം ചെയ്യാം.'), ('A', 'wide', 'ഈ വിവരങ്ങൾ കുടുംബത്തിലെ എല്ലാവർക്കും ഞാൻ അയച്ചു കൊടുക്കാം!')],
 'ഫാമിലി ട്രിപ്പിനായി\nഗൾഫിലുള്ള സഹോദരന് അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ഡേ ക്രൂയിസും ഓവർനൈറ്റും തമ്മിലുള്ള വ്യത്യാസം അറിയുക. റൂട്ടും എസി സമയവും ചെക്ക് ഇൻ വിവരങ്ങളും വാട്സ്ആപ്പിൽ ചോദിച്ച് ഉറപ്പാക്കാം. നാട്ടിലേക്ക് വരാൻ പ്ലാൻ ചെയ്യുന്ന ഗൾഫിലുള്ള സഹോദരന് ഈ വീഡിയോ അയക്കൂ.',
 cap_en='Deciding between a day cruise and an overnight houseboat trip for your family depends on your schedule. Route, AC hours, and check-in times vary per boat. Send this video to your brother in the Gulf who is planning a trip.',
 cap_mg='Family trip-nu day cruise aano overnight aano nallathu? Route-um AC time-um chodichu urappaakkoo. Gulf-il ulla sahodaranu ee video ayakkim!')

duo('fmt367', 'first_family_trip', 'A', 'homestay', '3 കാര്യം:\nകുടുംബവുമായി പോകുമ്പോൾ ചോദിക്കണം!', [('A', 'wide', 'ജോമോനേ, കുടുംബവുമായി ആദ്യമായി ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ടീനേ, ഒന്നാമതായി എല്ലാവർക്കും ഉള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉറപ്പാക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'കുട്ടികൾക്കുള്ള ഭക്ഷണവും എസി പ്രവർത്തിക്കുന്ന സമയവും വ്യക്തമായി ചോദിക്കുക.'), ('A', 'A', 'മൂന്നാമതായി ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'മുതിർന്നവർക്ക് ബോർഡിംഗ് സൗകര്യവും റൂം ആക്\u200cസസ്സും ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ എല്ലാം വാട്സ്ആപ്പിൽ മെസ്സേജായി ചോദിച്ചു വാങ്ങാം!')],
 'വ്യക്തമായി ചോദിക്കൂ\nയാത്ര സന്തോഷകരമാക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുടുംബത്തോടൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ആസൂത്രണം ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ഓർക്കുക. ലൈഫ് ജാക്കറ്റുകൾ, ഭക്ഷണ ക്രമീകരണം, എൽഡർ ഫ്രണ്ട്\u200cലി സൗകര്യങ്ങൾ എന്നിവ മുൻകൂട്ടി ചോദിക്കുക. വിവരങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുന്നത് നന്നായിരിക്കും. നിങ്ങളുടെ കുടുംബ യാത്ര എന്നേക്കാണ്?',
 cap_en='3 crucial details to ask before booking a family houseboat trip in Alleppey: life jackets, kid-friendly food with AC timings, and elder accessibility. Always confirm these via WhatsApp. When is your family trip?',
 cap_mg='Family houseboat trip book cheyyumpol ee 3 karyam chodikkanam: life jackets, food-um AC time-um, elders-nu ulla saukaryam. WhatsApp-il vaangoo. Family trip eppoazhaan?')

