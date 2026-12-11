# route: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd011', 'first_timer_route', 'A', 'houseboat', 'എല്ലാ ഹൗസ്\u200cബോട്ടും ഒരേ\nവഴിയിലാണോ പോകുന്നത്?', [('A', 'wide', 'ബൈജൂ, എല്ലാ ഹൗസ്\u200cബോട്ടും ഒരേ റൂട്ടിലൂടെയാണ് പോകുന്നതെന്ന് കരുതരുത്.'), ('V', 'V', 'ലക്ഷ്മീ, അത് ചോദിച്ചു മനസ്സിലാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'വലിയ കായലാണോ ചെറിയ തോടുകളാണോ കവർ ചെയ്യുന്നതെന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'യാത്ര തുടങ്ങും മുൻപ് വാട്സ്ആപ്പിൽ റൂട്ട് എഴുതി വാങ്ങുക.')],
 'റൂട്ട് കൃത്യമായി\nവാട്സ്ആപ്പിൽ വാങ്ങൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് യാത്രകളിൽ റൂട്ട് എല്ലാവർക്കും ഒരേപോലെ ആയിരിക്കില്ല. വലിയ കായൽ വേണമണോ അതോ ഗ്രാമീണ കാഴ്ചകളാണോ എന്ന് മുൻകൂട്ടി ഉറപ്പാക്കുക. യാത്ര തിരിക്കും മുൻപ് റൂട്ട് വാട്സ്ആപ്പിൽ വാങ്ങാൻ മറക്കരുത്. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Houseboat routes vary for each trip. Ask beforehand if the route covers the main lake or narrow canals. Always get the route details in writing on WhatsApp before booking. What are your route doubts?',
 cap_mg='Houseboat yathrakalil route ellavarkkum orepole aayirikkilla. Valiya kayal venamono atho grameena kazhchakalano enn munkutti urappakkuka. WhatsAppil details vanguk. Ningalude samshayangal enthokkeyanu?')

duo('rtd012', 'lake_vs_canal', 'B', 'jetty', 'തോടുകളിൽ വലിയ ബോട്ട്\nപോകാൻ പറ്റുമോ?', [('A', 'wide', 'അജ്മലേ, വലിയ ഹൗസ്\u200cബോട്ടുകൾക്ക് ചെറിയ തോടുകളിലൂടെ പോകാൻ കഴിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, അപ്പോൾ ചെറിയ വഴികൾ കാണാൻ എന്ത് ചെയ്യും?'), ('A', 'A', 'വേമ്പനാട്ട് കായലോ ചെറിയ തോടുകളോ എന്ന് ബോട്ടുകാരോട് ചോദിക്കുക.'), ('V', 'wide', 'നിങ്ങളുടെ ഇഷ്ടത്തിനനുസരിച്ച് ബോട്ട് തരം തിരഞ്ഞെടുക്കുക.')],
 'വലിയ കായലോ തോടോ\nമുൻകൂട്ടി അറിയുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ ഹൗസ്\u200cബോട്ടുകൾക്ക് വീതി കുറഞ്ഞ തോടുകളിലേക്ക് കയറാൻ സാധിക്കില്ല. കായലാണോ തോടുകളാണോ യാത്രയിൽ ഉള്ളതെന്ന് വ്യക്തമായി ചോദിക്കുക. ഇത് നിങ്ങളുടെ ട്രിപ്പ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Large houseboats cannot enter narrow canals. Always clarify if the boat travels through the open lake or narrow backwaters. Send this to a friend planning a trip.',
 cap_mg='Valiya houseboatsinu veethi kuranja thodukalilekk kayaran sadhikilla. Kayalano thodukalano yathrayil ullathenn vyakthamayi chodikkuka. Ithu ningalude trip plan cheyyaan ulla koottukaaran ayachu kodukkoo.')

