# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd259', 'short_time', 'B', 'ferry', 'രാത്രി ബോട്ട് എവിടെ\nനിർത്തുമെന്ന് ചോദിച്ചിട്ടുണ്ടോ?', [('A', 'wide', 'ടോണീ, ഓവർനൈറ്റ് സ്റ്റേ എടുക്കുമ്പോൾ രാത്രി ബോട്ട് എവിടെയാണ് പാർക്ക് ചെയ്യുന്നത്?'), ('V', 'V', 'മീരേ, സാധാരണയായി കായലിന്റെയോ തോടിന്റെയോ വശങ്ങളിലുള്ള നിശ്ചിത സ്ഥലങ്ങളിലാണ് നിർത്തുക.'), ('A', 'A', 'എല്ലാ ബോട്ടുകളും ഒരേ സ്ഥലത്താണോ നിർത്തുന്നത്?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിനും അവരുടെ സൗകര്യം അനുസരിച്ചുള്ള പാർക്കിംഗ് ഏരിയകൾ ഉണ്ടാകും.'), ('V', 'V', 'ജനവാസമുള്ള ഇടമാണോ അതോ വിജനമായ സ്ഥലമാണോ എന്ന് നേരത്തെ ചോദിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, രാത്രി പാർക്ക് ചെയ്യുന്ന സ്ഥലം കൂടി ഞാൻ ഇനി ചോദിക്കാം.')],
 'പാർക്കിംഗ് സ്ഥലം കൂടി\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് രാത്രി എവിടെയാണ് നിർത്തുന്നത് എന്നത് നിങ്ങളുടെ സുരക്ഷയ്ക്കും പ്രൈവസിക്കും പ്രധാനമാണ്. ബുക്കിംഗിന് മുൻപ് ഈ വിവരം ചോദിക്കുക.',
 cap_en='Knowing where the houseboat anchors for the night is important for your experience. Ask about the parking location beforehand.',
 cap_mg='Raathri boat evide nirthum ennu chodikkaarundo? Privacy-kkum safety-kkum ithu pradhanamanu. Route ennu comment cheyyu.')

duo('rtd260', 'photo_route', 'B', 'sunset', 'മഴക്കാലത്ത് ഹൗസ്ബോട്ട്\nറൂട്ട് മാറാൻ സാധ്യതയുണ്ടോ?', [('A', 'wide', 'ലിജോ, മഴയുള്ള സമയത്ത് നമ്മൾ വിചാരിച്ച റൂട്ടിൽ തന്നെ ബോട്ട് പോകുമോ?'), ('V', 'V', 'രശ്മീ, മഴയും കാറ്റും ഉണ്ടെങ്കിൽ സുരക്ഷ കണക്കിലെടുത്ത് റൂട്ടിൽ മാറ്റം വരുത്താറുണ്ട്.'), ('A', 'A', 'അപ്പോൾ വെമ്പനാട് കായലിലേക്ക് പോകാൻ പറ്റില്ലേ?'), ('V', 'wide', 'കാറ്റ് കൂടുതലാണെങ്കിൽ വലിയ കായൽ ഒഴിവാക്കി ഉൾനാടൻ തോടുകളിലൂടെ യാത്ര മാറ്റാം.'), ('V', 'V', 'ഗവൺമെന്റ് നിർദ്ദേശങ്ങൾ അനുസരിച്ചും വള്ളംകളി ദിവസങ്ങളിലും റൂട്ടുകളിൽ മാറ്റം വരാം.'), ('A', 'wide', 'അപ്പോൾ കാലാവസ്ഥ കൂടി നോക്കി വേണം റൂട്ട് പ്ലാൻ ചെയ്യാൻ അല്ലേ?')],
 'കാലാവസ്ഥ അനുസരിച്ച്\nറൂട്ടിൽ മാറ്റങ്ങൾ വരാം', topics.CTAS['route'][0], theme='faq',
 cap_ml='കാലാവസ്ഥയും പ്രാദേശിക നിയന്ത്രണങ്ങളും ഹൗസ്ബോട്ട് റൂട്ടുകളെ ബാധിച്ചേക്കാം. യാത്രയ്ക്ക് മുൻപ് കൃത്യമായ വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Weather conditions and local regulations can affect houseboat routes. Always stay informed about potential changes on your trip day.',
 cap_mg='Mazhakkalath route maarumo? Weather anusritham route-il maattangal varaam. Route ennu comment cheyyu.')

duo('rtt262', 'lake_vs_canal', 'B', 'balcony', '3 കാര്യം: റൂട്ട്\nതിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് റൂട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'അമ്മൂ, ഒന്ന്, യാത്രയിൽ വെമ്പനാട് കായലും ഉൾനാടൻ തോടുകളും ഉണ്ടോ എന്ന് ചോദിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ബോട്ട് രാത്രി എവിടെയാണ് നിർത്തുന്നതെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'V', 'മൂന്ന്, ഈ റൂട്ട് പ്ലാൻ വാട്സാപ്പിൽ അയച്ചു തരാൻ ബോട്ട് ഓപ്പറേറ്ററോട് ആവശ്യപ്പെടുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ റൂട്ടിന്റെ കാര്യത്തിൽ ഇനി പേടിക്കണ്ടല്ലോ.')],
 'റൂട്ട് പ്ലാൻ എപ്പോഴും\nവാട്സാപ്പിൽ വാങ്ങി വെക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നിങ്ങളുടെ യാത്ര കൂടുതൽ മനോഹരമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Follow these 3 tips while choosing your houseboat route for a better experience. Always get the plan confirmed on WhatsApp.',
 cap_mg='Route thiranjedukkumpol ee 3 karyangal shraddhikkoo. WhatsApp-il details chodichu vanguka. Route ennu comment cheyyu.')

