# check: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd042', 'online_booker', 'B', 'houseboat', 'വീഡിയോ ചോദിച്ചില്ലേ?', [('A', 'wide', 'ബൈജൂ, വീഡിയോ കാണാതെ ബോട്ട് ബുക്ക് ചെയ്യാൻ ഭയം.'), ('V', 'V', 'ലക്ഷ്മീ, എന്ത് നോക്കണം എന്ന് അറിയുമോ?'), ('A', 'A', 'വാട്സാപ്പിൽ പുതിയ വീഡിയോയും പേര്\u200cയും ചോദിക്കൂ.'), ('V', 'wide', 'കാണാതെ പേയ്മെന്റ്, പിന്നെ പിഴവ്.')],
 'വീഡിയോ ഇല്ലാതെ, സഞ്ചാരം അപകടം\nഎഴുത്തോടെ, സുരക്ഷ ഉറപ്പ്', topics.CTAS['check'][0], theme='crm',
 cap_ml='വീഡിയോ ഇല്ലാതെ ബോട്ട് ബുക്ക് ചെയ്യുന്നത് അപകടം. എല്ലാം വാട്സാപ്പിൽ ചോദിക്കുക. നിങ്ങൾക്കും ഇത്തരമൊരു പരിചയം ഉണ്ടോ?',
 cap_en='Booking without a video is risky. Ask everything on WhatsApp. Have you faced this?',
 cap_mg='Video illaatha boat book cheyyunnathu risky aanu. WhatsApp-il everything ask cheyyuka. Ningalude experience undo?')
