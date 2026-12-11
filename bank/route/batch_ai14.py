# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd062', 'first_timer_route', 'B', 'houseboat', 'ബോട്ട് എല്ലാ ദിവസവും ഒരേ വഴിയിലാണോ?', [('A', 'wide', 'ബൈജൂ, റൂട്ട് എപ്പോഴും ഒരേപോലെ ആയിരിക്കില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെയാണ് മാറുന്നത്?'), ('A', 'A', 'ജലനിരപ്പും സീസണും അനുസരിച്ച് മാറും.'), ('V', 'wide', 'ചോദിച്ചു മനസ്സിലാക്കി ഉറപ്പാക്കുക.')],
 'റൂട്ട് മാറാം\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് എപ്പോഴും ഒരേപോലെ ആയിരിക്കില്ല. അത് ഏതൊക്കെ കാര്യങ്ങളെ ആശ്രയിച്ചാണ് മാറുന്നത് എന്ന് അറിയാമോ? നിങ്ങളുടെ ബോട്ട് യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ ചോദിക്കണം?',
 cap_en='Houseboat routes are never fixed. Do you know what factors change the route? Make sure to ask these details before your trip.',
 cap_mg='ഹൗസ്ബോട്ട് റൂട്ട് എപ്പോഴും ഒരേപോലെ ആയിരിക്കില്ല. അത് ഏതൊക്കെ കാര്യങ്ങളെ ആശ്രയിച്ചാണ് മാറുന്നത് എന്ന് അറിയാമോ? നിങ്ങളുടെ ബോട്ട് യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ ചോദിക്കണം?')

duo('rtt068', 'lake_vs_canal', 'A', 'houseboat', '3 കാര്യം: റൂട്ട് ചോദിക്കുമ്പോൾ.', [('A', 'wide', 'ബൈജൂ, റൂട്ടിനെക്കുറിച്ച് എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, പ്രധാന കായലും തോടുകളും ഉൾപ്പെടുമോ?'), ('A', 'A', 'രാത്രി എവിടെയാണ് ബോട്ട് നിർത്തിടുന്നത്?'), ('V', 'wide', 'ഈ വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'റൂട്ട് ചോദിക്കൂ\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['route'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപ് റൂട്ടിനെക്കുറിച്ച് ചോദിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ റീൽ യാത്രയ്ക്ക് തയ്യാറെടുക്കുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to ask about the route before your houseboat trip. Send this reel to your friend who is planning a trip.',
 cap_mg='ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് മുൻപ് റൂട്ടിനെക്കുറിച്ച് ചോദിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ റീൽ യാത്രയ്ക്ക് തയ്യാറെടുക്കുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

