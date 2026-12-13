# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd141', 'newly_married', 'B', 'ferry', 'ഹണിമൂൺ യാത്രയ്ക്ക് മുൻപ് ഇത് ചോദിക്കണം', [('A', 'wide', 'ടോണീ, ചെക്ക് ഇൻ സമയം എപ്പോഴാണെന്ന് അറിയാമോ?'), ('V', 'V', 'മീരേ, കൃത്യമായ വിവരം ആരിൽ നിന്ന് കിട്ടും?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'സമയം കൃത്യമായി അറിയാൻ\nനേരത്തെ ചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂൺ യാത്രയ്ക്ക് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം എല്ലാവർക്കും ഉപകാരപ്പെടും. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What things should you know before a honeymoon trip? This info will help everyone. Send this to your friend.',
 cap_mg='Honeymoon yathraykku munpu arinjirikkenda karyangal enthenkanu? Ee vivaram ellavarkkum upakarappadum. Send this to your friend.')
