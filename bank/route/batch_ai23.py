# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd099', 'lake_vs_canal', 'A', 'canal', 'വലിയ കായലാണോ തോടാണോ കൂടുതൽ നല്ലത്?', [('A', 'wide', 'സുനിലേ, വലിയ കായലും ഇടുങ്ങിയ തോടുകളും തമ്മിൽ വ്യത്യാസമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, ഏതാണ് ബോട്ട് പോകുന്നത്?'), ('A', 'A', 'വെമ്പനാട് കായലിലൂടെയും തോടുകളിലൂടെയുമാണ് യാത്ര.'), ('V', 'wide', 'ഏതൊക്കെ ഭാഗങ്ങൾ കവർ ചെയ്യുമെന്ന് ചോദിക്കുക.')],
 'കായലും തോടും\nരണ്ടും കാണണം.', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ കായലും ഇടുങ്ങിയ തോടുകളും യാത്രയിൽ കാണാം. ഏതൊക്കെ പ്രദേശങ്ങൾ ബോട്ട് സന്ദർശിക്കുമെന്ന് ചോദിച്ചറിയുക. നിങ്ങളുടെ ഇഷ്ടം കായലാണോ തോടാണോ?',
 cap_en='You can see both wide lakes and narrow canals. Ask which specific areas the boat will cover. Do you prefer lakes or canals?',
 cap_mg='Valiya kayalum idungiya thodukalum yathrayil kanam. Ethokke pradeshangal boat sന്ദർshikkumennu chodichariyuka. Ningalude ishtam kayalano thodano?')

duo('rtd100', 'photo_route', 'A', 'sunset', 'ഫോട്ടോ എടുക്കാൻ നല്ല സ്ഥലം എവിടെ?', [('A', 'wide', 'ലിജോ, നല്ല ചിത്രങ്ങൾ കിട്ടാൻ റൂട്ട് വളരെ പ്രധാനമാണ്.'), ('V', 'V', 'രശ്മീ, എവിടെയാണ് നിർത്തുക?'), ('A', 'A', 'സൂര്യസ്തമയം കാണുന്ന സ്ഥലവും രാത്രി നിർത്തുന്ന സ്ഥലവും മാറും.'), ('V', 'wide', 'ഇവയെല്ലാം മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കുക.')],
 'നല്ല ചിത്രങ്ങൾക്ക്\nറൂട്ട് അറിയണം.', topics.CTAS['route'][0], theme='faq',
 cap_ml='മികച്ച ഫോട്ടോകൾക്കായി ബോട്ട് എവിടെയെല്ലാം നിർത്തുമെന്ന് ചോദിക്കുക. സീസണിന് അനുസരിച്ച് റൂട്ട് മാറാം. നിങ്ങൾക്ക് ഫോട്ടോഗ്രാഫി ഇഷ്ടമാണോ?',
 cap_en='Ask where the boat stops for great photos. Routes can change based on the season. Do you love taking photos?',
 cap_mg='Mikacha photokalkayi boat evideyellam nirthumennu chodikkuka. Seasonനു anuserichu route maram. Ningalkku photography ishtamanō?')

duo('rtd101', 'first_timer_route', 'B', 'houseboat', 'ബോട്ട് എങ്ങോട്ടൊക്കെ പോകും എന്നറിയാമോ?', [('A', 'wide', 'ബൈജൂ, പലരും ബോട്ട് എങ്ങോട്ടാണ് പോകുന്നതെന്ന് ചോദിക്കാറില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തുകൊണ്ട് ചോദിക്കണം?'), ('A', 'A', 'വെമ്പനാട് കായലിലൂടെയോ തോടുകളിലൂടെയോ ആകാം യാത്ര.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'റൂട്ട് ചോദിക്കാൻ\nമടിക്കരുത്.', topics.CTAS['route'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ബോട്ട് പോകുന്ന വഴിയെക്കുറിച്ച് ചോദിക്കാൻ മറക്കരുത്. ഓരോ ദിവസവും റൂട്ട് വ്യത്യാസപ്പെടാം. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Never forget to ask about the boat route before your trip. Routes can vary every day. When is your next trip?',
 cap_mg='Yathraykku munpu boat pokunna vazhiyekkurippu chodikan marakkaruth. Ovvoru divasavum route vyathyasappedam. Ningalude adutha yatra eppozhanu?')
