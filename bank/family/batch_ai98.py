# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd401', 'first_family_trip', 'B', 'sunset', 'ആദ്യ യാത്രയിൽ ഡേ ക്രൂസിനാണോ?', [('A', 'wide', 'ലിജോ, ആദ്യ കുടുംബ യാത്ര. ഡേ ക്രൂസിനാണോ രാത്രി താമസിക്കാൻ?'), ('V', 'V', 'രശ്മീ, ഇത് നിങ്ങളുടെ സൗകര്യത്തെ അടിസ്ഥാനമാക്കിയാണ്. രാത്രി താമസിക്കാൻ ക്യാപാസിറ്റി ചോദിക്കൂ.'), ('A', 'A', 'രാത്രിയിൽ എന്താണ് പ്രധാനം?'), ('V', 'wide', 'ചെക്ക്-ഔട്ട് സമയം, എസി സമയം എന്നിവ ചോദിക്കൂ. ഇവ എല്ലാം മാറിക്കയ്യും.'), ('V', 'V', 'ഈ കാര്യങ്ങൾ എഴുതി വാങ്ങുക, വാട്സ്ആപ്പിലൂടെ.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ചോദിക്കുന്നു.')],
 'ചെക്ക്-ഔട്ട് സമയം ചോദിക്കൂ.\nഎഴുതി വാങ്ങുക.', topics.CTAS['family'][0], theme='crm',
 cap_ml='ആദ്യ കുടുംബ യാത്രയിൽ ഡേ ക്രൂസിനാണോ രാത്രി താമസിക്കാൻ എന്ന് നിർണ്ണയിക്കാൻ സമയങ്ങൾ ചോദിക്കണം. ഇവ മാറിക്കയ്യും. നിങ്ങൾക്ക് ഏത് സമയം മികച്ചത്?',
 cap_en='To decide between a day cruise or overnight stay on your first family trip, ask about timings. They vary. Which time suits you best?',
 cap_mg='Aadya kudumba yaathrayil day cruise-inaano raathri thaamassikaan ennu nirndhakkaan samayangal chodikkanam. Iv maarikeyyum. Ningalku etha samayam mikkachat?')

duo('fmd403', 'kids_small', 'A', 'ferry', 'കുട്ടികളുടെ ഭക്ഷണം എരിവുള്ളതാണോ?', [('A', 'wide', 'ടോണീ, കുട്ടികൾക്ക് ഹൗസ്ബോട്ടിൽ ഭക്ഷണം എരിവുള്ളതാണോ? മൃദുവാണോ?'), ('V', 'V', 'മീരേ, മെനു ദിവസം അനുസരിച്ച് മാറിക്കയ്യും. കിഡ്സ് മെനു ഉണ്ടോ എന്ന് ചോദിക്കൂ.'), ('A', 'A', 'എങ്ങനെ ചോദിക്കും?'), ('V', 'wide', 'എരിവില്ലാത്ത ഭക്ഷണം ലഭിക്കുമോ എന്ന് വാട്സ്ആപ്പിൽ ചോദിച്ചു, എഴുതി വാങ്ങുക.'), ('V', 'V', 'ഇത് നിങ്ങളുടെ കുട്ടികളെ സംരക്ഷിക്കും. സേവ് ചെയ്യുക.'), ('A', 'wide', 'ഞാൻ ഇത് അയച്ചു നൽകുന്നു.')],
 'കിഡ്സ് മെനു ചോദിക്കൂ.\nഅയച്ചു നൽകൂ.', topics.CTAS['family'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ടിൽ കുട്ടികൾക്ക് മൃദുവായ ഭക്ഷണം വേണോ എന്ന് ചോദിക്കണം. മെനു മാറിക്കയ്യും. ഇത് ഫോർവേഡ് ചെയ്യൂ, കുട്ടികളുടെ യാത്രയ്ക്ക്.',
 cap_en="Ask if there is mild food for kids on an Alappuzha houseboat. Menus vary. Forward this for your child's trip.",
 cap_mg='Alappuzha houseboat-il kuttilukku mruduvaya bhakshanam venno ennu chodikkanam. Menu maarikeyyum. Ithu forward cheyyu, kuttilude yaathraykk.')

duo('fmt404', 'elders_trip', 'A', 'home', '3 കാര്യം: പ്രായമായവർക്ക്!', [('A', 'wide', 'അരുണേ, പ്രായമായവർക്ക് ഹൗസ്ബോട്ട് യാത്ര സുരക്ഷിതമാക്കാൻ 3 കാര്യം?'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്: കയറാൻ ഘട്ടങ്ങൾ ഉണ്ടോ? രണ്ട്: ടോയ്ലറ്റ് ആക്സസ് എളുപ്പമാണോ?'), ('A', 'A', 'മൂന്നാണെന്ത്?'), ('V', 'wide', 'മൂന്ന്: ജെറ്റി ഗാപ്പ് കടക്കാൻ സഹായം ലഭിക്കുമോ? ഇത് എഴുതി ചോദിക്കൂ.'), ('V', 'V', 'ഇത് വാട്സ്ആപ്പിൽ ചോദിച്ചു, തെളിവ് സേവ് ചെയ്യുക.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ചോദിക്കുന്നു.')],
 '3 കാര്യം ചോദിക്കൂ.\nഎഴുതി സേവ് ചെയ്യൂ.', topics.CTAS['family'][0], theme='tip',
 cap_ml='പ്രായമായവർക്ക് അലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര സുരക്ഷിതമാക്കാൻ 3 കാര്യം ചോദിക്കണം. ഘട്ടങ്ങൾ, ടോയ്ലറ്റ്, സഹായം. നിങ്ങൾക്ക് സഹായം വേണോ?',
 cap_en='To make an Alappuzha houseboat trip safe for elders, ask 3 things: steps, toilet access, and help. Do you need help?',
 cap_mg='Prayaayavadarkku Alappuzha houseboat yaathra surakshithamaakkaan 3 kariyam chodikkanam. Steps, toilet, sahayam. Ungalku sahayam veenno?')

