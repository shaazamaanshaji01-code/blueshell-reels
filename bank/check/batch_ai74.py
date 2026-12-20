# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckt337', 'avoid_surprises', 'A', 'canal', '3 കാര്യം: ബോട്ട് ഫോട്ടോ പോലെയാണോ?', [('A', 'wide', 'സുനിലേ, ഫോട്ടോയിൽ കണ്ട ബോട്ട് തന്നെയാണോ യാത്രയ്ക്ക് കിട്ടുക?'), ('V', 'V', 'പ്രിയേ, ഫോട്ടോ കണ്ട് മാത്രം ഒരിക്കലും ബുക്ക് ചെയ്യരുത് സുഹൃത്തേ.'), ('A', 'A', 'പിന്നെ നമ്മൾ എന്താണ് ചെയ്യേണ്ടത് പറയൂ?'), ('V', 'wide', 'ബോട്ടിന്റെയും ബാത്റൂമിന്റെയും റീസെന്റ് വീഡിയോ ചോദിക്കുക.'), ('V', 'V', 'ബോട്ടിൽ എത്തുന്നതിന് മുൻപ് തന്നെ വീഡിയോ വാങ്ങി കാണുക.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ വീഡിയോ ചോദിച്ചിട്ട് മാത്രം ബുക്ക് ചെയ്യാം.')],
 'ഫോട്ടോ മാത്രം പോരാ\nറീസെന്റ് വീഡിയോ ചോദിക്കൂ', topics.CTAS['check'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഫോട്ടോ കണ്ട് പറ്റിക്കപ്പെടാതിരിക്കാൻ ഈ കാര്യം ശ്രദ്ധിക്കൂ.',
 cap_en='Do not just rely on photos for your Alleppey backwater trip. Always ask for a recent video of the exact boat and bathroom.',
 cap_mg='Alleppey backwater trip-il photos mathram kandu boat book cheyyaruthu. Recent video chodichu vanguka.')
