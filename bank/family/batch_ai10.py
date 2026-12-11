# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd046', 'kids_small', 'A', 'houseboat', 'കുട്ടികളുടെ ഭക്ഷണം ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'ബൈജൂ, കുട്ടികൾക്ക് എരിവില്ലാത്ത ഭക്ഷണം കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എല്ലാവർക്കും ഒരേ പോലെയാണോ?'), ('A', 'A', 'ബോട്ടിലെ മെനു മുൻകൂട്ടി ചോദിച്ചുറപ്പിക്കാം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികളുമായി പോകുമ്പോൾ ബോട്ടിലെ ഭക്ഷണം മുൻകൂട്ടി ചോദിക്കണം. എരിവില്ലാത്ത ഭക്ഷണം ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും. കുട്ടികളുടെ ഭക്ഷണ കാര്യത്തിൽ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?',
 cap_en="Ask about kids' food in advance when planning a trip. This helps ensure mild food for them. What should you check regarding food for children?",
 cap_mg='കുട്ടികളുമായി പോകുമ്പോൾ ബോട്ടിലെ ഭക്ഷണം മുൻകൂട്ടി ചോദിക്കണം. എരിവില്ലാത്ത ഭക്ഷണം ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും. കുട്ടികളുടെ ഭക്ഷണ കാര്യത്തിൽ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?')
