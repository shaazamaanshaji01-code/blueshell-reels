# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd099', 'day_trip', 'A', 'jetty', 'ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന്\nകൃത്യമായി അറിയാമോ?\nഇത് പലർക്കും തെറ്റാറുണ്ട്.', [('A', 'wide', 'അജ്മലേ, യാത്ര തുടങ്ങുന്ന സ്ഥലം മാറി പോകാറുണ്ട്.'), ('V', 'V', 'ഫാത്തിമാ, ഇത് എവിടെയാണ്?'), ('A', 'A', 'ആദ്യം തന്നെ ബോർഡിങ് പോയിന്റ് ഉറപ്പാക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'തുടക്കം ശരിയായി,\nയാത്ര സുരക്ഷിതം', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങ്യാൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാം. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Always confirm the boarding point before starting. Getting it in writing on WhatsApp avoids confusion. What do you think?',
 cap_mg='Boarding point ethaannu krithyamayi chothichu manassilakkuka. WhatsApp-il ezhuthi vangiyal ashyakuzhappam ozhivakkam. Ningalude abhiprayam enthanu?')

duo('skt100', 'budget_visitor', 'A', 'houseboat', '3 കാര്യം:\nചെറിയ ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.', [('A', 'wide', 'ബൈജൂ, യാത്ര പോകും മുൻപ് ചില കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെയാണ്?'), ('A', 'A', 'സമയവും റൂട്ടും ലൈഫ് ജാക്കറ്റും ഉറപ്പാക്കണം.'), ('V', 'wide', 'എല്ലാം എഴുതി ചോദിച്ചു വാങ്ങുക.')],
 'ചെറിയ യാത്രകൾ\nവലിയ സന്തോഷം', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ചെറിയ ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ സമയം, റൂട്ട്, ലൈഫ് ജാക്കറ്റ് എന്നിവ ഉറപ്പാക്കുക. എല്ലാം എഴുതി ചോദിച്ചു വാങ്ങുന്നത് നല്ലതാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Keep time, routes, and life jackets in mind for small boat trips. Get everything in writing. Share this helpful tip.',
 cap_mg='Cheriya bottu yathra cheyyumbol samayam, route, life jacket enniva urappakkuka. Ellam ezhuthi chothichu vangunnathu nallathanu. Ee vivaram mattullavarilekku ettikku.')

duo('skd101', 'sunset_seeker', 'A', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ\nഏത് സമയത്താണ്\nകയറേണ്ടത്?', [('A', 'wide', 'ലിജോ, വെളിച്ചം കുറയും മുൻപ് പോകണം.'), ('V', 'V', 'രശ്മീ, കൃത്യം സമയം എത്രയാണ്?'), ('A', 'A', 'ഓരോ ദിവസവും ഇത് മാറാം.'), ('V', 'wide', 'ഏറ്റവും നല്ല സമയം ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'സൂര്യൻ മറയും മുൻപ്\nകാഴ്ചകൾ കാണാം', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='സൂര്യാസ്തമയം കാണാൻ മികച്ച സമയം ഏതെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കുക. സമയം ഓരോ ദിവസവും മാറാം. ഈ കാഴ്ച കാണാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask the operator for the best time to catch the sunset. Times can vary by day. Send this to a friend who loves sunsets.',
 cap_mg='Sooryasthamayam kaanan micha samayam ethennu operator-odu chodikkuka. Samayam oru divasavum maaram. Ee kaazhcha kaanan agrahikkunna koottukaranathu ayachu kodukku.')

duo('skd102', 'two_hours_only', 'A', 'railway', 'യാത്രയ്ക്ക് മുൻപ്\nഇത് ചോദിച്ചോ?\nഇല്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.', [('A', 'wide', 'ദിനേശേ, എല്ലാം ശരിയാണെന്ന് കരുതി പോകാറുണ്ട്.'), ('V', 'V', 'ഷീബേ, എന്ത് ചോദിക്കണം?'), ('A', 'A', 'യാത്രയുടെ സമയവും റൂട്ടും ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരവും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'ചോദിച്ചറിയാം,\nസംശയങ്ങൾ തീർക്കാം', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always get trip details in writing on WhatsApp before starting. This helps avoid confusion. Send this to your friends.',
 cap_mg='Yathrakku munpu ella விவரങ്ങളും WhatsApp-il ezhuthi chothichu vanguka. Asyakuzhappam ozhivakkaan ithu sahaayikkum. Ee vivaram ningalude koottukarkku ayachu kodukku.')

duo('skd103', 'day_trip', 'A', 'park', 'വലിയ ബോട്ടുകൾ പോകാത്ത\nവഴികൾ അറിയാമോ?\nചെറിയ ബോട്ടുകൾക്ക് കഴിയും.', [('A', 'wide', 'അനന്തു, ഇടവഴികളിലൂടെ യാത്ര ചെയ്യാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'ഗായത്രീ, എങ്ങനെ പോകാം?'), ('A', 'A', 'ചെറിയ ബോട്ടുകൾ ആ വഴി പോകും.'), ('V', 'wide', 'ഏത് വഴിയെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'ചെറിയ വഴികളിലൂടെ\nസുന്ദര യാത്ര', topics.CTAS['shikara'][0], theme='new',
 cap_ml='വലിയ ബോട്ടുകൾക്ക് പ്രവേശിക്കാൻ കഴിയാത്ത ചെറിയ കനാലുകളിലൂടെ ചെറിയ ബോട്ടുകളിൽ പോകാം. റൂട്ട് മുൻകൂട്ടി ചോദിക്കുക. ഈ യാത്ര ഇഷ്ടപ്പെടുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Small boats can go through narrow canals where large boats cannot. Ask about the route in advance. Send this to a friend who would love this trip.',
 cap_mg='Valiya bottukarkku praveshikkaan kazhiyatha cheriya canal-ukaloode cheriya bottukalil pokaam. Route munkootty chodikkuka. Ee yathra ishtappedaunna suhruthinu ithu ayachu kodukku.')

