# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd211', 'lake_vs_canal', 'B', 'jetty', 'വെമ്പനാട് കായൽ വേണോ തോടുകൾ വേണോ?', [('A', 'wide', 'അജ്മലേ, വെമ്പനാട് കായൽ വേണോ തോടുകൾ വേണോ?'), ('V', 'V', 'ഫാത്തിമാ, രണ്ടും കാഴ്ചകൾ വളരെ വ്യത്യസ്തമാണ്.'), ('A', 'A', 'ഏതാണ് കൂടുതൽ നല്ലത്?'), ('V', 'wide', 'വെമ്പനാട് വലിയ കായലാണ്, തോടുകൾ ഇടുങ്ങിയതാണ്.'), ('V', 'V', 'ഏതൊക്കെ ഭാഗങ്ങൾ പോകും എന്ന് മുൻപ് ചോദിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങാം.')],
 'കായലും തോടും\nവ്യത്യസ്ത കാഴ്ചകൾ', topics.CTAS['route'][0], theme='crm',
 cap_ml='വെമ്പനാട് കായലും ഇടുങ്ങിയ തോടുകളും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? ആലപ്പുഴ ബാക്ക്വാട്ടർ യാത്രയ്ക്ക് മുൻപ് ഇത് അറിയുക.',
 cap_en='What is the difference between Vembanad lake and narrow canals? Know this before your Alleppey backwater trip.',
 cap_mg='Vembanad kayalum idungiya thodukalum thammilulla vyathyasam enthanu? Alappuzha backwater trip-il ariyendathu.')

duo('rtt213', 'photo_route', 'B', 'sunset', '3 കാര്യം: മികച്ച ഫോട്ടോ കിട്ടാൻ.', [('A', 'wide', 'ലിജോ, മികച്ച ഫോട്ടോ കിട്ടാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'രശ്മീ, സൂര്യഅസ്തമയ സമയത്ത് കായലിൽ ആയിരിക്കണം.'), ('A', 'A', 'അത് എല്ലാ ദിവസവും കിട്ടുമോ?'), ('V', 'wide', 'കാറ്റും മഴയും അനുസരിച്ച് റൂട്ട് മാറാറുണ്ട്.'), ('V', 'V', 'എവിടെയാണ് നിർത്തുന്നത് എന്ന് ചോദിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഒപ്പമുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'മികച്ച ഫോട്ടോ\nറൂട്ട് നോക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ നിന്ന് നല്ല ഫോട്ടോകൾ എടുക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Note these 3 things to get great photos from an Alleppey houseboat. Send this useful info to your travel partners.',
 cap_mg='Alappuzha houseboat-il ninnu nalla photos edukkan ee 3 karyangal shraddhikkoo. Friends-nu send cheyyoo.')
