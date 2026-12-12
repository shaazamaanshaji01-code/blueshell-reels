# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd111', 'festival_seeker', 'A', 'canal', 'നെഹ്റു ട്രോഫി വള്ളംകളി തീയതി മാറുമോ?', [('A', 'wide', 'സുനിലേ, ചില വർഷങ്ങളിൽ തീയതി മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എങ്കിൽ പിന്നെ എപ്പോൾ നടക്കും?'), ('A', 'A', 'ഔദ്യോഗിക വെബ്സൈറ്റ് നോക്കുക.'), ('V', 'wide', 'ആഗസ്റ്റിലെ തീയതി മുൻകൂട്ടി അറിയാം.')],
 'തീയതി മാറാം\nവെബ്സൈറ്റ് നോക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി തീയതി എല്ലാ വർഷവും ഒരേ ദിവസമാണോ? ഔദ്യോഗിക വെബ്സൈറ്റിൽ തീയതി എങ്ങനെ പരിശോധിക്കാം? വള്ളംകളി കാണാൻ പോകുന്ന ആൾക്ക് ഇത് അയക്കൂ.',
 cap_en='Does the Nehru Trophy Boat Race date change every year? How to check the official website for updates. Send this to someone visiting for the boat race.',
 cap_mg='Nehru Trophy vallamkali theeyathi ella varshavum ore divasamano? ഔദ്യോഗിക websiteil theeyathi engane parisodhikkam? Vallamkali kanan pouna alkku ithu ayakku.')

duo('snd114', 'festival_seeker', 'A', 'jetty', 'ഓണം സീസണിൽ യാത്രാ സമയം മാറുമോ?', [('A', 'wide', 'അജ്മലേ, ആഘോഷ ദിവസങ്ങളിൽ തിരക്ക് വളരെ കൂടുതലായിരിക്കും.'), ('V', 'V', 'ഫാത്തിമാ, അപ്പോൾ ബോട്ട് സമയവും മാറുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരവും എഴുതി വാങ്ങുക.')],
 'തിരക്കുള്ള സമയം\nചോദിച്ചു അറിയുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം സീസണിൽ ബോട്ട് യാത്രയുടെ സമയത്തിൽ മാറ്റങ്ങൾ ഉണ്ടാകാറുണ്ടോ? ഇത് എങ്ങനെ മുൻകൂട്ടി ചോദിച്ചറിയാം? ഫെസ്റ്റിവൽ സീസണിൽ പോകുന്ന സുഹൃത്തിന് ഇത് അയക്കൂ.',
 cap_en='Do boat timings change during the Onam festival season? How to check details in advance. Send this to a friend travelling during festival season.',
 cap_mg='Onam seasonil boat yathrayude samayathil mattangal undakarundo? Ithu engane munkootti chodichariyam? Festival seasonil pouna suhruthinu ithu ayakku.')

