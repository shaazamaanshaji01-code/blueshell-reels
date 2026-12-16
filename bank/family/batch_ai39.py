# family: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd172', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക് ബോർഡിംഗ് എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, വയസ്സായ അമ്മയ്ക്ക് ബോട്ടിലേക്ക് കയറാൻ പ്രയാസമാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗാപ്പും പടികളും ശ്രദ്ധിക്കണം.'), ('A', 'A', 'കയറാൻ സഹായിക്കാൻ ആളുണ്ടാകുമോ?'), ('V', 'wide', 'കയറാനുള്ള സഹായവും റൂം ആക്സസും മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും കയറുന്ന വഴി വ്യത്യസ്തമായിരിക്കും.'), ('A', 'wide', 'എന്നാൽ ബോർഡിംഗ് സൗകര്യം വാട്സാപ്പിൽ എഴുതി വാങ്ങാം.')],
 'മുതിർന്നവരുടെ യാത്രയ്ക്ക്\nമുൻകൂട്ടി സംശയം തീർക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='പ്രായമായവർക്കൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ബോർഡിംഗ് എളുപ്പമാണോ എന്ന് മുൻകൂട്ടി അറിയണം. പടികളും റൂം സൗകര്യങ്ങളും വാട്സാപ്പിൽ ചോദിക്കാം. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Taking elders on an Alleppey houseboat trip? Always check boarding access and steps via WhatsApp beforehand. Share your thoughts below.',
 cap_mg='Prayamayavarkkoppam Alleppey houseboat travel cheyyumpol boarding accessibility WhatsApp-il chodikkaam. Ningalude abhiprayam parayuu.')

duo('fmd174', 'joint_family', 'A', 'balcony', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ബെസ്റ്റ് ഡേ?', [('A', 'wide', 'വിവേക്, ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ കുടുംബവുമായി പോകാൻ നല്ല ദിവസം ഏതാണ്?'), ('V', 'V', 'അമ്മൂ, തിരക്ക് കുറഞ്ഞ ദിവസങ്ങൾ നോക്കി പ്ലാൻ ചെയ്യുന്നതാണ് നല്ലത്.'), ('A', 'A', 'സമയം മാറുകയോ മറ്റ് മാറ്റങ്ങൾ ഉണ്ടാകുമോ?'), ('V', 'wide', 'സമയം, റൂട്ട് എന്നിവ ഓരോ ദിവസവും വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'യാത്രാ സമയവും സൗകര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('A', 'wide', 'എന്നാൽ ലീവിന് വരുമ്പോൾ ഇക്കയ്ക്ക് ഇത് അയച്ചു കൊടുക്കാം.')],
 'ഗൾഫിൽ നിന്നെത്തുന്നവർക്ക്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് അവധിക്ക് നാട്ടിലെത്തി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ സമയവും സൗകര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങണം. ലീവിന് വരുന്ന പ്രിയപ്പെട്ടവർക്ക് ഈ വീഡിയോ അയക്കൂ.',
 cap_en='Planning an Alleppey houseboat trip while coming on vacation from Gulf? Always confirm route and cruise timing over WhatsApp. Send this video to someone coming home on leave.',
 cap_mg='Gulf-il ninnu leave-nu vannu Alleppey houseboat trip plan cheyyumpol timing WhatsApp-il lakhyamaakku. Ee video leave-nu varunna aalkk ayachu kodukkuu.')