duo('rtd013', 'short_time', 'B', 'canal', 'സമയം കുറവാണെങ്കിൽ ഏത്\nറൂട്ടാണ് നല്ലത്?', [('A', 'wide', 'സുനിലേ, കുറഞ്ഞ സമയം കൊണ്ട് ഏതെല്ലാം സ്ഥലങ്ങൾ കാണാൻ സാധിക്കും?'), ('V', 'V', 'പ്രിയേ, അത് അതാത് ദിവസത്തെ വെള്ളത്തിന്റെ അളവ് അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'മഴക്കാലത്തോ നെഹ്റു ട്രോഫി ദിവസങ്ങളിലോ റൂട്ടുകൾ മാറാറുണ്ട്.'), ('V', 'wide', 'അതുകൊണ്ട് അന്നത്തെ സാഹചര്യം മുൻകൂട്ടി ചോദിക്കുക.')],
 'ദിവസത്തെ സാഹചര്യം\nചോദിച്ചു ഉറപ്പാക്കൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='സമയവും കാലാവസ്ഥയും അനുസരിച്ച് ബോട്ട് യാത്രയുടെ റൂട്ടുകളിൽ മാറ്റങ്ങൾ വരാം. മഴയും വള്ളംകളിയും ഉള്ള ദിവസങ്ങളിൽ മുൻകൂട്ടി ചോദിക്കുന്നത് നന്നായിരിക്കും. മാറ്റങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക. ആലപ്പുഴ യാത്രയെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Routes can change based on water levels, monsoon, or boat race days. Always confirm the actual route covered within your trip duration. Have you checked your trip timings?',
 cap_mg='Samayavum kalavasthayum anusarichu boat yathrayude routukalil maattangal varaam. Mazhayum vallamkaliyum ulla divasangalil munkutti chodikkunnathaannu nallathu. Alappuzha yathrayekkurichu kooduthal ariyanamoo?')

duo('rtd015', 'lake_vs_canal', 'B', 'balcony', 'തോടും കായലും ഒരുമിച്ച്\nകാണാൻ പറ്റുമോ?', [('A', 'wide', 'വിവേക്, ഒരേ ട്രിപ്പിൽ തന്നെ വലിയ കായലും തോടും കാണാൻ സാധിക്കുമോ?'), ('V', 'V', 'അമ്മൂ, നിങ്ങൾ തിരഞ്ഞെടുക്കുന്ന ബോട്ടിന്റെ വലിപ്പവും റൂട്ടും പോലെയിരിക്കും.'), ('A', 'A', 'ചെറിയ തോടുകളിലേക്ക് പോകാൻ ഷിക്കാറ ബോട്ടുകളാണ് കൂടുതൽ നല്ലത്.'), ('V', 'wide', 'നിങ്ങളുടെ ആവശ്യം എന്താണെന്ന് മുൻകൂട്ടി പറഞ്ഞു വയ്ക്കുക.')],
 'ബോട്ടിന്റെ ടൈപ്പ്\nനോക്കി റൂട്ട് മാറ്റൂ', topics.CTAS['route'][0], theme='new',
 cap_ml='വലിയ കായലും ഇടുങ്ങിയ തോടുകളും കാണാൻ വ്യത്യസ്ത തരം ബോട്ടുകളാണ് അനുയോജ്യം. നിങ്ങളുടെ റൂട്ട് പ്ലാൻ അനുസരിച്ച് ബോട്ട് തരം തിരഞ്ഞെടുക്കുക. വിശദാംശങ്ങൾ എപ്പോഴും വാട്സ്ആപ്പിൽ വാങ്ങാൻ ഓർക്കുക. റൂട്ടിനെക്കുറിച്ച് കൂടുതൽ സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Exploring main lakes and narrow canals requires choosing the right type of boat. Communicate your scenic preferences before finalizing the trip. Always maintain text records of agreed routes. Got more questions?',
 cap_mg='Valiya kayalum idungiya thodukalum kaanaan vyathyastha tharam boathukalaannu anuyojyam. Ningalude route plan anusarichu boat tharam thiranjeduppoo. Routinekkurichu kooduthal samshayangal undo?')

duo('rtt016', 'first_timer_route', 'A', 'home', '3 കാര്യം: റൂട്ട്\nതിരഞ്ഞെടുക്കുമ്പോൾ അറിയാൻ', [('A', 'wide', 'അരുണേ, റൂട്ട് തീരുമാനിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്, വേമ്പനാട്ട് കായലാണോ തോടുകളാണോ എന്ന് ചോദിക്കുക.'), ('A', 'A', 'രണ്ട്, മഴയോ വള്ളംകളിയോ ഉണ്ടെങ്കിൽ റൂട്ട് മാറുമോ എന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'മൂന്ന്, രാത്രി ബോട്ട് എവിടെ നിർത്തിയിടുമെന്ന് വാട്സ്ആപ്പിൽ വാങ്ങുക.')],
 'റൂട്ട് വിവരങ്ങൾ\nവാട്സ്ആപ്പിൽ വാങ്ങൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ബോട്ട് യാത്രയിൽ റൂട്ട് പ്ലാൻ ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ഓർക്കുക: കായലോ തോടോ എന്ന് അറിയുക, കാലാവസ്ഥാ മാറ്റങ്ങൾ ചോദിക്കുക, ഹാൽട്ടിംഗ് പോയിന്റ് വാട്സ്ആപ്പിൽ വാങ്ങുക. ഈ ടിപ്പുകൾ ഉപകാരപ്പെട്ടോ?',
 cap_en='Keep these 3 things in mind while planning your houseboat route: clarify lake vs canal coverage, check for weather-based route changes, and get night halt locations in writing. Were these tips useful?',
 cap_mg='Alappuzha boat yathrayil route plan cheyyumbol ee 3 karyangal orkkuka: kayalo thodo enn ariyuka, kalavastha maattangal chodikkuka, halting point WhatsAppil vanguka. Ee tippukal upakarappatto?')

