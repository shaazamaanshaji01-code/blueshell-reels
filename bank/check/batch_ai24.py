# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd098', 'burned_before', 'A', 'canal', 'കഴിഞ്ഞ തവണ അഡ്വാൻസ് കൊടുത്തു ചടഞ്ഞോ?', [('A', 'wide', 'സുനിലേ, അഡ്വാൻസ് കൊടുത്ത ശേഷം പലർക്കും പേടിയാകാറുണ്ട്.'), ('V', 'V', 'പ്രിയേ, എങ്ങനെയാണ് കൃത്യമായ തുക നൽകേണ്ടത്?'), ('A', 'A', 'അഡ്വാൻസ് തുകയും രസീതും ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'കൃത്യമായ രസീത് വാങ്ങാൻ എപ്പോഴും ശ്രദ്ധിക്കുക.')],
 'പണം നൽകുമ്പോൾ,\nരസീത് ചോദിക്കാൻ മറക്കരുത്.', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് നൽകിയ ശേഷം കൃത്യമായ രസീത് വാങ്ങുക. ഇത് സുരക്ഷിതമായ ബുക്കിംഗിന് സഹായിക്കും.',
 cap_en='Always get a proper receipt after paying the advance amount for your trip.',
 cap_mg='Advance nalkiya sesham receipt vanguka. Ithu nalla oru shilyam aanu.')
