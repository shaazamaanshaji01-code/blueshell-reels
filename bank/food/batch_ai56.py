# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd266', 'first_kerala_meal', 'B', 'canal', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ\nഭക്ഷണം കിട്ടും?\nഇതാ ഒരു ലിസ്റ്റ്', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ട് ഡേ ക്രൂയിസ് എടുക്കുമ്പോൾ ഉച്ചക്ക് എന്തൊക്കെയാവും ഉണ്ടാവുക?'), ('V', 'V', 'പ്രിയേ, സാധാരണയായി ചോറും മീൻ കറിയും തോരനും പപ്പടവും ഒക്കെയാണ് ഉണ്ടാവാറുള്ളത്.'), ('A', 'A', 'ഈ വിഭവങ്ങൾ എല്ലാ ബോട്ടിലും ഒരുപോലെ ആയിരിക്കുമോ?'), ('V', 'wide', 'അല്ല, ഓരോ ബോട്ടിനും അവരുടെതായ മെനുവും രീതികളും ഉണ്ടാകും.'), ('V', 'V', 'ഏതൊക്കെ വിഭവങ്ങൾ ഉൾപ്പെട്ടിട്ടുണ്ട് എന്ന് വാട്സാപ്പിൽ അയച്ചു തരാൻ പറയുക.'), ('A', 'wide', 'ശരിയാണ്, മെനു അറിഞ്ഞാൽ പ്ലാൻ ചെയ്യാൻ എളുപ്പമായിരിക്കും.')],
 'മെനു ലിസ്റ്റ് വാട്സാപ്പിൽ\nവാങ്ങി പരിശോധിക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ടിൽ പോകുന്നവർക്ക് മെനുവിനെക്കുറിച്ച് സംശയമുണ്ടാകാം. കേരളാ സ്റ്റൈൽ നാടൻ ഊണാണ് പൊതുവെ ലഭിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് മെനു ചോദിക്കുക.',
 cap_en="Wondering what's on the menu for your first Alleppey houseboat trip? While traditional Kerala meals are common, specifics vary. Always ask for a detailed menu list.",
 cap_mg='Houseboat-il enthu food kittum? Kerala meals aanu sadharana kittuka. Ennaalum menu details munkootti chodichu manassilaakkuka.')

duo('fdt268', 'veg_family', 'B', 'office', '3 കാര്യം: ബോട്ടിലെ\nഭക്ഷണം അറിയാൻ\nഇത് ചെയ്യുക', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫുഡിനെക്കുറിച്ച് എന്തൊക്കെയാണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ഒന്ന്: ഏതൊക്കെ നേരത്തെ ഭക്ഷണം പാക്കേജിൽ ഉണ്ടെന്ന് കൃത്യമായി ചോദിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'രണ്ട്: വെജിറ്റേറിയൻ ആണെങ്കിൽ അത് പ്രത്യേകം പറഞ്ഞ് മെനു വാങ്ങുക.'), ('V', 'V', 'മൂന്ന്: കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം വേണമെങ്കിൽ അതും മുൻകൂട്ടി പറയണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വെക്കാം.')],
 'എല്ലാം വാട്സാപ്പിൽ\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ഭക്ഷണത്തെക്കുറിച്ച് അറിയേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. മെനുവും സമയവും നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുന്നത് യാത്ര എളുപ്പമാക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് ഫോളോ ചെയ്യൂ.',
 cap_en='3 things to ask about houseboat food before you book. From meal timings to special dietary needs, get everything confirmed in writing. Follow for more Alleppey tips!',
 cap_mg='Houseboat food details engane ariyam? Ee 3 karyangal sradhikkuka. Menu details ellam WhatsApp-il chodichu urappu varuthuka.')

