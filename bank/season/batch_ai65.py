# season: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd313', 'festival_seeker', 'A', 'canal', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട് റൂട്ട് മാറുമോ?', [('A', 'wide', 'സുനിലേ, ഓണം സീസണിൽ ഹൗസ്ബോട്ട് റൂട്ടിന് മാറ്റം വരുമോ?'), ('V', 'V', 'പ്രിയേ, ഉവ്വ്, ഫെസ്റ്റിവൽ ദിവസങ്ങളിൽ സാധാരണ റൂട്ടിൽ മാറ്റം വരാം.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് അങ്ങനെ സംഭവിക്കുന്നത്?'), ('V', 'wide', 'തിരക്കും ആഘോഷങ്ങളും കാരണം ബോട്ട് സമയത്തിലും മാറ്റങ്ങൾ വരാം.'), ('V', 'V', 'റൂട്ടും സമയവും മാറ്റമില്ല എന്ന് ബോട്ടുടമയോട് വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('A', 'wide', 'എന്നാൽ റൂട്ടിന്റെ കാര്യം വ്യക്തമായി എഴുതി ചോദിക്കാം.')],
 'ആഘോഷ ദിനങ്ങളിലെ റൂട്ട്\nഎഴുതി വാങ്ങി ഉറപ്പാക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം പോലുള്ള ആഘോഷ സമയങ്ങളിൽ ഹൗസ്ബോട്ട് റൂട്ടുകളിലും സമയത്തിലും മാറ്റങ്ങൾ വരാം. ബുക്കിംഗ് സമയത്ത് വിവരങ്ങൾ വ്യക്തമായി ചോദിച്ചറിയുക.',
 cap_en='Houseboat routes and timings can change during festival seasons like Onam. Always get the exact route confirmed in writing.',
 cap_mg='Onam samayathu houseboat route maaraam. Timings-um route-um clear aayi ezhuthiyuruppaakkoo.')

duo('snd314', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ തീയതി നോക്കണോ?', [('A', 'wide', 'അജ്മലേ, നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ഓഗസ്റ്റ് രണ്ടാമത്തെ ശനിയാഴ്ച പോയാൽ മതിയോ?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണ അതാണ് ദിവസം, പക്ഷെ തീയതി മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോൾ എങ്ങനെയാണ് കൃത്യമായി അറിയുന്നത്?'), ('V', 'wide', 'ടൂറിസം വകുപ്പ് പ്രഖ്യാപിക്കുന്ന ഔദ്യോഗിക തീയതി കൃത്യമായി പരിശോധിക്കണം.'), ('V', 'V', 'നൂറടിയിലധികം നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ മത്സരത്തിൽ പങ്കെടുക്കാറുണ്ട്.'), ('A', 'wide', 'എന്നാൽ ഈ വർഷത്തെ ഔദ്യോഗിക തീയതി അറിഞ്ഞിട്ട് യാത്ര പ്ലാൻ ചെയ്യാം.')],
 'വള്ളംകളി യാത്രയ്ക്ക് മുൻപ്\nതീയതി കൃത്യമായി അറിയൂ', topics.CTAS['season'][0], theme='faq',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പ്ലാൻ ചെയ്യുമ്പോൾ ഔദ്യോഗികമായി പ്രഖ്യാപിച്ച തീയതി തന്നെയാണെന്ന് ടൂറിസം വെബ്സൈറ്റിൽ ഉറപ്പാക്കുക.',
 cap_en='Planning to watch the Nehru Trophy Boat Race? Always verify the officially announced date on Kerala Tourism website before booking.',
 cap_mg='Nehru Trophy kaanaan pokumbol official date check cheyyaan marakkalle. Tourism site-il date urappaakkoo.')
