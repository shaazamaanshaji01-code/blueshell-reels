# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt270', 'short_time', 'B', 'balcony', '3 കാര്യം: റൂട്ട് ചോദിക്കേണ്ടത് എങ്ങനെ?', [('A', 'wide', 'വിവേക്, 3 കാര്യം: റൂട്ട് ചോദിക്കേണ്ടത് എങ്ങനെ?'), ('V', 'V', 'അമ്മൂ, ഒന്ന്, കായലും തോടും ഉൾപ്പെടുത്തുന്നുണ്ടോ എന്ന് നോക്കുക.'), ('A', 'A', 'രണ്ടാമത്തേത്?'), ('V', 'wide', 'രണ്ട്, രാത്രി എവിടെ നിർത്തുമെന്ന് ചോദിക്കുക.'), ('V', 'V', 'മൂന്ന്, എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമാണ്.')],
 'ഈ 3 കാര്യങ്ങൾ\nഓർത്തു വെക്കുക.', topics.CTAS['route'][0], theme='tip',
 cap_ml='റൂട്ട് ചോദിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ യാത്ര തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 important things to know while checking the route. Send this to your friend who is planning a trip.',
 cap_mg='Route chodikumbol arinjirikkantha 3 karyangal. Trip plan cheyyunna friend-inu idhu ayachu kodukku.')

