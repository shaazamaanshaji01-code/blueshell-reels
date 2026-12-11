# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd035', 'lake_vs_canal', 'B', 'canal', 'വലിയ കായലാണോ തോടാണോ വേണ്ടത്?', [('A', 'wide', 'സുനിലേ, രണ്ടും കാണാൻ പറ്റുമോ എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് പ്ലാൻ ചെയ്യുന്നത്?'), ('A', 'A', 'ഏത് വഴി പോകുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി വാങ്ങി കൺഫോം ചെയ്യുക.')],
 'കായലും തോടും\nവ്യക്തമായി ചോദിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ കായലും ഇടുങ്ങിയ തോടുകളും കാണാൻ ആഗ്രഹിക്കുന്നവർ റൂട്ടിനെക്കുറിച്ച് കൃത്യമായി ചോദിക്കണം. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Confused between wide lakes and narrow canals? Ask the operator clearly about the route. Share this with your friends.',
 cap_mg='lake anoo canal anoo nallathu ennu nokkunnavar route clear cheyyuka. Send this to someone who loves backwaters.')

duo('rtd036', 'village_life', 'A', 'homestay', 'ഗ്രാമ കാഴ്ചകൾ കാണാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ജോമോനേ, എല്ലാ ബോട്ടും ചെറിയ തോടുകളിൽ പോകുമോ?'), ('V', 'V', 'ടീനേ, വലിയ ബോട്ടുകൾക്ക് അതിന് പറ്റില്ല.'), ('A', 'A', 'ബോട്ടിന്റെ സൈസ് നോക്കി റൂട്ട് ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ വാങ്ങുക.')],
 'ഗ്രാമക്കാഴ്ചകൾക്ക്\nതോടുകൾ നോക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='ഗ്രാമ ജീവിതം അടുത്തറിയാൻ ചെറിയ തോടുകളിലൂടെയുള്ള യാത്ര സഹായിക്കും. എല്ലാ ബോട്ടും അവിടെ പോകില്ല. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Village life can be best seen through narrow canals, but not all boats go there. Send this to your travel group.',
 cap_mg='village life kanan cheriya thodukal venda varum. Ellaa boatum athile pokilla. Share this with a friend.')

duo('rtt037', 'photo_route', 'A', 'sunset', '3 കാര്യം: നല്ല ഫോട്ടോ കിട്ടാൻ.', [('A', 'wide', 'ലിജോ, എവിടെയാണ് ബോട്ട് നിർത്തുന്നത്?'), ('V', 'V', 'രശ്മീ, സൂര്യൻ മറയുന്നത് എവിടെ കാണാം?'), ('A', 'A', 'റൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് ചോദിക്കണം.'), ('V', 'wide', 'എഴുതി വാങ്ങി യാത്ര തുടങ്ങുക.')],
 'നല്ല ഫോട്ടോക്ക്\nറൂട്ട് നോക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='നല്ല ഫോട്ടോകൾ കിട്ടാൻ ബോട്ട് നിർത്തുന്ന സ്ഥലങ്ങളും റൂട്ടും വളരെ പ്രധാനമാണ്. യാത്ര പോകും മുൻപ് ഇത് ചോദിച്ചറിയുക. ഈ റീൽ നിങ്ങളുടെ കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Three things about route planning for great photos. Always ask where the boat stops. Share this with your photography buddy.',
 cap_mg='nalla photos edukkan routeum stopum mukhyamanu. Athu munkootti chodikkanam. Send this to your photo partner.')

duo('rtd039', 'first_timer_route', 'B', 'railway', 'റൂട്ട് മാറിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ദിനേശേ, മഴക്കാലത്തോ വള്ളംകളി ദിവസങ്ങളിലോ?'), ('V', 'V', 'ഷീബേ, റൂട്ടിൽ മാറ്റങ്ങൾ വരാറുണ്ടോ?'), ('A', 'A', 'സർക്കാർ നിയമങ്ങളും ജലനിരപ്പും ബാധകമാണ്.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങിറങ്ങുക.')],
 'മാറ്റങ്ങൾ വരാം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='കാലാവസ്ഥയും മറ്റ് നിയന്ത്രണങ്ങളും കാരണം റൂട്ടിൽ മാറ്റങ്ങൾ വരാം. ഇത് മനസ്സിലാക്കാൻ ഈ റീൽ ആ യാത്രക്കാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Routes can change due to weather or government rules. Always check in writing. Send this to your travel partner.',
 cap_mg='mazhakkalathu route maram. Athu munkootti ariyanam. Send this to your friend starting a trip soon.')

duo('rtd040', 'lake_vs_canal', 'B', 'balcony', 'വെമ്പനാട് കായൽ മാത്രം മതിയോ?', [('A', 'wide', 'വിവേക്, വലിയ കായലും തോടുകളും കാണണം.'), ('V', 'V', 'അമ്മൂ, എല്ലാ ബോട്ടും ഒരേ വഴിയാണോ പോകുന്നത്?'), ('A', 'A', 'ഓരോ ബോട്ടിന്റെ റൂട്ട് വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വ്യക്തമായി ചോദിച്ചുറപ്പിക്കുക.')],
 'റൂട്ട് ചോദിക്കുക\nഎഴുതി വാങ്ങുക', topics.CTAS['route'][0], theme='new',
 cap_ml='വെമ്പനാട് കായലും ഇടുങ്ങിയ തോടുകളും കാണാൻ ആഗ്രഹിക്കുന്നവർ ഈ വിവരം അറിയണം. ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Want to explore both Vembanad lake and narrow canals? Always check the route details. Send this to a friend planning a backwater trip.',
 cap_mg='vembanad lakeum thodukalumnokkunnavar ithu ariyanam. Route details chothichariyuka. Send this to your best friend.')

