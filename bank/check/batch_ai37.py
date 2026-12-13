# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd153', 'first_booking', 'B', 'office', 'അഡ്വാൻസ് കൊടുത്ത ശേഷം റിസീറ്റ്?', [('A', 'wide', 'രാഹുലേ, പണം നൽകിയാൽ കൃത്യമായ രേഖ ലഭിക്കാറുണ്ടോ?'), ('V', 'V', 'നേഹേ, അഡ്വാൻസ് നൽകിയാൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'തുക നൽകിയതിന്റെ രസീത് വാട്സാപ്പിൽ വാങ്ങുക'), ('V', 'wide', 'ആർക്കാണ് പണം നൽകുന്നത് എന്ന് ഉറപ്പാക്കുക')],
 'അഡ്വാൻസ് നൽകിയാൽ ഉടൻ\nറിസീറ്റ് ചോദിച്ചു വാങ്ങുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='അഡ്വാൻസ് തുക നൽകിയാൽ അതിനുള്ള രസീത് കൃത്യമായി ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. പണം സ്വീകരിക്കുന്ന ആളെക്കുറിച്ചും വ്യക്തത ഉണ്ടാകണം. ആദ്യമായി യാത്ര പോകുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always get a proper receipt on WhatsApp after paying any advance amount for the trip. Send this to your friend who is booking for the first time.',
 cap_mg='Advance koduthal receipt chodhichu vanguka. Send this to your friend who is booking for the first time.')
