# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd188', 'seafood_lover', 'B', 'jetty', 'ഹൗസ്ബോട്ടിൽ കരിമീൻ\nനിർബന്ധമായും കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ കരിമീൻ ഫ്രൈ എല്ലാ ബോട്ടിലും കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, മിക്ക ബോട്ടിലും കരിമീൻ ഉണ്ടാവാറുണ്ട്, പക്ഷെ ഇത് നിർബന്ധമാണെന്ന് കരുതരുത്.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? കരിമീൻ ഇല്ലാത്ത ബോട്ട് യാത്രയുണ്ടോ?'), ('V', 'wide', 'ഓരോ ഓപ്പറേറ്ററുടെയും മെനുവിൽ മാറ്റമുണ്ടാകും, അതുകൊണ്ട് നേരത്തെ ചോദിക്കണം.'), ('V', 'V', 'നിങ്ങൾക്ക് പ്രത്യേക വിഭവങ്ങൾ വേണമെന്നുണ്ടെങ്കിൽ അത് മുൻകൂട്ടി അറിയിക്കുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'എന്നാൽ വിളിക്കുമ്പോൾ തന്നെ കരിമീൻ ഉണ്ടോ എന്ന് ഉറപ്പിക്കാം.')],
 'ഇഷ്ടമുള്ള വിഭവം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? എല്ലാ ബോട്ടിലും ഇത് ഉണ്ടാകണമെന്നില്ല. നിങ്ങളുടെ താല്പര്യം മുൻകൂട്ടി അറിയിക്കാൻ മറക്കരുത്.',
 cap_en='Want Karimeen on your Alleppey houseboat? It is not guaranteed on every boat. Always ask about the fish menu during the booking process.',
 cap_mg='Alleppey houseboat-il Karimeen nirbandhamano? Ella boat-ilum undakanam ennilla. Booking samayathu thanne karimeen undo ennu chothikkaam.')

duo('fdd189', 'kids_food', 'A', 'kitchen', 'കുട്ടികൾക്കും മുതിർന്നവർക്കും\nപറ്റിയ ഭക്ഷണം ബോട്ടിലുണ്ടോ?', [('A', 'wide', 'രാജേഷേ, യാത്രയിൽ കൂടെ കുട്ടികളും പ്രായമായവരുമുണ്ട്, അവർക്ക് എരിവ് കുറഞ്ഞ ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, സാധാരണ കേരള സ്റ്റൈൽ എരിവുള്ള ഭക്ഷണമാണ് ഉണ്ടാവുക, അതുകൊണ്ട് മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'അവർക്ക് വേണ്ടി മാത്രം എരിവ് കുറച്ചുണ്ടാക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പല ബോട്ടുകളിലും ഇത് സാധ്യമാണ്, പക്ഷെ അത് ആ ബോട്ടുകാരോട് തന്നെ ചോദിക്കണം.'), ('V', 'V', 'കുട്ടികൾക്കുള്ള വിഭവങ്ങൾ എന്തൊക്കെയാണെന്ന് എഴുതി ചോദിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'അമ്മച്ചിക്കും കുട്ടികൾക്കും വേണ്ടി അത് ഇപ്പോൾ തന്നെ ചോദിക്കട്ടെ.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nനേരത്തെ പറയൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='കുടുംബത്തോടൊപ്പം ആലപ്പുഴയിൽ ഹൗസ്ബോട്ട് യാത്ര പോകുകയാണോ? കുട്ടികൾക്കും മുതിർന്നവർക്കും എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെങ്കിൽ അത് നേരത്തെ അറിയിക്കൂ.',
 cap_en='Traveling to Alleppey with kids or elders? If you need non-spicy food on the houseboat, make sure to request it specifically in advance.',
 cap_mg='Kuttikalkkum elders-inum erivu kuranja food veno? Alleppey houseboat-il mild food venamenkil booking samayathu thanne chothikkaam.')

duo('fdd190', 'seafood_lover', 'A', 'beach', 'ഇഷ്ടപ്പെട്ട വിഭവങ്ങൾ\nബോട്ടിൽ കിട്ടാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ എനിക്ക് ഇഷ്ടമുള്ള മീൻ വിഭവങ്ങൾ ചോദിച്ചാൽ കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, ചില ബോട്ടുകളിൽ നിങ്ങൾ പറയുന്ന വിഭവങ്ങൾ തയ്യാറാക്കി തരാറുണ്ട്.'), ('A', 'A', 'അത് നേരത്തെ പറഞ്ഞാൽ മതിയോ അതോ അവിടെ ചെന്നിട്ടാണോ പറയേണ്ടത്?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്ത് തന്നെ നിങ്ങളുടെ താല്പര്യം ചോദിക്കുക, സാധിക്കുമെങ്കിൽ അവർ അറിയിക്കും.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ ഉൾപ്പെട്ടിട്ടുണ്ടെന്ന് വാട്സാപ്പിൽ ലിസ്റ്റ് ആയി വാങ്ങി വെക്കൂ.'), ('A', 'wide', 'ഈ വിവരം എന്റെ കൂട്ടുകാരനും ഉപകരിക്കും, അവന് അയച്ചു കൊടുക്കാം.')],
 'ഈ വിവരം\nയാത്ര പോകുന്നവർക്ക് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ പ്രിയപ്പെട്ട വിഭവങ്ങൾ ഹൗസ്ബോട്ടിൽ ലഭിക്കുമോ എന്ന് അറിയണോ? മെനുവിനെ കുറിച്ച് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കാൻ ഈ വീഡിയോ ഉപകരിക്കും. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to know if your favorite dishes are available on a houseboat? This info is vital for anyone planning a trip. Send this to someone planning a trip.',
 cap_mg='Houseboat-il ishta bhakshanam kittumo? Menu details chothichu manassilaakkan ee video sahayaikkum. Yathra pokunna koottukaaranu ithu ayachu kodukku.')

