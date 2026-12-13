# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd133', 'birthday', 'A', 'houseboat', 'Birthday ആഘോഷം ബോട്ട്-ഇൽ ചെയ്യാമോ?\nഅറിയേണ്ടത് 3 കാര്യം', [('A', 'wide', 'ബൈജൂ, ബർത്ത്ഡേ ആഘോഷം ബോട്ടിൽ ചെയ്യാമോ എന്ന സംശയമുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, എങ്ങനെയാണ് ഡെക്കറേഷൻ ക്രമീകരിക്കേണ്ടത്?'), ('A', 'A', 'ആവശ്യമായ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും മുൻകൂട്ടി എഴുതി വാങ്ങി വ്യക്തത വരുത്തുക.')],
 'കൃത്യമായി ചോദിക്കുക\nവിവരങ്ങൾ ഉറപ്പാക്കുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കുന്നത് എങ്ങനെയെന്ന് അറിയാം. ആവശ്യമായ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ യാത്ര നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to plan a birthday on a houseboat. Ask details on WhatsApp before you go. Share this reel with your friends.',
 cap_mg='Houseboat-il birthday celebrate cheyyunnathu engane ennariyuka. Avashyavaya vivarangal WhatsApp-il chodichu manassilakkuka.')
