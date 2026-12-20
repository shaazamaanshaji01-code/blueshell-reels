# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd327', 'festival_seeker', 'A', 'jetty', 'നെഹ്റു ട്രോഫി കാണാൻ പോകുമ്പോൾ\nഈ കാര്യങ്ങൾ മറക്കരുത്', [('A', 'wide', 'അജ്മലേ, ഇത്തവണത്തെ നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നുണ്ട്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഫാത്തിമാ, ഓഗസ്റ്റിലെ രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ വള്ളംകളി വരുന്നത്.'), ('A', 'A', 'തീയതി മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, അതുകൊണ്ട് ഔദ്യോഗിക വെബ്സൈറ്റ് നോക്കി തീയതി ഉറപ്പിക്കണം.'), ('V', 'V', 'നൂറ് അടിയിൽ കൂടുതൽ നീളമുള്ള ചുണ്ടൻ വള്ളങ്ങൾ അന്ന് കാണാൻ പറ്റും.'), ('A', 'wide', 'എങ്കിൽ തീയതി നോക്കി ഹൗസ്ബോട്ട് കാര്യങ്ങൾ ചോദിക്കാം.')],
 'വള്ളംകളി തീയതി\nഉറപ്പാക്കി പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='crm',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ ആലപ്പുഴയിലേക്ക് വരാൻ പ്ലാൻ ഉണ്ടോ? ഔദ്യോഗിക വെബ്സൈറ്റ് വഴി തീയതി ഉറപ്പാക്കിയ ശേഷം യാത്ര പ്ലാൻ ചെയ്യൂ. വള്ളംകളി കാണാൻ താല്പര്യമുണ്ടോ?',
 cap_en='Planning to watch the Nehru Trophy Boat Race in Alleppey? Always check the official website for the confirmed date before booking. Interested in boat races?',
 cap_mg='Nehru trophy vallamkali kaanan varunundo? Date official website vazhi urappikkaam. Ningal vallamkali kandittundo?')
