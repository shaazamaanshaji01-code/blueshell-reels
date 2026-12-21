# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt382', 'kids_food', 'A', 'kitchen', '3 കാര്യം:\nകുട്ടികൾക്കുള്ള ഭക്ഷണം അറിയാൻ', [('A', 'wide', 'രാജേഷേ, ഹൗസ്ബോട്ട് യാത്രയിൽ കൊച്ചു കുട്ടികൾക്കും പ്രായമായവർക്കും എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, കിട്ടും, പക്ഷെ നിങ്ങൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ഒന്ന്, എരിവ് കുറഞ്ഞ ഭക്ഷണം വേണമെന്ന് നേരത്തെ പറയുക.'), ('A', 'A', 'ബാക്കി രണ്ട് കാര്യങ്ങൾ കൂടി പറയൂ?'), ('V', 'wide', 'രണ്ട്, കുട്ടികൾക്ക് പ്രത്യേകമായി എന്തെങ്കിലും വേണമെങ്കിൽ അത് നേരത്തെ അറിയിക്കുക. മൂന്ന്, മെനു വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും വിഭവങ്ങൾ മാറാൻ സാധ്യതയുള്ളതുകൊണ്ട് ഇത് മുൻകൂട്ടി പറയുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ശരിയാണ്, കുട്ടികളുടെ കാര്യം ആയതുകൊണ്ട് ഇത് ശ്രദ്ധിക്കാം.')],
 'എരിവ് കുറഞ്ഞ ഭക്ഷണം\nനേരത്തെ പറയുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ട് യാത്ര പോകുന്നവർ ഭക്ഷണ കാര്യത്തിൽ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. എരിവ് കുറഞ്ഞ ഭക്ഷണം ഉറപ്പാക്കാൻ എന്ത് ചെയ്യണം? ഈ ടിപ്സ് ഉപകരിക്കും.',
 cap_en="3 things to know about kids' food on a houseboat. How to ensure mild food for children and elders? Read more here.",
 cap_mg='Kuttikalkulla food houseboat-il engane? Ee 3 karyangal shradhikkuka. Ningalkku ee video upakarapettilley?')
